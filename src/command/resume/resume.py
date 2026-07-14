import json
import os
import datetime
from src.tools.time_handle import Time_handle
from src.cls.menus import Menus
from src.cls.load_session import Load_session

class Resume:
    #会话存储路径
    PATH_SESSIONS = json.load(open("./env/env.json", "r", encoding="utf-8")).get("path_sessions")

    @staticmethod
    def resume_session():
        #该方法给用户展示会话历史并进行选择
        json_metadata_sessions = json.load(open(os.path.join(Resume.PATH_SESSIONS,"metadata_sessions"),"r",encoding="utf-8"))
        json_metadata_sessions.sort(key=lambda x:x.value()["time_of_session"],reversed=True)
        time_now = Time_handle.get_current_time()
        list_sessions = []
        for json_metadata_session in json_metadata_sessions.values():
            delta_time = Time_handle.get_diff_formatted_time(json_metadata_session["time_of_session"],time_now)
            session = f"{json_metadata_session["outline"]}\n{delta_time}"
            list_sessions += [session]
        menus = Menus(list_sessions)
        name_session = menus.display()
        if name_session is None:
            return
        else:
            name_session = name_session.split("\n")[0]
            Load_session(name_session)
        


