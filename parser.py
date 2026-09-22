"""
Tokenizes user input and separates command types for commands.py.
"""

import registry

class Parser:
    def parse(cmd):
        tokens = cmd.split("")
        type = ""

        if tokens[0] == "new" or tokens[0] == "del":
                type = "management"
        elif tokens[0] == "roll":
            type = "roll"
        elif tokens[0] in registry.get_init_list():
            type = "attribute"
        else:
            type = "invalid"

            return tokens, type
