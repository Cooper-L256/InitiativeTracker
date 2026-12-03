import dice_roller
import re
from registry import initiative


def parse_rolls(cmd):
    dice_pattern = re.compile(r'(-?\d*)d(\d+)([+-]\d+)?')
    new_cmd = dice_pattern.sub(dice_roller.roll, cmd)
    
    return new_cmd


def tokenize(cmd):
    tokens = parse_rolls(cmd).split(" ")

    return tokens


def parse_create(tokens):
    ac = 0
    hp = 0
    cons = []
    init = 0
    mod = 0

    for i in range(len(tokens)):
        if tokens[i] == "-ac" and ac == 0:
            try:
                ac = int(tokens[i + 1])
            except ValueError:
                print("Invalid input; AC flag must be proceeded by an integer")
                break
            except IndexError:
                print("Invalid Input; AC flag must have proceeding values")
                break
        elif tokens[i] == "-hp" and hp == 0:
            try:
                hp = int(tokens[i + 1])
            except ValueError:
                 print("Invalid input; HP flag must be proceeded by an integer")
            except IndexError:
                print("Invalid input; HP flag must have proceeding value")
                break
        elif tokens[i] == "-c":
            try:
                cons.append(tokens[i + 1])
            except IndexError:
                print("Invalid input; Condition flag must have proceeding value")
                break
        elif tokens[i] == "-i" and init == 0 and mod == 0:
            try:
                init = int(tokens[i + 1])
            except ValueError:
                print("Invalid input; Initiative flag must be proceeded by an integer")
                break
            except IndexError:
                print("Invalid input; Initiative flag must be proceeded by a value")
                break
        elif tokens[i] == "-m" and mod == 0 and init == 0:
            try:
                mod = int(tokens[i + 1])
            except ValueError:
                print("Invalid input; Modifier flag must be proceeded by an integer")
                break
            except IndexError:
                print("Invalid input; Modifier flag must be proceeded by a value")
                break

    return [ac, hp, cons, init, mod]


def parse(cmd):
    tokens = tokenize(cmd.lower())
    cmd_name = tokens.pop(0)

    args = []

    if cmd_name == "new":
        args = parse_create(tokens)
    else:
        args = tokens

    return cmd_name, args
