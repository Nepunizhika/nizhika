import json
import os
import datetime
from src.tools.time_handle import Time_handle
from src.cli.menus import Menus
from src.cli.load_session import Load_session

class Resume:
    #会话存储路径
    PATH_SESSIONS = json.load(open(r".\env\env.json", "r", encoding="utf-8")).get("path_sessions")

    @staticmethod
    def resume_session():
        #该方法给用户展示会话历史并进行选择
        json_metadata_sessions = json.load(open(os.path.join(Resume.PATH_SESSIONS,"metadata_sessions.json"),"r",encoding="utf-8"))
        tuples_metadata_sessions = sorted(json_metadata_sessions.items(),key=lambda x:x[1]["time_of_session"],reverse=True)
        json_metadata_sessions = {tuple_metadata_sessions[0]:tuple_metadata_sessions[1] for tuple_metadata_sessions in tuples_metadata_sessions}

        time_now = Time_handle.get_current_time()
        list_sessions = []
        for json_metadata_session in json_metadata_sessions.values():
            delta_time = Time_handle.get_diff_formatted_time(json_metadata_session["time_of_session"],time_now)
            session = f"{json_metadata_session["outline"]}\n{delta_time}"
            list_sessions += [session]
        menus = Menus(list_sessions)
        idx_session = menus.choose()
        if idx_session is None:
            return
        else:
            name_session = list(json_metadata_sessions.keys())[idx_session]
            window_session = Load_session.load_session(name_session)
            return window_session
        


