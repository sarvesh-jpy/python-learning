from pydantic import BaseModel, ConfigDict
from typing import List
from datetime import datetime


class SimpleAddress(BaseModel):
    street: str
    city: str
    zip_code: str

class User(BaseModel):
            id:int
            name:str
            emails:str
            is_active:bool = True
            createdAt:datetime
            Address : SimpleAddress
            tags:List[str] = []

            model_config = ConfigDict(
                    json_encoders={datetime: lambda v : v.strftime('%d-%m-%y %H:%M:%S')}

            
            )

user = User(
        id=1,name="sarvesh",emails="s@gmail.com",createdAt=datetime(2023,12,12,20,3,5),
                Address= SimpleAddress(
                street = "something",
                city= "chennai",
                zip_code="34434"
        ),
        is_active=False,
        tags=["primium","sub"]
)

python_dict = user.model_dump()

print(user)
print("="*30)
print(python_dict)

json_str = user.model_dump_json()
print("="*30)
print(json_str)
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
