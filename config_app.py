import os

class ConfigApp:
    TIMEZONE: str = "America/Montevideo"
    MODEL: str = "qwen/qwen3-32b"
    MODEL_PROVIDER: str = "groq"
    MEMORY_MAX_MESSAGES: int = 20
    THREAD_ID: str = "1"
    EXIT_COMMANDS: set[str] = {"salir", "exit", "quit"}
    AGENT_DESCRIPTION: str = "Weather Assistant"

