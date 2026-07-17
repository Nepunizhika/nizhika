import anthropic
import json

with open(r"configuration\prompt_init.json", "r", encoding="utf-8") as f:
    json_prompt = json.load(f)
    PROMPT = json_prompt["prompt"]

class Connection_model:
    def __init__(self):
        self.client = anthropic.Anthropic()



    def send_message(self, messages,prompt="",tools_web=False):
        if not tools_web :
            response = self.client.messages.create(
                model="deepseek-v4-flash",
                max_tokens=1000,
                system=PROMPT+prompt,
                messages=messages
            )
        else:
            response = self.client.messages.create(
                model="deepseek-v4-flash",
                max_tokens=1000,
                system=PROMPT+prompt,
                messages=messages,
                tools=[{"type": "web_search_20260209", "name": "web_search"}]
            )
        #将收到的response依次拆分
        list_response = []
        for message in response.content:
            if(message.type == "text" or message.type == "thinking"):
                content = getattr(message,message.type)
                list_response += [content]

        return list_response

