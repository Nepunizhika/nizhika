# pip3 install transformers
# python3 deepseek_tokenizer.py
import transformers

class Deepseek_tokenizer:
    CHAT_TOKENIZER_DIR = r".\src\tools\tokenizer"

    @staticmethod
    def get_tokens(input):
        tokenizer = transformers.AutoTokenizer.from_pretrained( 
                Deepseek_tokenizer.CHAT_TOKENIZER_DIR, trust_remote_code=True
                )

        result = tokenizer.encode(input)
        return len(result)

