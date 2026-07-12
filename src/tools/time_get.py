import time

class Time_get():
    def get_current_time(self):
        return time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())

