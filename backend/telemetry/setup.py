import asyncio
from opentelemetry import trace, metrics, _logs
from opentelemetry.sdk.trace import TracerProvider, SpanProcessor
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.exporter.otlp.proto.grpc.metric_exporter import OTLPMetricExporter
from opentelemetry.sdk._logs import LoggerProvider
from opentelemetry.sdk._logs.export import BatchLogRecordProcessor
from opentelemetry.exporter.otlp.proto.grpc._log_exporter import OTLPLogExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor
from opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor

from backend.config import settings

# Sentinel span queue for real-time analysis
sentinel_queue = asyncio.Queue()
loop_ref = None

class SentinelSpanProcessor(SpanProcessor):
    """Custom SpanProcessor that forwards finished spans to Sentinel queue"""
    def on_start(self, span, parent_context=None):
        pass

    def on_end(self, span):
        global loop_ref
        if loop_ref and not loop_ref.is_closed():
            # Extract span info into a serializable dict
            span_data = {
                "name": span.name,
                "context": {
                    "trace_id": format(span.context.trace_id, "032x"),
                    "span_id": format(span.context.span_id, "16x"),
                },
                "parent_id": format(span.parent.span_id, "16x") if span.parent else None,
                "start_time": span.start_time,
                "end_time": span.end_time,
                "attributes": dict(span.attributes),
            }
            # Put in queue thread-safely
            try:
                loop_ref.call_soon_threadsafe(sentinel_queue.put_nowait, span_data)
            except Exception:
                pass

def init_telemetry(app=None, engine=None):
    global loop_ref
    try:
        loop_ref = asyncio.get_running_loop()
    except RuntimeError:
        pass

    resource = Resource.create(attributes={
        "service.name": settings.SERVICE_NAME,
        "service.version": "1.0.0"
    })

    # Tracer setup
    tracer_provider = TracerProvider(resource=resource)
    otlp_trace_exporter = OTLPSpanExporter(endpoint=settings.SIGNOZ_OTLP_ENDPOINT, insecure=True)
    tracer_provider.add_span_processor(BatchSpanProcessor(otlp_trace_exporter))
    tracer_provider.add_span_processor(SentinelSpanProcessor())
    trace.set_tracer_provider(tracer_provider)

    # Meter setup
    metric_reader = PeriodicExportingMetricReader(
        OTLPMetricExporter(endpoint=settings.SIGNOZ_OTLP_ENDPOINT, insecure=True)
    )
    meter_provider = MeterProvider(resource=resource, metric_readers=[metric_reader])
    metrics.set_meter_provider(meter_provider)

    # Logger setup
    logger_provider = LoggerProvider(resource=resource)
    otlp_log_exporter = OTLPLogExporter(endpoint=settings.SIGNOZ_OTLP_ENDPOINT, insecure=True)
    logger_provider.add_log_record_processor(BatchLogRecordProcessor(otlp_log_exporter))
    _logs.set_logger_provider(logger_provider)

    # Auto-instrumentation
    if app:
        FastAPIInstrumentor.instrument_app(app)
    if engine:
        SQLAlchemyInstrumentor().instrument(engine=engine.sync_engine)
    HTTPXClientInstrumentor().instrument()

    print("OpenTelemetry SDK initialized successfully")
