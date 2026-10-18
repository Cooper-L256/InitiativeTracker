from command_handler import CommandHandler
from parser import parse, tokenize

def main():
    consoleActive = True
    cmd_handler = CommandHandler()

    print("Enter Commands: \n")
    while consoleActive:
        cmd = input()

        if cmd == "stop": # Move this to parser later as it causes Invalid Entry message.
            consoleActive = False

        parsed_cmd, parsed_args = parse(tokenize(cmd))
        cmd_handler.execute(parsed_cmd, parsed_args)
        
if __name__ == "__main__":
    main()