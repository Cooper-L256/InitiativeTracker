"""
Parses the die type and rolls the value according to input.
"""
import random

class DiceRoller:
    def roll(qty=1, sides=20, mod=0):
        result = 0
        for i in range(qty):
            result += random.randInt(1, sides)
        result += mod
        return result

    def roll_advantage(qty=1, sides=20, mod=0):
        first_roll = roll(qty, sides, mod)
        second_roll = roll(qty, sides, mod)

        if first_roll >= second_roll:
            return first_roll
        else:
            return second_roll

