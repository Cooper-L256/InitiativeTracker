from registry import initiative


class CommandHandler:
    def execute(self, cmd_name, args=None):
        if cmd_name == "new":
            pass
        elif cmd_name == "del":
            pass
        elif cmd_name == "save":
            pass
        elif cmd_name == "load":
            pass
        elif cmd_name in initiative.get_names():
            pass
        else:
            try:
                print(int(cmd_name))
            except ValueError:
                print("Invalid input")
