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

    initiative.init_list.append(Creature(name, ac, hp, cons, init))

def execute(cmd_name, args):
    if cmd_name == "new":
        create_creature(args)
    elif cmd_name == "del":
        initiative.init_list.pop(initiative.get_names().index(args[0]))
    elif cmd_name == "save":
        initiative.save_initiative(args[0])
    elif cmd_name == "load":
        initiative.load_initiative(args[0])
    elif cmd_name in initiative.get_names():
        pass
    elif cmd_name.lstrip("-").isdigit():
        print(int(cmd_name))
