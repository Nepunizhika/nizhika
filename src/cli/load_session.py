import os
import json
from src.tools.oi_basic.window import Window
class Load_session:
    #会话存储路径
    PATH_SESSIONS = json.load(open(r".\env\env.json", "r", encoding="utf-8")).get("path_sessions")
    #metadata_session路径
    PATH_METADATA_SESSIONS = os.path.join(PATH_SESSIONS,"metadata_sessions.json")

    @staticmethod
    def load_session(name_of_session):
        path_session = os.path.join(Load_session.PATH_SESSIONS, name_of_session)
        window_session = Window()
        log_last = os.path.join(path_session,"log",os.listdir(os.path.join(path_session,"log"))[-1])
        with open(log_last, 'r', encoding='utf-8') as log_file:
            json_log = json.load(log_file)
            for idx,json_record in json_log.items():
                type_ = json_record["type"]
                line = json_record["content"]
                #如果不是system消息，则恢复对应记录
                if type_ != "System":
                    if type_ == "Input":
                        #如果为input，则使得输出底色为白色
                        window_session.addstr(line,7)
                    else:
                        window_session.addstr(line,0)
        

        return window_session