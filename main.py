from command_handler import execute
from parser import InvalidInputError, parse
from registry import initiative


def main():
    print("Enter Commands: \n")
    while True:
        cmd = input()
        try:
            parsed_cmd_name, parsed_args = parse(cmd)
            if parsed_cmd_name == "quit":
                break
            execute(parsed_cmd_name, parsed_args)
        except InvalidInputError as error:
            print(f"Invalid input: {error}")

        initiative.display_registry()


if __name__ == "__main__":
    main()
