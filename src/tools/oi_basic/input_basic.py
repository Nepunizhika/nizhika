import os
import sys

if os.name == 'nt':  # Windows系统
        import msvcrt
else:  # Linux/macOS系统
        import termios, tty

class Input_basic():
    @staticmethod
    def getch():
        if os.name == 'nt':  # Windows系统
            return msvcrt.getch()
        else:  # Linux/macOS系统
            fd = sys.stdin.fileno()
            old_settings = termios.tcgetattr(fd)
            try:
                tty.setcbreak(fd)
                ch = sys.stdin.read(1)
            finally:
                termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
            return ch