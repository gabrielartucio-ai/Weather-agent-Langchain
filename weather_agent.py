from datetime import datetime
from zoneinfo import ZoneInfo
from dotenv import load_dotenv
from agent import Agent
from config_app import ConfigApp

class WeatherAgent:

    def __init__(self):
        load_dotenv()
        self.config = ConfigApp()
        self.agent = Agent(self.config)

    def _print_welcome(self) -> None:
        now = datetime.now(ZoneInfo(self.config.TIMEZONE)).strftime("%Y-%m-%d %H:%M")
        print("=" * 40)
        print("Weather Assistant")
        print(f"Hoy es {now}")
        print("=" * 40)
        print("\nBienvenido. ¿En qué puedo ayudarte?")
        print(f"Escribe {' o '.join(self.config.EXIT_COMMANDS)} para terminar.\n")

    def run(self) -> None:
        self._print_welcome()
        while True:
            user_input = input("User: ").strip()
            if not user_input:
                continue
            if user_input.lower() in self.config.EXIT_COMMANDS:
                print("¡Hasta luego!")
                break
            response = self.agent.invoke(user_input)
            print(f"Assistant: {response}\n")

if __name__ == "__main__":
    WeatherAgent().run()