# Cooper's InitiativeTracker2
## Progress
- [ ] command_handler.py
- [x] creature.py
- [x] dice_roller.py
- [x] main.py
- [ ] parser.py
- [x] registry.py

## Commands

Any integer value can be exchanged for a dice code in the format ([int: qty])d[int: sides](+/-[int: mod])

quit
    
## Management Commands
new [str: name]
-i [int: initiative value]
-m [int: initiative modifier]
-hp [int: hit points]
-ac [int: armor class]
-c [str: condition]

del [str: name]

save [str: file name]

load [str: file name]

## Attribute Commands
[str: name] | Prints full creature summary
[str: name] {ac/con/hp/init} | Prints the corresponding value of each creature attribute
[str: name] {ac/con/hp} {add/rem/set} [int/str: value/condition] | Adds, removes, or sets a value from a creature attribute.
