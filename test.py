import json
import src.api.connection_model

connection_model = src.api.connection_model.Connection_model()


env_data = json.load(open('./env/env.json', 'r', encoding='utf-8'))

#初始化运行时变量
variables_running = json.load(open('./variables_running.json', 'r', encoding='utf-8'))
for variable in variables_running.keys():
    variables_running[variable] = ""
variables_running["model_name"] = env_data["model_base"]
json.dump(variables_running,open('./variables_running.json', 'w', encoding='utf-8'))




#等待输入
while(True):
    text_input = input("")
    #处理skill
    if text_input[0] == '/':
        #
    response = connection_model.send_message(text_input)
    print(f'AI的回复是：{response}')