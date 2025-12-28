class chai:
    def __init__(self,type_,strength):
        self.type = type_
        self.strength = strength


class gingerchai(chai):
    def __init__(self, type_, strength,spice_level):
        super().__init__(type_, strength)
        self.spice_level = spice_level
        
