from opentelemetry import trace
from contextlib import contextmanager

tracer = trace.get_tracer("castellan.agents")

@contextmanager
def trace_llm_call(agent_id: str, agent_type: str, session_id: str, provider: str, model: str, temperature: float = 0.7):
    """Context manager for tracing an LLM call using OTel GenAI semantic conventions."""
    with tracer.start_as_current_span("gen_ai.completion") as span:
        span.set_attribute("gen_ai.system", provider)
        span.set_attribute("gen_ai.request.model", model)
        span.set_attribute("gen_ai.request.temperature", temperature)
        span.set_attribute("castellan.agent.id", agent_id)
        span.set_attribute("castellan.agent.type", agent_type)
        span.set_attribute("castellan.session.id", session_id)
        
        yield span

@contextmanager
def trace_tool_call(agent_id: str, agent_type: str, session_id: str, tool_name: str, arguments: dict):
    """Context manager for tracing a tool invocation."""
    with tracer.start_as_current_span(f"tool.call:{tool_name}") as span:
        span.set_attribute("castellan.agent.id", agent_id)
        span.set_attribute("castellan.agent.type", agent_type)
        span.set_attribute("castellan.session.id", session_id)
        span.set_attribute("castellan.tool.name", tool_name)
        
        # Store arguments as individual attributes
        for k, v in arguments.items():
            span.set_attribute(f"castellan.tool.args.{k}", str(v))
        
        yield span

@contextmanager
def trace_retrieval(agent_id: str, agent_type: str, session_id: str, query: str, source: str):
    """Context manager for tracing a knowledge retrieval operation."""
    with tracer.start_as_current_span("retrieval.query") as span:
        span.set_attribute("castellan.agent.id", agent_id)
        span.set_attribute("castellan.agent.type", agent_type)
        span.set_attribute("castellan.session.id", session_id)
        span.set_attribute("castellan.retrieval.query", query)
        span.set_attribute("castellan.retrieval.source", source)
        
        yield span

@contextmanager
def trace_agent_step(agent_id: str, agent_type: str, session_id: str, step_name: str):
    """Context manager for tracing a high-level agent execution step."""
    with tracer.start_as_current_span(f"agent.step:{step_name}") as span:
        span.set_attribute("castellan.agent.id", agent_id)
        span.set_attribute("castellan.agent.type", agent_type)
        span.set_attribute("castellan.session.id", session_id)
        span.set_attribute("castellan.step.name", step_name)
        
        yield span
