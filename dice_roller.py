import random
import re


def roll(roll_cmd):
    result = 0
    qty = int(roll_cmd.group(1)) if roll_cmd.group(1) else 1
    sides = int(roll_cmd.group(2))
    mod = int(roll_cmd.group(3)) if roll_cmd.group(3) else 0

    if qty < 1 or sides < 1:
        return "Invalid"

    for i in range(qty):
        result += random.randint(1, sides)
    
    result += mod

    if result < 0:
        return "Invalid"

    return str(result)
