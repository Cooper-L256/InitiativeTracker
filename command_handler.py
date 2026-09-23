"""
Takes tokenized commands from parser.py and interprets them based on their command type as indicated by parser.py. Edits creature objects in the registry.
"""

import creature
import registry
from dice_roller import DiceRoller
from parser import Parser

class CommandHandler:
    @classmethod
    def exe_mgmt_cmd(cls, tokens):
        pass

        @classmethod
        def exe_attr_cmd(cls, tokens):
            pass

    @classmethod
    def exe_roll_cmd(cls, tokens):
        qty = tokens[1].split("d")[0]
        sides = tokens[1].split("d")[1]
        if qty == "":
            qty = 1
        else:
            qty = int(qty)
        if sides == "":
            print("Invalid Entry")
            return
        else:
            sides = int(sides)
        mod = 0

        if "-m" in tokens:
            mod = int(tokens[tokens.index("-m") + 1])

        if len(tokens[0]) == 1:
            print(DiceRoller.roll(qty, sides, mod))

    @classmethod
    def execute(cls, cmd):
        tokens, type = Parser.parse(cmd)

        if type == "management":
            pass
        elif type == "attribute":
            cls.exe_attr_cmd(tokens)
        elif type == "roll":
            cls.exe_roll_cmd(tokens)
        else:
            print("Invalid Entry")

    