from src.tools.oi_basic.window import Window

# #确定常量
# YELLOW = '\033[93m'
# RESET = '\033[0m'  # 重置为默认颜色
class Opening():
    
    @staticmethod
    def display():
        window_opening = Window()
        with open('nizhika字符.txt', 'r', encoding='utf-8') as f:
            lines = f.readlines()
            for line in lines:
                line_temp = line.replace('0', '\u25A1')
                window_opening.addstr(line_temp,color=93,end="")
