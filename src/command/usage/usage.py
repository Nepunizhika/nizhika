import requests
import json
class Usage:
    json_env = json.load(open(r".\env\env.json", "r", encoding="utf-8"))
    URL_USAGE = json_env["url_usage"]

    # TOKEN = json_env["token"]
    TOKEN = json.load(open(r".\TOKEN.json", "r", encoding="utf-8"))
    TOKEN = TOKEN["token"]

    @staticmethod
    def usage_query():
        payload={}
        headers = {
        'Accept': 'application/json',
        'Authorization': TOKEN
        }

        response = requests.request("GET", Usage.URL_USAGE, headers=headers, data=payload)
        json_response = json.loads(response.text)
        print(json_response["balance_infos"])