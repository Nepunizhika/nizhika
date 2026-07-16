import re

class Window():
    def __init__(self):
        #当前已输出行数
        self.lines = 0
    
    #输出字符串
    def addstr(self,text,color=0,end="\n"):
        pattern = "\n"
        #确定输出行数
        counts_line = re.findall(pattern,text)
        self.lines += (len(counts_line)+1)
        #输出
        print(f"\033[{color}m" + text + "\033[0m",end=end)
    
    #清除自下往上共line行输出
    def clear_lines(self,lines):
        for i in range(lines):
            #回退到输出的最后一行
            print("\033[1F",end="")
            #清空当行
            print("\033[0K",end="")
            self.lines -= 1


    #清空整个window的输出
    def clear(self):
        self.clear_lines(self.lines)
        self.lines = 0

