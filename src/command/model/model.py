import json
class model:
    @staticmethod
    def change_model(model_name):
        variables_running = json.load(open("./variables_running.json","r",encoding="utf-8"))
        variables_running["model_name"] = model_name
        json.dump(variables_running,open("./variables_running.json","w",encoding="utf-8"))
