from src.api.connection_model import Connection_model 
import json

with open(r"configuration\prompt_selector.json", "r", encoding="utf-8") as f:
    json_prompt = json.load(f)
    PROMPT = json_prompt["prompt"]



class Agent_selector:
    @staticmethod
    def send_message(messages):
        api = Connection_model()

        return api.send_message(messages,prompt=PROMPT)