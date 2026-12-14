import dice_roller
import re
import shlex
from registry import initiative


class InvalidInputError(Exception):
    pass


def parse_rolls(cmd):
    dice_pattern = re.compile(r'(-?\d*)d(\d+)([+-]\d+)?')
    new_cmd = dice_pattern.sub(dice_roller.roll, cmd)

    return new_cmd


def parse_create(tokens):
    if not tokens:
        raise InvalidInputError("creatures must have names")

    name = tokens[0]

    ac = 0
    hp = 0
    cons = []
    init = None
    mod = 0
    seen_flags = set()
    accepted_flags = {"-ac", "-hp", "-i", "-m", "-c"}

    i = 1
    while i < len(tokens):
        flag = tokens[i]
        if flag not in accepted_flags:
            raise InvalidInputError(f"unexpected token '{flag}'")
        if flag != "-c" and flag in seen_flags:
            raise InvalidInputError(f"flag '{flag}' may only be used once")
        if flag in {"-i", "-m"} and ("-i" in seen_flags or "-m" in seen_flags):
            raise InvalidInputError("use either -i or -m, not both")
        if i + 1 >= len(tokens) or tokens[i + 1] in accepted_flags:
            raise InvalidInputError(f"flag '{flag}' requires a value")

        value = tokens[i + 1]
        if flag == "-c":
            cons.append(value)
        else:
            try:
                number = int(value)
            except ValueError:
                raise InvalidInputError(f"flag '{flag}' requires an integer") from None

            if flag == "-ac":
                ac = number
            elif flag == "-hp":
                hp = number
            elif flag == "-i":
                init = number
            else:
                mod = number

        seen_flags.add(flag)
        i += 2

    return [name, ac, hp, cons, init, mod]


def parse(cmd):
    try:
        tokens = shlex.split(parse_rolls(cmd))
    except ValueError:
        raise InvalidInputError("Unmatched quotes")
    if not tokens:
        raise InvalidInputError("command cannot be empty")
    cmd_name = tokens.pop(0).lower()

    args = []

    if cmd_name == "new":
        args = parse_create(tokens)
    else:
        args = tokens

    if cmd_name == "quit" and args:
        raise InvalidInputError("quit does not accept arguments")
    if cmd_name == "del" and (len(args) != 1 or args[0] not in initiative.get_names()):
        raise InvalidInputError("del requires the name of an existing creature")
    if cmd_name in {"save", "load"} and len(args) != 1:
        raise InvalidInputError(f"{cmd_name} requires one file name")
    valid_commands = {"new", "del", "save", "load", "quit"} | set(initiative.get_names())
    if cmd_name not in valid_commands and not cmd_name.lstrip("-").isdigit():
        raise InvalidInputError(f"unknown command '{cmd_name}'")

    return cmd_name, args
