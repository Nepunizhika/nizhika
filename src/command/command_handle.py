from src.command.help.help import Help
from src.command.clear.clear import Clear
from src.command.exit.exit import Exit
from src.command.model.model import Model
from src.command.resume.resume import Resume
from src.command.usage.usage import Usage

#定义常量
CODE_NOT_COMMAND = 400

class Command_handle:
    @staticmethod
    def command_resolve(command):
        match command:
            case "help":
                Help.display_help()
            case "exit":
                Exit.exit()
            case "quit":
                Exit.exit()
            case "model":
                Model.change_model()
            case "resume":
                Resume.resume_session()
            case "usage":
                Usage.usage_query()
            case _:
                return CODE_NOT_COMMAND