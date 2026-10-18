from creature import Creature
from registry import Registry

class CommandHandler:
    def __init__(self):
        self.init_registry = Registry()

    def execute(self, cmd, args=None):
        if cmd == "new":
            pass
        elif cmd == "del":
            pass
        elif cmd == "save":
            pass
        elif cmd == "load":
            pass
        elif cmd in self.init_registry.get_names():
            pass
        else:
            try:
                print(int(cmd))
            except ValueError:
                print("Invalid Input")
