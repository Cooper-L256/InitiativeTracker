# Cooper's InitiativeTracker2
## Progress
- [ ] command_handler.py
- [x] creature.py
- [x] dice_roller.py
- [ ] main.py
- [x] parser.py
- [x] registry.py

## Commands
stop
    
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
 
 ## Roll Commands
r [int: qty]d[int: sides]
-m [int: modifier]
ra [int: qty]d[int: sides]
-m [int: modifier]
rd [int: qty]d[int: sides]
-m [int: modifier]