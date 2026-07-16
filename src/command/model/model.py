import json
from src.cli.menus import Menus


class Model:
    @staticmethod
    def change_model(model_name):
        variables_env = json.load(open(r".\env\env.json","r",encoding="utf-8"))
        list_models = []
        for key,value in variables_env.items():
            if "model" in key:
                list_models += [value]
        menus = Menus(list_models)
        idx_model = menus.choose()
        if idx_model is None:
            return
        else:
            name_model = list_models[idx_model]
            variables_running = json.load(open(r".\variables_running.json","r",encoding="utf-8"))
            variables_running["model_name"] = name_model
            json.dump(variables_running,open(r".\variables_running.json","w",encoding="utf-8"))
