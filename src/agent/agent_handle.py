from src.api.connection_model import Connection_model 
import json

class Agent_handle:
    @staticmethod
    def agent_generate(messages,prompt,tools_websearch):
        api = Connection_model()
        return api.send_message(messages,prompt,tools_websearch)