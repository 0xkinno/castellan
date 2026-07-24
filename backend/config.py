import os

class Settings:
    # SigNoz endpoints (from Foundry install)
    SIGNOZ_OTLP_ENDPOINT: str = os.getenv("SIGNOZ_OTLP_ENDPOINT", "http://localhost:4317")
    SIGNOZ_OTLP_HTTP_ENDPOINT: str = os.getenv("SIGNOZ_OTLP_HTTP_ENDPOINT", "http://localhost:4318")
    SIGNOZ_MCP_URL: str = os.getenv("SIGNOZ_MCP_URL", "http://localhost:8000/mcp")
    SIGNOZ_API_KEY: str = os.getenv("SIGNOZ_API_KEY", "")
    SIGNOZ_UI_URL: str = os.getenv("SIGNOZ_UI_URL", "http://localhost:8080")

    # Castellan's own Postgres (port 5433, not 5432 which is SigNoz's)
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql+asyncpg://castellan:castellan_dev@localhost:5433/castellan")

    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")
    
    # LLM configuration
    LLM_PROVIDER: str = os.getenv("LLM_PROVIDER", "groq")  # 'groq', 'google', 'openai'
    GROQ_MODEL: str = os.getenv("GROQ_MODEL", "llama-3.1-70b-versatile")
    GOOGLE_MODEL: str = os.getenv("GOOGLE_MODEL", "gemini-1.5-flash")

    SERVICE_NAME: str = "castellan"
    CORS_ORIGINS: list = ["*"]

settings = Settings()
