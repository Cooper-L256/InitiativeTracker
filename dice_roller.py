"""
Parses the die type and rolls the value according to input.
"""
import random

class DiceRoller:
    @classmethod
    def roll(cls, qty, sides, mod):
        result = 0
        for i in range(qty):
            result += random.randint(1, sides)
        result += mod
        return result

    @classmethod
    def roll_advantage(cls, qty, sides, mod):
        first_roll = cls.roll(qty, sides, mod)
        second_roll = cls.roll(qty, sides, mod)
    
        if first_roll >= second_roll:
            return first_roll
        else:
            return second_roll

    @classmethod
    def roll_adisadvantage(cls, qty, sides, mod):
        first_roll = cls.roll(qty, sides, mod)
        second_roll = cls.roll(qty, sides, mod)

        if first_roll <= second_roll:
            return first_roll
        else:
            return second_roll
