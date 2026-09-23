"""
Contains the game loop and user input processing logic.
"""

from command_handler import CommandHandler

def main():
    consoleActive = True

    print("Enter Commands: \n")
    while consoleActive:
        cmd = input()

        if cmd == "stop": # Move this to parser later as it causes Invalid Entry message.
            consoleActive = False

        CommandHandler.execute(cmd)
        
if __name__ == "__main__":
    main()