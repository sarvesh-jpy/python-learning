class chaiorder:
    def __init__(self,tea_type,size):
       self.tea_type = tea_type
       self.size = size

    @classmethod
    def from_dict(cls , order_data):
        return cls(
            order_data["tea_type"],
            order_data["size"]        ) 
    
    @classmethod
    def from_string(cls,order_string):
        tea_type,size = order_string.split("-")
        return cls(tea_type,size) 
    
order1 = chaiorder.from_dict({"tea_type" : "masal", "size" : 20 })
order2 = chaiorder.from_string("ginger-small")

print(order1.__dict__)
        
        