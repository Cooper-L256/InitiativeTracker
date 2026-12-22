class Creature:
    def __init__(self, name=None, ac=None, hp=None, cons=[], init=None, src_dict=None):
        self.name, self.ac, self.hp, self.cons, self.init = name, ac, hp, cons, init
        if src_dict != None:
            self.name, self.ac, self.hp, self.cons, self.init = src_dict["name"], src_dict[:ac], src_dict["hp"], src_dict["cons"], src_dict["init"]

    def print_brief_summary(self):
        if len(self.cons) > 0:
            for condition in self.cons:
                print(condition + " ", end="")
        
        print(self.name + " AC" + str(self.ac) + " HP" + str(self.hp))    

    def print_full_summary(self):
        print(f"--- {self.name} ---")
        print(f"Armor Class: {self.ac}")
        print(f"Hit Points: {self.hp}")
        print(f"Conditions: {self.cons}")
        print(f"Initiative Roll: {self.init}")

    def to_dict(self):
        return {"name": self.name, "ac": self.ac, "hp": self.hp, "conditions": self.cons, "initiative": self.init}
