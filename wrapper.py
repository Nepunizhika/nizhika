

# def main(stdscr):
#     curses.curs_set(0)
    
#     # 1. 父窗口写入内容
#     stdscr.addstr(0, 0, "This is the PARENT window content.")
#     stdscr.addstr(1, 0, "Press any key to open child window...")
#     stdscr.refresh()
#     x,y = stdscr.getmaxyx()
#     print(f"x:{x};y:{y}")
#     stdscr.getch()

from src.cls.menus import Menus
a = Menus(['2313123','2133213','3123213'])
a.choose()