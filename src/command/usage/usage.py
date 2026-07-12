import requests

class Usage:
    json_env = open("./env/env.json", "r", encoding="utf-8")
    URL_USAGE = json_env["url_usage"]
    TOKEN = json_env["token"]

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