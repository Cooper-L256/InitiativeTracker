import dice_roller
from creature import Creature
from registry import initiative


def create_creature(args):
    name = args[0]
    ac = args[1]
    hp = args[2]
    cons = args[3]

    if args[4] is None:
        init = dice_roller.roll_direct(1, 20, args[5])
    else:
        init = args[4]

    initiative.add(Creature(name, ac, hp, cons, init))


def query_stat(name, stat):
    creature = initiative.get_from_name(name)
    print(getattr(creature, stat))


def modify_stat(name, stat, operation, value):
    creature = initiative.get_from_name(name)

    if operation == "set":
        setattr(creature, stat, value)
    elif operation == "add":
        setattr(creature, stat, getattr(creature, stat) + value)
    elif operation == "sub":
        setattr(creature, stat, getattr(creature, stat) - value)


def handle_operation(name, args):
    attributes = {
            "-ac": "ac",
            "-hp": "hp",
            "-c": "cons",
            "-i": "init",
        }
    flags = args[0]
    operations = args[1]
    values = args[2]

    if not operations:
        for flag in flags:
            query_stat(name, attributes[flag])
        return

    for i, flag in enumerate(flags):
        modify_stat(name, attributes[flag], operations[i], values[i])


def execute(cmd_name, args):
    if cmd_name == "new":
        create_creature(args)
    elif cmd_name == "del":
        initiative.init_list.remove(initiative.get_from_name(args[0]))
    elif cmd_name == "save":
        initiative.save_initiative(args[0])
    elif cmd_name == "load":
        initiative.load_initiative(args[0])
    elif cmd_name in initiative.get_names():
        if not args:
            initiative.init_list[initiative.get_names().index(cmd_name)].print_full_summary()
        else:
            handle_operation(cmd_name, args)
    elif cmd_name.lstrip("-").isdigit():
        print(int(cmd_name))
