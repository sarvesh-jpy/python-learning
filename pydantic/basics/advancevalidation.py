from pydantic import BaseModel,field_validator,model_validator
from datetime import datetime
class person(BaseModel):
    first_name: str
    last_name: str

    @field_validator('first_name','last_name')
    def names_must_be_capitalize(cls,v):
        if not v.istitle():
            raise ValueError('name must be capitilize')
        return v
    
class user(BaseModel):
    email :str

    @field_validator('email')
    def normalize_email(cls,v):
        return v.lower() .strip()
    

class product(BaseModel):
    price : str#$4.4

    @field_validator('price', mode = 'before')
    def parse_price(cls,v):
        if isinstance(v , int) or isinstance(v,float):
            return float(v.replace('$',''))
        return v

class daterange(BaseModel):
    start_date : datetime
    end_date : datetime

    @model_validator(mode ='after')
    def validate_ddate_range(self):
        if self.start_date >= self.end_date:
          raise ValueError('end date must be after start date')
        return self
    
print(person(first_name='John', last_name='Doe'))
print(user(email='JOHN@EXAMPLE.COM'))
print(product(price='$45.67'))
print(daterange(start_date=datetime(2023,1,1), end_date=datetime(2023,1,10)).model_dump())



    
     
