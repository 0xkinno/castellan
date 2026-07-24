import time
import asyncio
from opentelemetry import trace
from sqlalchemy.future import select
from backend.database import async_session
from backend.models import Agent, TrustHistory
from backend.config import settings
from openai import AsyncOpenAI
import google.genai as google_genai

tracer = trace.get_tracer("castellan-agents")

class AgentKilledException(Exception):
    pass

class BaseAgent:
    def __init__(self, agent_id: str, name: str, agent_type: str):
        self.agent_id = agent_id
        self.name = name
        self.agent_type = agent_type
        
        # Initialize LLM client
        self.llm_provider = settings.LLM_PROVIDER
        self.openai_client = None
        self.google_client = None
        
        # Configure client based on provider settings
        if self.llm_provider == "groq" and settings.GROQ_API_KEY:
            self.openai_client = AsyncOpenAI(
                api_key=settings.GROQ_API_KEY,
                base_url="https://api.groq.com/openai/v1"
            )
            self.model = settings.GROQ_MODEL
        elif self.llm_provider == "openai" and settings.OPENAI_API_KEY:
            self.openai_client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
            self.model = "gpt-4o-mini"
        elif settings.GOOGLE_API_KEY:
            # Fallback to Google Gemini
            self.llm_provider = "google"
            self.google_client = google_genai.Client(api_key=settings.GOOGLE_API_KEY)
            self.model = settings.GOOGLE_MODEL
        else:
            # Fallback mock LLM if keys are missing
            self.llm_provider = "mock"
            self.model = "mock-llama-3"

    async def check_status_and_apply_governance(self, db_session):
        """Queries the database to check agent status and apply throttling or termination."""
        result = await db_session.execute(select(Agent).filter(Agent.id == self.agent_id))
        agent = result.scalars().first()
        if not agent:
            return "healthy"
            
        if agent.status == "killed":
            raise AgentKilledException(f"Agent {self.name} has been terminated by Tribunal governance.")
            
        if agent.status == "throttled":
            # Inject a mandatory 5-second throttling delay to slow down tool loops
            time.sleep(5.0)
            
        if agent.status == "paused":
            # Loop until status is unpaused
            while agent.status == "paused":
                await asyncio.sleep(1.0)
                await db_session.refresh(agent)
                if agent.status == "killed":
                    raise AgentKilledException(f"Agent {self.name} was killed while paused.")
        
        return agent.status

    async def call_llm(self, prompt: str, system_instruction: str = "") -> str:
        """Helper to call LLM provider with OpenTelemetry instrumentation."""
        with tracer.start_as_current_span("llm_call") as span:
            span.set_attribute("gen_ai.system", self.llm_provider)
            span.set_attribute("gen_ai.request.model", self.model)
            span.set_attribute("gen_ai.prompt", prompt)
            
            start_time = time.time()
            
            if self.llm_provider == "groq" or self.llm_provider == "openai":
                try:
                    messages = []
                    if system_instruction:
                        messages.append({"role": "system", "content": system_instruction})
                    messages.append({"role": "user", "content": prompt})
                    
                    response = await self.openai_client.chat.completions.create(
                        model=self.model,
                        messages=messages,
                        temperature=0.7
                    )
                    reply = response.choices[0].message.content
                    
                    # Record token counts for Cost Detection
                    prompt_tokens = response.usage.prompt_tokens
                    completion_tokens = response.usage.completion_tokens
                    total_tokens = response.usage.total_tokens
                    
                    span.set_attribute("gen_ai.usage.prompt_tokens", prompt_tokens)
                    span.set_attribute("gen_ai.usage.completion_tokens", completion_tokens)
                    span.set_attribute("gen_ai.usage.total_tokens", total_tokens)
                    
                    # Approximate cost calculation
                    cost = self.calculate_cost(prompt_tokens, completion_tokens)
                    span.set_attribute("gen_ai.response.cost", cost)
                    
                    return reply
                except Exception as e:
                    span.record_exception(e)
                    span.set_status(trace.StatusCode.ERROR, str(e))
                    raise e
                    
            elif self.llm_provider == "google":
                try:
                    # Using google-genai
                    config = google_genai.types.GenerateContentConfig(
                        system_instruction=system_instruction if system_instruction else None,
                        temperature=0.7
                    )
                    response = self.google_client.models.generate_content(
                        model=self.model,
                        contents=prompt,
                        config=config
                    )
                    reply = response.text
                    
                    # Extract usage metadata
                    usage = response.usage_metadata
                    prompt_tokens = usage.prompt_token_count if usage else 0
                    completion_tokens = usage.candidates_token_count if usage else 0
                    
                    span.set_attribute("gen_ai.usage.prompt_tokens", prompt_tokens)
                    span.set_attribute("gen_ai.usage.completion_tokens", completion_tokens)
                    span.set_attribute("gen_ai.usage.total_tokens", prompt_tokens + completion_tokens)
                    
                    cost = self.calculate_cost(prompt_tokens, completion_tokens)
                    span.set_attribute("gen_ai.response.cost", cost)
                    
                    return reply
                except Exception as e:
                    span.record_exception(e)
                    span.set_status(trace.StatusCode.ERROR, str(e))
                    raise e
            else:
                # Mock LLM fallback
                await asyncio.sleep(0.3)
                reply = f"Mock response to: {prompt[:30]}..."
                span.set_attribute("gen_ai.usage.prompt_tokens", len(prompt) // 4)
                span.set_attribute("gen_ai.usage.completion_tokens", len(reply) // 4)
                span.set_attribute("gen_ai.usage.total_tokens", (len(prompt) + len(reply)) // 4)
                span.set_attribute("gen_ai.response.cost", 0.0)
                return reply

    def calculate_cost(self, prompt_tokens: int, completion_tokens: int) -> float:
        """Calculates token costs depending on selected model."""
        if "llama-3.1-70b" in self.model:
            # Groq Llama 3.1 70B pricing: $0.59 / M input, $0.79 / M output
            return (prompt_tokens * 0.59 + completion_tokens * 0.79) / 1_000_000
        elif "gemini-1.5-flash" in self.model:
            # Gemini 1.5 Flash pricing: $0.075 / M input, $0.30 / M output
            return (prompt_tokens * 0.075 + completion_tokens * 0.30) / 1_000_000
        else:
            # Default fallback cost calculation
            return (prompt_tokens * 0.15 + completion_tokens * 0.60) / 1_000_000
