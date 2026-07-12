import anthropic

class Connection_model:
    def __init__(self):
        self.client = anthropic.Anthropic()
        with open("configuration/prompt_init.json", "r", encoding="utf-8") as f:
            self.prompt_init = f.read()

    def send_message(self, input_user):
        message = self.client.messages.create(
            model="deepseek-v4-flash",
            max_tokens=1000,
            system=self.prompt_init,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": input_user
                        }
                    ]
                }
            ]
        )
        return message.content
