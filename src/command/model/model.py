import json
from src.cls.menus import Menus


class Model:
    @staticmethod
    def change_model(model_name):
        variables_env = json.load(open("./env/env.json","r",encoding="utf-8"))
        list_models = []
        for key,value in variables_env.items():
            if "model" in key:
                list_models += [value]
        menus = Menus(list_models)
        name_model = menus.display()
        if name_model is None:
            return
        else:
            name_model = name_model.split("\n")[0]       
            variables_running = json.load(open("./variables_running.json","r",encoding="utf-8"))
            variables_running["model_name"] = name_model
            json.dump(variables_running,open("./variables_running.json","w",encoding="utf-8"))
