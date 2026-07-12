import json
import os

class Resume:
    #会话存储路径
    PATH_SESSIONS = json.load(open("./env/env.json", "r", encoding="utf-8")).get("path_sessions")

    @staticmethod
    def resume_session(name_of_session):
        path_sessions = os.path.listdir(Resume.PATH_SESSIONS)
        if name_of_session in path_sessions:
            print(f"Resuming session: {name_of_session}")
            #读取最后一份会话记录
            log_last = os.path.listdir(os.path.join(Resume.PATH_SESSIONS, name_of_session, "log"))[-1]
            with open(log_last, 'r', encoding='utf-8') as log_file:
                for line in log_file:
                    #如果不是system消息，则恢复对应记录
                    if line[:6] != "SYSTEM":
                        if line[:5] == "INPUT":
                            #如果为input，则使得输出底色为白色
                            print("\033[7" + line.split("|")[2])
                        else:
                            print(line.split("|")[2])
        else:
            print(f"Session '{name_of_session}' does not exist.")
