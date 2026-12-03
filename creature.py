class Creature:
    def __init__(self, name=None, ac=None, hp=None, cons=[], init=None, src_dict=None):
        self.name, self.ac, self.hp, self.cons, self.init = name, ac, hp, cons, init
        if src_dict != None:
            self.name, self.ac, self.hp, self.cons, self.init = src_dict["name"], src_dict[:ac], src_dict["hp"], src_dict["cons"], src_dict["init"]

    def to_dict(self):
        return {"name": self.name, "ac": self.name, "hp": self.hp, "conditions": self.cons, "initiative": self.init}
