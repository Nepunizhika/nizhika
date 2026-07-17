from src.api.connection_model import Connection_model 
import json


class Agent_selector:
    @staticmethod
    def send_message(messages):
        return Connection_model.send_message(messages,prompt=PROMPT)