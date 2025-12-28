class basechai:
    def __init__(self,type_):
        self.type = type_

    def prepare(self):
        print(f"prepring {self.type} chai..")

class masalchai(basechai):
    def add_spics(self):
        print("adding cardamon, ginger")


class chaishop:
    chai_cls  = basechai

    def __init__(self):
        self.chai = self.chai_cls("regular")

    def serv(self):
        print(f"serving {self.chai.type} chai in the shop")
        self.chai.prepare()

class fancychaishop(chaishop):
    chai_cls = masalchai


shop = chaishop()
fancy = fancychaishop()
shop.serv()
fancy.serv()
fancy.chai.add_spics()