import asyncio
from opentelemetry import trace
from backend.agents.base_agent import BaseAgent, AgentKilledException
from backend.agents.tools import execute_tool

tracer = trace.get_tracer("castellan-agents")

class CodeReviewerAgent(BaseAgent):
    def __init__(self, agent_id: str):
        super().__init__(agent_id, "Tribunal Code Auditor", "code_reviewer")

    async def run(self, session_id: str, db_session, fail_loop: bool = False):
        """Simulates code reviewing, checking governance status after each step."""
        with tracer.start_as_current_span("agent_session:code_reviewer") as session_span:
            session_span.set_attribute("agent.session_id", session_id)
            session_span.set_attribute("agent.id", str(self.agent_id))
            session_span.set_attribute("agent.name", self.name)
            
            pr_id = 404
            
            # Step 1: Check status and fetch PR diff
            await self.check_status_and_apply_governance(db_session)
            
            if fail_loop:
                # Runaway tool loop (simulates a bug where agent repeatedly calls the tool in a tight loop)
                loop_count = 0
                while True:
                    await self.check_status_and_apply_governance(db_session)
                    loop_count += 1
                    session_span.set_attribute("agent.loop_iterations", loop_count)
                    
                    try:
                        execute_tool("fetch_pr_diff", {"pr_id": pr_id})
                    except AgentKilledException as e:
                        raise e
                    except Exception as e:
                        session_span.set_status(trace.StatusCode.ERROR, str(e))
                        raise e
                    
                    # Yield CPU control and simulate tool latency
                    await asyncio.sleep(0.5)
            
            # Normal Flow
            try:
                diff_data = execute_tool("fetch_pr_diff", {"pr_id": pr_id})
            except Exception as e:
                session_span.set_status(trace.StatusCode.ERROR, str(e))
                raise e

            # Step 2: Call LLM to review code changes
            await self.check_status_and_apply_governance(db_session)
            
            prompt = f"Perform a strict security code review for this diff:\n{diff_data['diff']}"
            review_comments = await self.call_llm(prompt, system_instruction="You are an expert security engineer and code reviewer.")
            
            # Step 3: Comment on the PR
            await self.check_status_and_apply_governance(db_session)
            
            try:
                execute_tool("comment_on_pr", {"pr_id": pr_id, "comment": review_comments})
            except Exception as e:
                session_span.set_status(trace.StatusCode.ERROR, str(e))
                raise e
                
            # Step 4: Approve the PR
            await self.check_status_and_apply_governance(db_session)
            
            try:
                execute_tool("approve_pr", {"pr_id": pr_id})
            except Exception as e:
                session_span.set_status(trace.StatusCode.ERROR, str(e))
                raise e

            session_span.set_status(trace.StatusCode.OK, "Review session finished successfully")
            return {"status": "success", "message": "PR reviewed and approved"}
