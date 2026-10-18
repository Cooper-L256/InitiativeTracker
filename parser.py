import re
from dice_roller import roll

def parse_rolls(cmd):
    dice_pattern = re.compile(r'(\d*)d(\d+)([+-]\d+)?')
    new_cmd = dice_pattern.sub(roll, cmd)
    
    return new_cmd

def tokenize(cmd):
    tokens = parse_rolls(cmd).split(" ")

    return tokens

def parse(tokens):
    cmd = tokens[0]

    tokens.pop(0)

    return cmd, tokens