"""
Tokenizes user input and separates command types for commands.py.
"""

from registry import Registry

class Parser:
    @classmethod
    def parse(cls, cmd):
        tokens = cmd.split(" ")
        type = ""

        if tokens[0] == "new" or tokens[0] == "del":
                type = "management"
        elif tokens[0] == "r":
            type = "roll"
        elif tokens[0] in Registry.get_init_list():
            type = "attribute"

        return tokens, type
