from pydantic import BaseModel


class product(BaseModel):
    id : int
    name : str
    price : float
    in_stock : bool = True

product_one = product(id = 1,name="laptop",price=2323,in_stock=True)

product_two = product(id=2,name="sadas",price=223)

product_three = product(name = "sarvesh")
#its makes error
