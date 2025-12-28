from typing import List, Optional
from pydantic import BaseModel

class Address(BaseModel):
    street:str
    city:str
    postal_code :str

class User(BaseModel):
    id : int
    name: str
    address : Address

address = Address (
    street= "1231/ef",
    city="chaennaoi",
    postal_code="123333"
)

user = User(
    id= 1,
    name = "sarvesh",
    address=address
)

user_data = {
    "id":1,
    "name" :"saresh",
    "address" : {
        "street":  "23 sometuing",
        "city" : "paris",
        "postal code": "3232"
    }
}

user = User(**user_data)
print(user)