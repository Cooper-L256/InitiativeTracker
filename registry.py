"""
Contains the creature registry and methods to manipulate it.
"""

import creature
import json

class Registry:
    init_list = []

    @classmethod
    def get_init_list(cls):
        return cls.init_list

    @classmethod
    def add_item(cls, creature):
        cls.init_list.append(creature)

    @classmethod
    def remove_item(cls, creature):
        cls.init_list.remove(creature)

    @classmethod
    def reorder_list(cls):
        cls.init_list.sort()

    @classmethod
    def save_initiative(cls, file_name):
        with open (f"save_files/{file_name}.json","w") as f:
            for i in cls.init_list:
                json.dump(i.to_dict(),f, indent = 2)

    @classmethod
    def load_initiative(cls, file_name):
        cls.init_list.clear()
        with open (f"save_files/{file_name}.json", "r") as f:
            dict_list = json.load(f)
        for d in dict_list:     
                cls.init_list.append(creature(d))