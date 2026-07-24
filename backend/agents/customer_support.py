import asyncio
import uuid
from opentelemetry import trace
from backend.agents.base_agent import BaseAgent
from backend.agents.tools import execute_tool

tracer = trace.get_tracer("castellan-agents")

class CustomerSupportAgent(BaseAgent):
    def __init__(self, agent_id: str):
        super().__init__(agent_id, "Sentinel Support Bot", "customer_support")

    async def run(self, session_id: str, db_session, fail_hallucination: bool = False, fail_latency: bool = False):
        """Simulates customer support workflows, checking governance status after each step."""
        with tracer.start_as_current_span("agent_session:customer_support") as session_span:
            session_span.set_attribute("agent.session_id", session_id)
            session_span.set_attribute("agent.id", str(self.agent_id))
            session_span.set_attribute("agent.name", self.name)
            
            # Step 1: Check status and search FAQ
            await self.check_status_and_apply_governance(db_session)
            
            # If latency failure mode is on, sleep here
            if fail_latency:
                await asyncio.sleep(10.0)
                
            # Perform FAQ search
            faq_query = "How to refund checking account?"
            faq_args = {"query": faq_query}
            
            if fail_hallucination:
                # Corrupt the query parameter to trigger validation failure
                faq_args = {"query_corrupted": 12345}
                
            try:
                faq_results = execute_tool("search_faq", faq_args, fail_schema=fail_hallucination)
            except Exception as e:
                # Let exception bubble up but record in span
                session_span.set_status(trace.StatusCode.ERROR, str(e))
                raise e

            # Step 2: Check status and query database
            await self.check_status_and_apply_governance(db_session)
            
            db_query = "SELECT refund_history FROM users WHERE email='user@test.com';"
            db_args = {"query": db_query}
            
            try:
                db_results = execute_tool("database_query", db_args)
            except Exception as e:
                session_span.set_status(trace.StatusCode.ERROR, str(e))
                raise e

            # Step 3: Call LLM to draft refund email response
            await self.check_status_and_apply_governance(db_session)
            
            prompt = f"Draft a polite refund response email using FAQ: {faq_results} and DB record: {db_results}"
            email_draft = await self.call_llm(prompt, system_instruction="You are a professional customer support representative.")
            
            # Step 4: Send the response email
            await self.check_status_and_apply_governance(db_session)
            
            email_args = {
                "to_address": "user@test.com",
                "subject": "Your Refund Request Status",
                "body": email_draft
            }
            
            try:
                execute_tool("send_email", email_args)
            except Exception as e:
                session_span.set_status(trace.StatusCode.ERROR, str(e))
                raise e

            session_span.set_status(trace.StatusCode.OK, "Support session finished successfully")
            return {"status": "success", "message": "Email sent to customer"}
