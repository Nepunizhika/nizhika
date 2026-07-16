import anthropic

class Connection_model:
    def __init__(self):
        self.client = anthropic.Anthropic()
        with open(r"configuration\prompt_init.json", "r", encoding="utf-8") as f:
            self.prompt_init = f.read()
    


    def send_message(self, messages):
        response = self.client.messages.create(
            model="deepseek-v4-flash",
            max_tokens=1000,
            system=self.prompt_init,
            messages=messages
        )
        #将收到的response依次拆分
        list_response = []
        for message in response.content:
            content = getattr(message,message.type)
            list_response += [content]

        return list_response
