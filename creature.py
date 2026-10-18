"""
Represents a creature with a name, ac, hp, conditions, and an initiative value.
"""

class Creature:
    def __init__(self, name=None, ac=None, hp=None, cons=[], init=None, src_dict=None):
        self.name, self.ac, self.hp, self.cons, self.init = name, ac, hp, cons, init
        if src_dict != None:
            self.name, self.ac, self.hp, self.cons, self.init = src_dict["name"], src_dict[:ac], src_dict["hp"], src_dict["cons"], src_dict["init"]
        def get_name(self):
            return self.name
        def set_name(self, name):
            self.name = name
            def get_AC(self):
                return self.ac
            def set_AC(self, ac):
                self.ac = ac
            def get_HP(self):
                return self.hp
            def set_HP(self, hp):
                self.hp = hp
                def get_init(self):
                    return self.__init__
        def get_conditions(self):
            return cons
        def set_conditions(self, cons):
            self.cons = cons
        def add_condition (self, con):
            self.cons.append(con)
        def remove_condition (self, con):
            self.cons.remove(con)
        def to_dict(self):
            return {"name": self.name, "ac": self.name, "hp": self.hp, "conditions": self.cons, "initiative": self.init}