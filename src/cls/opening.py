
#确定常量
YELLOW = '\033[93m'
RESET = '\033[0m'  # 重置为默认颜色

with open('nizhika字符.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    for line in lines:
        line_temp = line.replace('0', '\u25A1')
        print(YELLOW + line_temp + RESET, end='')