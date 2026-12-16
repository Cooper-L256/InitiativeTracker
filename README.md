# TTRPG Initiative Tracker v0.3.2

## About

A command-line combat tracker for TTRPGs such as Dungeons and Dragons.

## Changelog v0.3.2
- Fixed an issue where loading a file would clear the initiative even when an invalid file name is entered
- Tested an issue where the initiative list would not buffer after dice rolls, but concluded it was just an issue with the VSCode terminal
- Updated documentation

## Known issues
- Dice codes parse within quotation marks

## Commands

| Command | Arguments | Function |
|---------|-----------|----------|
| `new` | `name` (required): creature name.<br>`-ac <integer>` (optional): armor class; defaults to `0`.<br>`-hp <integer>` (optional): hit points; defaults to `0`.<br>`-c <condition>` (optional, repeatable): condition to apply to the creature.<br>`-i <integer>` (optional): fixed initiative value; cannot be used with `-m`.<br>`-m <integer>` (optional): initiative modifier for a `1d20` roll; cannot be used with `-i`. If neither is supplied, initiative is rolled with no modifier. | Creates a creature and adds it to the initiative registry. The parser also accepts dice expressions such as `1d20+5` in place of integer values and strings within quotes ("") are parsed as one token. |
| `del` | `name` (required): name of an existing creature. | Removes the named creature from the initiative registry. |
| `save` | `file name` (required): name of the save file, without the `.json` extension. | Saves the current initiative registry to `save_files/<file name>.json`. |
| `load` | `file name` (required): name of the save file, without the `.json` extension. | Replaces the current initiative registry with creatures loaded from `save_files/<file name>.json`. |
| `quit` | None. | Exits the tracker without requiring or accepting arguments. |
| Dice code | `[X]dY[+Z/-Z]` (required): `X` is an optional quantity, `Y` is the number of sides, and `Z` is an optional modifier. | Rolls the dice expression and prints the result. Dice codes can be used anywhere an integer value is accepted. |

## Future Features
- Command to query and alter existing creature attributes
