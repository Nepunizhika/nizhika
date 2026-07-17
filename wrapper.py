from src.tools.oi_basic.window import Window
from src.cli.opening import Opening
from src.command.command_handle import Command_handle
from src.api.connection_model import Connection_model 
from src.session.session_handle import Session_Handle
import re
import os
import json

#常量
PATTERN_COMMAND = r"/.+[　]"
CODE_NOT_COMMAND = 400
with open("./env/env.json","r",encoding="utf-8") as f:
    json_env = json.load(f)
    PATH_SESSIONS = json_env["path_sessions"]

#运行时变量
window_session = None
session_name = ""
index_context = 0
index_record = 0
json_context = {}
messages = []
handle_session = Session_Handle()
api = Connection_model()

#加载开场
Opening.display()
while(True):
    try:
        input_user = input("\033[7m>")
        
        print("\033[0m",end="")
        #检测command
        if input_user[0] == "/":
            match_command = re.match(PATTERN_COMMAND,input_user)
            if match_command is None:
                match_command = input_user[1:]
            else:
                match_command = input_user[1:].split(" ")[0]
            result = Command_handle.command_resolve(match_command)
            if result is not None and result != CODE_NOT_COMMAND:
                #说明此时为resume命令
                if window_session is not None:
                    window_session.clear()
                window_session = result
                continue

        if window_session is None:
            #创建新对话
            session_name = handle_session.create_session(input_user)
            window_session = Window()

        handle_session.add_text_to_session(session_name,"Input",input_user)
        messages = handle_session.create_messages(session_name,input_user)
        response = api.send_message(messages)
        for res in response:
            window_session.addstr(res,0)
            handle_session.add_text_to_context(session_name,"assistant",res)
            handle_session.add_text_to_session(session_name,"Output",res)
    except:
        continue
