from command_handler import CommandHandler
from parser import parse


def main():
    handler = CommandHandler()
    print("Enter Commands: \n")
    cmd = input()
    parsed_cmd_name, parsed_args = parse(cmd)

    while parsed_cmd_name != "quit":
        handler.execute(parsed_cmd_name, parsed_args)

        cmd = input()
        parsed_cmd_name, parsed_args = parse(cmd)


if __name__ == "__main__":
    main()
