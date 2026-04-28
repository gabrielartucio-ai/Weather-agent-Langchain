class ConfigApp:
    """Centraliza todas las constantes de configuración de la aplicación."""

    TIMEZONE = "America/Montevideo"
    MODEL = "qwen/qwen3-32b"
    MODEL_PROVIDER = "groq"
    MEMORY_MAX_MESSAGES = 20
    THREAD_ID = "1"
    EXIT_COMMANDS = {"salir", "exit", "quit"}


