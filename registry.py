import json
from creature import Creature


class Registry:
    def __init__(self):
        self.init_list = []

    def add(self, c: Creature):
        for i in range(len(self.init_list)):
            if c.init > self.init_list[i].init:
                self.init_list.insert(i, c)
                return

        self.init_list.append(c)

    def get_names(self):
        names = []

        for creature in self.init_list:
                names.append(creature.name)

        return names

    def get_from_name(self, name):
         return self.init_list[self.get_names().index(name)]

    def save_initiative(self, file_name):
        output_list = []
        with open(f"save_files/{file_name}.json", "w") as f:
            for i in self.init_list:
                output_list.append(i.to_dict())
            json.dump(output_list, f, indent=2)

    def load_initiative(self, file_name):
        try:
            with open(f"save_files/{file_name}.json", "r") as f:
                dict_list = json.load(f)
        except FileNotFoundError:
             print("File not found")
             return
        self.init_list.clear()
        for d in dict_list:     
                self.init_list.append(Creature(d["name"], d["ac"], d["hp"], d["conditions"], d["initiative"]))

    def display_registry(self):
        for creature in self.init_list:
             creature.print_brief_summary()

initiative = Registry()
