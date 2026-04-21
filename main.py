from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

model = init_chat_model("qwen/qwen3-32b", model_provider="groq")

@tool
def get_weather(city: str) -> str:
    """Obtiene el clima actual para una ciudad"""
    data = {
        "punta del este": "18°C, soleado",
        "montevideo": "16°C, nublado",
        "monterrey": "27°C, seco"
    }
    return data.get(city.lower(), f"No existen datos para {city}")

checkpointer = InMemorySaver()

agent = create_agent(
    model = model,
    tools=[get_weather],
    system_prompt="Eres un asistente que habla español de manera muy concisa y breve",
    checkpointer=checkpointer
)

config = {"configurable": {"thread_id": "1"}}

while True:
    user_input = input("User: ")
    
    if user_input.lower() in ["salir", "exit"]:
        break

    result = agent.invoke(
        {
            "messages": [{
                "role": "user",
                "content": user_input
            }]
        },
        config=config
    )

    print("Assistant:", result["messages"][-1].content)