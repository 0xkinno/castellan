import time
import json
from opentelemetry import trace
from pydantic import BaseModel, Field, ValidationError

tracer = trace.get_tracer("castellan-tools")

# Schema definitions using Pydantic
class SearchFAQSchema(BaseModel):
    query: str = Field(..., description="Query string to search in FAQ")

class DatabaseQuerySchema(BaseModel):
    query: str = Field(..., description="SQL-like database query")

class SendEmailSchema(BaseModel):
    to_address: str = Field(..., description="Recipient email address")
    subject: str = Field(..., description="Email subject line")
    body: str = Field(..., description="Email body content")

class FetchPrDiffSchema(BaseModel):
    pr_id: int = Field(..., description="ID of the pull request")

class CommentOnPrSchema(BaseModel):
    pr_id: int = Field(..., description="ID of the pull request")
    comment: str = Field(..., description="Comment content")

class ApprovePrSchema(BaseModel):
    pr_id: int = Field(..., description="ID of the pull request")

class FetchDataBatchSchema(BaseModel):
    batch_size: int = Field(..., description="Number of records to fetch")

class TransformRecordsSchema(BaseModel):
    records: list = Field(..., description="List of raw records to transform")

class SaveToWarehouseSchema(BaseModel):
    records: list = Field(..., description="List of transformed records to save")


# Tool Registry
TOOL_SCHEMAS = {
    "search_faq": SearchFAQSchema,
    "database_query": DatabaseQuerySchema,
    "send_email": SendEmailSchema,
    "fetch_pr_diff": FetchPrDiffSchema,
    "comment_on_pr": CommentOnPrSchema,
    "approve_pr": ApprovePrSchema,
    "fetch_data_batch": FetchDataBatchSchema,
    "transform_records": TransformRecordsSchema,
    "save_to_warehouse": SaveToWarehouseSchema,
}

def execute_tool(name: str, args: dict, fail_schema: bool = False):
    """Executes a simulated tool call, wraps it in a span, and validates input schema."""
    with tracer.start_as_current_span(f"tool_call:{name}") as span:
        span.set_attribute("gen_ai.tool.name", name)
        span.set_attribute("gen_ai.tool.parameters", json.dumps(args))
        
        # Validation
        schema = TOOL_SCHEMAS.get(name)
        if not schema:
            span.set_status(trace.StatusCode.ERROR, f"Unknown tool: {name}")
            span.set_attribute("error", True)
            raise ValueError(f"Tool {name} not found in registry")
        
        if fail_schema:
            # Injecting schema failure (for Hallucination Detection)
            span.set_attribute("error.type", "ValidationError")
            span.set_attribute("schema.validation_failed", True)
            span.set_status(trace.StatusCode.ERROR, "Schema validation failed (simulated)")
            raise ValidationError.from_exception_data(
                "Simulated Schema Violation",
                [{"loc": ("args",), "msg": "Field schema is corrupted", "type": "value_error"}]
            )

        try:
            # Validate input using Pydantic
            schema(**args)
        except ValidationError as e:
            span.set_attribute("error.type", "ValidationError")
            span.set_attribute("schema.validation_failed", True)
            span.set_status(trace.StatusCode.ERROR, str(e))
            raise e

        # Mock implementations
        if name == "search_faq":
            time.sleep(0.1)
            span.set_attribute("faq.results_count", 3)
            return {"status": "success", "results": ["FAQ 1: Checkouts", "FAQ 2: Refunds"]}
        
        elif name == "database_query":
            span.set_attribute("db.system", "postgresql")
            span.set_attribute("db.operation", "SELECT")
            span.set_attribute("db.statement", args.get("query", ""))
            time.sleep(0.15)
            return {"status": "success", "rows": [{"id": 1, "name": "Test User"}]}
            
        elif name == "send_email":
            span.set_attribute("http.url", "https://api.emailprovider.com/v1/send")
            span.set_attribute("http.method", "POST")
            time.sleep(0.2)
            return {"status": "sent", "message_id": "msg_123456"}
            
        elif name == "fetch_pr_diff":
            time.sleep(0.1)
            return {"status": "success", "diff": "@@ -1,3 +1,4 @@\n-def test():\n-    pass\n+def test():\n+    return True"}
            
        elif name == "comment_on_pr":
            time.sleep(0.08)
            return {"status": "success", "comment_id": 9876}
            
        elif name == "approve_pr":
            time.sleep(0.12)
            return {"status": "approved"}
            
        elif name == "fetch_data_batch":
            time.sleep(0.05)
            return {"status": "success", "records": [{"id": i, "val": i*10} for i in range(args.get("batch_size", 10))]}
            
        elif name == "transform_records":
            time.sleep(0.1)
            return {"status": "success", "records": [{"id": r["id"], "val": r["val"] + 1} for r in args.get("records", [])]}
            
        elif name == "save_to_warehouse":
            span.set_attribute("db.system", "clickhouse")
            span.set_attribute("db.operation", "INSERT")
            time.sleep(0.2)
            return {"status": "saved", "count": len(args.get("records", []))}
