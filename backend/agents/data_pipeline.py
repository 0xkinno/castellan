import asyncio
from opentelemetry import trace
from backend.agents.base_agent import BaseAgent
from backend.agents.tools import execute_tool

tracer = trace.get_tracer("castellan-agents")

class DataPipelineAgent(BaseAgent):
    def __init__(self, agent_id: str):
        super().__init__(agent_id, "Chronicle Data Pipeline", "data_pipeline")

    async def run(self, session_id: str, db_session, fail_cost: bool = False):
        """Simulates data processing pipeline, checking governance status after each step."""
        with tracer.start_as_current_span("agent_session:data_pipeline") as session_span:
            session_span.set_attribute("agent.session_id", session_id)
            session_span.set_attribute("agent.id", str(self.agent_id))
            session_span.set_attribute("agent.name", self.name)
            
            # Step 1: Check status and fetch data batch
            await self.check_status_and_apply_governance(db_session)
            
            try:
                batch_data = execute_tool("fetch_data_batch", {"batch_size": 25})
            except Exception as e:
                session_span.set_status(trace.StatusCode.ERROR, str(e))
                raise e

            # Step 2: Check status and transform records
            await self.check_status_and_apply_governance(db_session)
            
            try:
                transformed_data = execute_tool("transform_records", {"records": batch_data.get("records", [])})
            except Exception as e:
                session_span.set_status(trace.StatusCode.ERROR, str(e))
                raise e

            # Step 3: Call LLM to validate the transformed schemas or enrich descriptions
            await self.check_status_and_apply_governance(db_session)
            
            if fail_cost:
                # Cost runaway: Call the LLM in a rapid loop with a heavy instruction to generate high token billing
                for i in range(5):
                    await self.check_status_and_apply_governance(db_session)
                    heavy_prompt = f"Run exhaustive data schema analysis for this batch iteration {i}: {transformed_data}. Generate a detailed 1000-word explanation."
                    await self.call_llm(heavy_prompt, system_instruction="You are an extremely wordy and detailed enterprise data validator. Explain every detail exhaustively.")
            else:
                # Normal operation: simple validation call
                prompt = f"Validate schema formatting for this data: {transformed_data}"
                await self.call_llm(prompt, system_instruction="You are a quick data validator. Reply in one sentence.")

            # Step 4: Save to ClickHouse data warehouse
            await self.check_status_and_apply_governance(db_session)
            
            try:
                execute_tool("save_to_warehouse", {"records": transformed_data.get("records", [])})
            except Exception as e:
                session_span.set_status(trace.StatusCode.ERROR, str(e))
                raise e

            session_span.set_status(trace.StatusCode.OK, "Data pipeline batch processed successfully")
            return {"status": "success", "message": "Batch stored in ClickHouse warehouse"}
