from command_handler import CommandHandler
from parser import parse, tokenize

def main():
    cmd_handler = CommandHandler()

    print("Enter Commands: \n")

    cmd = input()

    while cmd != "stop":
        parsed_cmd, parsed_args = parse(tokenize(cmd))
        cmd_handler.execute(parsed_cmd, parsed_args)

        cmd = input()
        parsed_cmd, parsed_args = parse(tokenize(cmd))

if __name__ == "__main__":
    main()
