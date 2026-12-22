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


def parse_creature_operations(tokens):
    queryable_flags = {"-ac", "-hp", "-c", "-i"}
    modifiable_flags = {"-ac", "-hp", "-i"}
    seen_flags = []
    operations = []
    values = []

    i = 0
    while i < len(tokens):
        flag = tokens[i]
        if flag not in queryable_flags:
            raise InvalidInputError(f"unexpected token '{flag}'")
        if flag in seen_flags:
            raise InvalidInputError(f"flag '{flag}' may only be used once")

        seen_flags.append(flag)
        if i + 1 < len(tokens) and tokens[i + 1] not in queryable_flags:
            if flag not in modifiable_flags:
                raise InvalidInputError(f"flag '{flag}' cannot be modified")
            value = tokens[i + 1]
            if value.isdecimal():
                operation = "set"
                number = int(value)
            elif value.startswith("+") and value[1:].isdecimal():
                operation = "add"
                number = int(value[1:])
            elif value.startswith("-") and value[1:].isdecimal():
                operation = "sub"
                number = int(value[1:])
            else:
                raise InvalidInputError(
                    f"flag '{flag}' must be followed by an integer, optionally prefixed with '+' or '-'"
                )

            operations.append(operation)
            values.append(number)
            i += 2
        else:
            i += 1

    if values and len(seen_flags) != len(values):
        raise InvalidInputError("Cannot query and alter a statistic in the same command")

    return [seen_flags, operations, values]


def parse(cmd):
    try:
        tokens = shlex.split(parse_rolls(cmd))
    except ValueError:
        raise InvalidInputError("Unmatched quotes")
    if not tokens:
        raise InvalidInputError("command cannot be empty")
    cmd_name = tokens.pop(0)

    args = []

    if cmd_name == "new":
        args = parse_create(tokens)
    elif cmd_name in initiative.get_names():
        args = parse_creature_operations(tokens) if tokens else []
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
