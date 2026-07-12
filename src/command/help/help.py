import json

class Help:
    @staticmethod
    def display_help(self):
        json_metadata_command = json.load(open("./src/command/metadata_command.json", "r", encoding="utf-8"))

        for command, metadata in json_metadata_command.items():
            description = metadata.get("description", "")
            arguments = metadata.get("arguments", "")
            print(f"--{command:<10}{description}")
