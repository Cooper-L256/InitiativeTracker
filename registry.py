"""
Contains the creature registry and methods to manipulate it.
"""

from creature import Creature
import json

class Registry:
    def __init__(self):
        self.init_list = []

    def get_init_list(self):
        return self.init_list

    def get_names(self):
        names = []

        for creature in self.init_list:
            names.append(creature.get_name())

        return names

    def add_item(self, creature):
        self.init_list.append(creature)

    def remove_item(self, creature):
        self.init_list.remove(creature)

    def reorder_list(self):
        self.init_list.sort()

    def save_initiative(self, file_name):
        with open (f"save_files/{file_name}.json","w") as f:
            for i in self.init_list:
                json.dump(i.to_dict(),f, indent = 2)

    def load_initiative(self, file_name):
        self.init_list.clear()
        with open (f"save_files/{file_name}.json", "r") as f:
            dict_list = json.load(f)
        for d in dict_list:     
                self.init_list.append(Creature(d["name"], d["ac"], d["hp"], d["conditions"], d["initiative"]))