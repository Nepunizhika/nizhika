import json
import os
import uuid
import shutil
from src.tools.time_handle import Time_handle
from src.tools.tokenizer.deepseek_tokenizer import Deepseek_tokenizer

class Session_Handle:
    def __init__(self):
        #读取环境常量
        PATH_ENV = r".\env\env.json"
        PATH_CONFIGURATION = r".\configuration\variables.json"
        json_env = json.load(open(PATH_ENV,"r",encoding="utf-8")) if os.path.exists(PATH_ENV) else {}
        json_configuration = json.load(open(PATH_CONFIGURATION,"r",encoding="utf-8")) if os.path.exists(PATH_CONFIGURATION) else {}
        self.PATH_SESSION = json_env.get("path_sessions")
        self.CAPACITY_MAX_OF_SESSION = json_env.get("capacity_max_of_session")
        self.CAPACITY_MAX_OF_CONTEXT = json_env.get("capacity_max_of_context")
        self.TOKENS_MAX = json_configuration.get("tokens_max")

    #用于检测当前的会话记录大小是否超过上限
    def check_log_size_underceil(self, session_name):
        if session_name in self.PATH_SESSION:
            path_log = os.path.join(self.PATH_SESSION, session_name, "log")
            list_logs = os.listdir(path_log)
            size_log_last = os.path.getsize(os.path.join(path_log, list_logs[-1]))
            if size_log_last < self.CAPACITY_MAX_OF_SESSION * 1024 * 1024:
                return True  # 未超过上限
            else:
                return False  # 超过上限
    
    #用于检测当前的上下文记录大小是否超过上限
    def check_context_size_underceil(self, session_name):
        if session_name in self.PATH_SESSION:
            path_context = os.path.join(self.PATH_SESSION, session_name, "context")
            list_contexts = os.listdir(path_context)
            list_contexts.remove("cache_context.json")
            size_context_last = os.path.getsize(os.path.join(path_context, list_contexts[-1]))
            if size_context_last < self.CAPACITY_MAX_OF_SESSION * 1024 * 1024:
                return True  # 未超过上限
            else:
                return False  # 超过上限


    #用于创建单条会话记录
    def create_record_session(self,type_of_record, content_of_record):
        time_now = Time_handle().get_current_time()
        record_session = {"type":f"{type_of_record}",
                        "time":f"{time_now}",
                        "content":f"{content_of_record}"
                        }
        return record_session
    
    #用于创建单条上下文记录
    def create_record_context(self,type_of_record, content_of_context):
        record_context = {"role":type_of_record,"content":content_of_context}
        return record_context

    
    #用于往已有的会话中添加新的消息
    def add_record_to_session(self, session_name, record):
        list_sessions = os.listdir(self.PATH_SESSION)
        if session_name in list_sessions:
            list_logs = os.listdir(os.path.join(self.PATH_SESSION, session_name, "log"))
            #判断是否存在log文件，如果不存在则创建一个新的log文件
            if not list_logs:
                log_path = os.path.join(self.PATH_SESSION, session_name, "log", "log_session_0.json")
                with open(log_path,"w",encoding="utf-8") as f:
                    json.dump({},f)# 创建一个新的log文件
            else:
                log_path = os.path.join(self.PATH_SESSION, session_name, "log", list_logs[-1])
            #判断当前log文件是否超过上限
            if os.path.getsize(log_path) < self.CAPACITY_MAX_OF_SESSION * 1024 * 1024:
                with open(log_path, 'r', encoding='utf-8') as log_file:
                    json_log = json.load(log_file)
                json_log.update({len(json_log):record})
                with open(log_path, 'w', encoding='utf-8') as log_file:
                    json.dump(json_log,log_file)
            else:
                #如果超过上限，则创建新的log文件
                new_log_index = len(list_logs)
                new_log_path = os.path.join(self.PATH_SESSION, session_name, "log", f"log_session_{new_log_index}.log")
                with open(new_log_path, 'r', encoding='utf-8') as log_file:
                    json_log = json.load(log_file)
                json_log.update({len(json_log):record})
                with open(new_log_path, 'w', encoding='utf-8') as log_file:
                    json.dump(json_log,log_file)
    
    #用于往已有的上下文中添加新的消息
    def add_record_to_context(self, session_name, record):
        list_sessions = os.listdir(self.PATH_SESSION)
        if session_name in list_sessions:
            json_metadata_session = json.load(open(os.path.join(self.PATH_SESSION,"metadata_sessions.json"), 'r', encoding='utf-8'))
            index_context = json_metadata_session[f"{session_name}"]["index_context"]
            index_record = json_metadata_session[f"{session_name}"]["index_record"]


            list_contexts = os.listdir(os.path.join(self.PATH_SESSION, session_name, "context"))
            #计算record的tokens
            tokens_record = Deepseek_tokenizer.get_tokens(record["content"])
            record_context = record.copy()

            # #判断是否存在context文件，如果不存在则创建一个新的context文件
            # if not list_contexts:
            #     context_path = os.path.join(self.PATH_SESSION, session_name, "context", "context_session_0.json")
            #     cache_path = os.path.join(self.PATH_SESSION, session_name, "context", "cache_context.json")
            #     open(context_path,"w",encoding="utf-8")
            #     open(cache_path,"w",encoding="utf-8")
            # else:
            list_contexts.remove("cache_context.json")
            context_path = os.path.join(self.PATH_SESSION, session_name, "context", list_contexts[-1])
            #判断当前context文件是否超过上限
            if os.path.getsize(context_path) < self.CAPACITY_MAX_OF_CONTEXT * 1024 * 1024:
                with open(context_path, 'r', encoding='utf-8') as context_file:
                    json_context_file = json.load(context_file)
                #计算index
                index = len(json_context_file)
                tokens_count = tokens_record
                if index > 0:
                    tokens_count = tokens_record + json_context_file[f"{index-1}"]["tokens_count"]
                record_context["tokens_count"] = tokens_count
                json_context_file.update({index:record_context})
                with open(context_path, 'w', encoding='utf-8') as context_file:
                    json.dump(json_context_file,context_file)
            else:
                #如果超过上限，则创建新的json文件
                new_context_index = len(list_contexts)
                new_context_path = os.path.join(self.PATH_SESSION, session_name, "context", f"context_session_{new_context_index}.json")
                record_context["tokens_count"] = tokens_record
                json_context_file = {0:record_context}
                with open(new_context_path, 'w', encoding='utf-8') as context_file:
                    json.dump(json_context_file,context_file)

            cache_path = os.path.join(self.PATH_SESSION, session_name, "context", "cache_context.json")
            #更新cache_context_json
            json_cache = json.load(open(cache_path, 'r', encoding='utf-8'))
            keys_cache = json_cache.keys()
            if len(keys_cache)==0:
                json_cache = {tokens_record:[record]}
                with open(cache_path, 'w', encoding='utf-8') as f:
                    json.dump(json_cache,f)
                return
            tokens_cache = int(list(json_cache.keys())[0])
            messages = list(json_cache.values())[0]

            index_record_temp = index_record
            index_context_temp = index_context
            if tokens_record + tokens_cache > self.TOKENS_MAX:
                tokens_extra = tokens_record + tokens_cache - self.TOKENS_MAX 
                #移动窗口
                list_contexts = os.listdir(os.path.join(self.PATH_SESSION,"session_name","context"))
                nums_contexts = len(list_contexts) - 1 #去除cache_context.json
                #遍历窗口所有context
                for index in range(index_context,nums_contexts):
                    index_context_temp = index
                    if index == index_context:
                        index_begin = index_record
                    else:
                        index_begin = 0
                    json_context = json.load(open(os.path.join(self.PATH_SESSION,"context", f"context_session_{index}.json"), 'r', encoding='utf-8'))
                    for index_temp in range(index_begin,len(json_context)):
                        tokens_temp = Deepseek_tokenizer.get_tokens(json_context[index_temp])
                        tokens_extra -= tokens_temp
                        tokens_cache -= tokens_temp
                        index_record_temp = index_temp
                        messages.pop(0)
                        if(tokens_extra<=0):
                            break
                    if(tokens_extra<=0):
                        break
            tokens_cache += tokens_record
            messages += [record]


            with open(cache_path, 'w', encoding='utf-8') as f:
                json.dump({tokens_cache:messages},f)

            #更新index_context,index_record
            json_metadata_session[f"{session_name}"]["index_context"] = index_context_temp
            json_metadata_session[f"{session_name}"]["index_record"] = index_record_temp
            with open(os.path.join(self.PATH_SESSION,"metadata_sessions.json"), 'w', encoding='utf-8') as f:
                json.dump(json_metadata_session,f)


    #用于创建新会话
    def create_session(self,content_first):
        #生成唯一的会话文件夹
        while(True):
            uuid_str = str(uuid.uuid4().hex)  # 使用UUID生成唯一的会话名称
            session_name = ("session_" + uuid_str)
            path_session = os.path.join(self.PATH_SESSION, session_name)
            if os.path.exists(path_session):
                continue  # 如果会话文件夹已存在，重新生成UUID
            break
        os.mkdir(path_session)
        #创建log文件夹
        path_log = os.path.join(path_session, "log")
        os.mkdir(path_log)
        #创建context文件夹
        path_context = os.path.join(path_session, "context")
        os.mkdir(path_context)
        #创建cache_context.json
        context_path = os.path.join(self.PATH_SESSION, session_name, "context", "context_session_0.json")
        with open(os.path.join(path_context,"cache_context.json"),"w",encoding="utf-8") as f:
            json.dump({},f)
        with open(context_path,"w",encoding="utf-8") as f:
            json.dump({},f)

        #更新metadate_session.json
        with open(os.path.join(self.PATH_SESSION, "metadata_sessions.json"), 'r', encoding='utf-8') as metadata_file:
            json_metadata = json.load(metadata_file)
        time_now = Time_handle.get_current_time()
        json_metadata.update({session_name:
                              {"time_of_session":time_now,
                               "outline":content_first,
                               "index_context":0,
                               "index_record":0}
                               })
        with open(os.path.join(self.PATH_SESSION, "metadata_sessions.json"), 'w', encoding='utf-8') as metadata_file:
            json.dump(json_metadata,metadata_file)
        #记录创建会话操作
        self.add_record_to_session(session_name, self.create_record_session("System", "Create a new session."))
        self.add_record_to_session(session_name, self.create_record_session("System", "Create log_0."))
        
        return session_name
    
    def add_text_to_session(self,session_name,type_of_text,text):
        self.add_record_to_session(session_name,self.create_record_session(type_of_text,text))


    def add_text_to_context(self,session_name,,type_of_text,text):
        self.add_record_to_session(session_name,self.create_record_session(type_of_text,text))
    

    #用于构建发送给api的message
    def create_messages(self,session_name,message):
        list_sessions = os.listdir(self.PATH_SESSION)
        if session_name in list_sessions:
            record = self.create_record_context("user",message)
            self.add_record_to_context(session_name,record)
            json_cache_context = json.load(open(os.path.join(self.PATH_SESSION, session_name, "context", "cache_context.json"),"r",encoding="utf-8"))
            messages = list(json_cache_context.values())[0]
            print(f"messages:{messages}")
        return messages
    
    #用于删除指定的会话文件夹
    def delete_session(self, session_name):
        list_sessions = os.listdir(self.PATH_SESSION)
        if session_name in list_sessions:
            path_session = os.path.join(self.PATH_SESSION, session_name)
            shutil.rmtree(path_session)  # 删除整个会话文件夹
            
    


        

