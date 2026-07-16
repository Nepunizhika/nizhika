from datetime import datetime

class Time_handle():
    @staticmethod
    def get_current_time():
        return datetime.now().isoformat(timespec="seconds")
    
    @staticmethod
    def get_diff_formatted_time(time_prev,time_latter):
        datetime_prev = datetime.strptime(time_prev,"%Y-%m-%dT%H:%M:%S")
        datetime_latter = datetime.strptime(time_latter,"%Y-%m-%dT%H:%M:%S")
        delta_datetime = datetime_latter - datetime_prev
        seconds_delta = delta_datetime.total_seconds()
        #对时间差进行格式化
        second_delta = seconds_delta % 60
        minutes_delta = seconds_delta // 60
        minute_delta = minutes_delta % 60
        hours_delta = minutes_delta // 60
        hour_delta = hours_delta % 24
        day_delta = hours_delta // 24
        if(day_delta>0):
            delta_formatted = f"{day_delta} days ago"
        elif(hour_delta>0):
            delta_formatted = f"{hour_delta} hours ago"
        elif(minute_delta>0):
            delta_formatted = f"{minute_delta} minutes ago"
        elif(second_delta>0):
            delta_formatted = f"{second_delta} seconds ago"
        return delta_formatted

