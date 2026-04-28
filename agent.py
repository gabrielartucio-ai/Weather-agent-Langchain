from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import InMemorySaver
from datetime import datetime
from zoneinfo import ZoneInfo
from tools import Tools
from config_app import ConfigApp

class Agent:

    def __init__(self, config: ConfigApp):
        self.config = config
        self._model = init_chat_model(config.MODEL, model_provider=config.MODEL_PROVIDER)
        self._checkpointer = InMemorySaver()
        self._agent = create_react_agent(
            model=self._model,
            tools=Tools.as_list(),
            prompt=self._build_system_prompt(),
            checkpointer=self._checkpointer,
        )
        self._run_config = {"configurable": {"thread_id": config.THREAD_ID}}

    def _build_system_prompt(self) -> str:
        now = datetime.now(ZoneInfo(self.config.TIMEZONE)).strftime("%Y-%m-%d %H:%M")
        return (
            "Eres un asistente multilingüe. Responde siempre en el idioma del usuario. "
            "Sé conciso y breve. "
            "Los resultados de las tools son datos internos: nunca los traduzcas ni comentes "
            "sus palabras literales, solo usa su contenido para elaborar tu respuesta. "
            f"Fecha y hora de referencia: {now} ({self.config.TIMEZONE})."
        )

    def invoke(self, user_input: str) -> str:
        result = self._agent.invoke(
            {"messages": [{"role": "user", "content": user_input}]},
            config=self._run_config,
        )
        return result["messages"][-1].content

