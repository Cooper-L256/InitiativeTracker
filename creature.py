"""
Represents a creature with a name, ac, hp, conditions, and an initiative value.
"""

class Creature:
    def __init__(self, name=None, ac=None, hp=None, cons=[], init=None, src_dict=None):
        self.name, self.ac, self.hp, self.cons, self.init = name, ac, hp, cons, init
        if src_dict != None:
            self.name, self.ac, self.hp, self.cons, self.init = src_dict["name"], src_dict[:ac], src_dict["hp"], src_dict["cons"], src_dict["init"]
        def getName(self):
            return self.name
        def setName(self, name):
            self.name = name
            def getAC(self):
                return self.ac
            def setAC(self, ac):
                self.ac = ac
            def getHP(self):
                return self.hp
            def setHP(self, hp):
                self.hp = hp
                def getInit(self):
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