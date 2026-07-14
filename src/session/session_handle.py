import json
import os
import uuid
import shutil
from tools.time_handle import Time_handle

class Session_Handle:
    def __init__(self):
        #读取环境常量
        PATH_ENV = "./env/env.json"
        json_env = json.load(open(PATH_ENV,"r",encoding="utf-8")) if os.path.exists(PATH_ENV) else {}
        self.PATH_SESSION = json_env.get("path_session")
        self.CAPACITY_MAX_OF_SESSION = json_env.get("capacity_max_of_session")

    #用于检测当前的会话记录大小是否超过上限
    def check_log_size_underceil(self, session_name):
        if session_name in self.PATH_SESSION:
            path_log = os.path.join(self.PATH_SESSION, session_name, "log")
            list_logs = os.listdir(path_log)
            size_log_last = os.path.getsize(os.path.join(path_log, list_logs[-1]))
            if size_log_last < self.CAPACITY_MAX_OF_SESSION:
                return True  # 未超过上限
            else:
                return False  # 超过上限


    #用于创建单条会话记录
    def create_record(self,type_of_record, content_of_record):
        time_now = Time_handle()
        record_session = f"{type_of_record}|{time_now}|{content_of_record}"
        return record_session

    
    #用于往已有的会话中添加新的消息
    def add_record_to_session(self, session_name, record):
        if session_name in self.path_session:
            list_logs = os.listdir(os.path.join(self.PATH_SESSION, session_name, "log"))
            #判断是否存在log文件，如果不存在则创建一个新的log文件
            if not list_logs:
                log_path = os.path.join(self.PATH_SESSION, session_name, "log", "log_session_0.log")
                os.path.mknod(log_path)  # 创建一个新的log文件
            else:
                log_path = os.path.join(self.PATH_SESSION, session_name, "log", list_logs[-1])
            #判断当前log文件是否超过上限
            if os.path.getsize(log_path) < self.CAPACITY_MAX_OF_SESSION:
                with open(log_path, 'a', encoding='utf-8') as log_file:
                    log_file.write(record + "\n")
            else:
                #如果超过上限，则创建新的log文件
                new_log_index = len(list_logs)
                new_log_path = os.path.join(self.PATH_SESSION, session_name, "log", f"log_session_{new_log_index}.log")
                with open(new_log_path, 'a', encoding='utf-8') as log_file:
                    log_file.write(record + "\n")


    #用于创建新会话文件夹
    def create_session(self):
        #生成唯一的会话文件夹
        while(True):
            uuid_str = str(uuid.uuid4().hex)  # 使用UUID生成唯一的会话名称
            session_name = ("session_" + uuid_str)
            path_session = os.path.join(self.PATH_SESSION, session_name)
            if os.path.exists(path_session):
                continue  # 如果会话文件夹已存在，重新生成UUID
            break
        os.path.mkdir(path_session)
        #创建log文件夹
        path_log = os.path.join(path_session, "log")
        os.path.mkdir(path_log)
        #记录创建会话操作
        self.add_record_to_session(session_name, self.create_record("System", "Create a new session."))
        self.add_record_to_session(session_name, self.create_record("System", "Create log_0."))
        return session_name
    
    #用于删除指定的会话文件夹
    def delete_session(self, session_name):
        if session_name in self.PATH_SESSION:
            path_session = os.path.join(self.PATH_SESSION, session_name)
            shutil.rmtree(path_session)  # 删除整个会话文件夹
            
        


        

