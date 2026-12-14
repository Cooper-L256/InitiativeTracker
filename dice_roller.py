import random


def roll(roll_cmd):
    result = 0
    qty = int(roll_cmd.group(1)) if roll_cmd.group(1) else 1
    sides = int(roll_cmd.group(2))
    mod = int(roll_cmd.group(3)) if roll_cmd.group(3) else 0

    for i in range(qty):
        result += random.randint(1, sides)

    result += mod

    return str(result)


def roll_direct(qty, sides, mod):
    result = 0

    for i in range(qty):
        result += random.randint(1, sides)
    result += mod

    return result
