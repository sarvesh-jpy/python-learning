class chaiorder:
    def __init__(self,type,size):
        self.type = type
        self.size = size
    def summary(self):
        return f"{self.size}ml of{self.type}"
    
order = chaiorder("masal",200)
print(order.summary())

order_two = chaiorder("ginger",344)
print(order_two.summary())