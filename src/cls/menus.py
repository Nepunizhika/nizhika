from src.tools.oi_basic.window import Window
from src.tools.oi_basic.input_basic import Input_basic
import sys
import os
 
KEY_FEATURE_DIRECTION = b'\xe0'
KEY_UP = b'H'
KEY_LEFT = b'K'
KEY_DOWN = b'P'
KEY_RIGHT = b'M'
KEY_ESC = b'\033'
KEY_ENTER = b'\r'
KEY_ENTER_ALIAS = b'\n'


class Menus:
    def __init__(self,list_choices):
        self.window = Window()
        self.list_choices = list_choices

    def choose(self):
        idx = 0
        while(True):
            self.window.clear()  # 清空屏幕
            for idx_,choice in enumerate(self.list_choices):
                if idx_ == idx:
                    self.window.addstr(choice,7)
                else:
                    self.window.addstr(choice,0)
            key = Input_basic.getch()  # 等待按键输入"
            if(key == KEY_ESC):
                self.window.clear()
                return None
            elif(key == KEY_ENTER or key == KEY_ENTER_ALIAS):
                return self.list_choices.get(idx)
            #判断输入是否为方向键
            if key != KEY_FEATURE_DIRECTION:
                continue
            key = Input_basic.getch()
            if(key == KEY_DOWN and idx<len(self.list_choices)-1):
                idx+=1
            elif(key == KEY_UP and idx>0):
                idx-=1



