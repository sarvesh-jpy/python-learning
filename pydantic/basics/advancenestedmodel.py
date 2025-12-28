from pydantic import BaseModel
from typing import Optional,List,Union


class simpleAddress(BaseModel):
    street:str
    city:str
    postal_code :str


class Company(BaseModel):
    name :str
    address : Optional[simpleAddress] = None

class employee(BaseModel):
    name:str
    company:Optional[Company] = None


class Textcontent(BaseModel):
    type : str="text"
    content:str

class Imagecontent(BaseModel):
    type:str ="image"
    url:str
    alt_text:str

class Article(BaseModel):
    title :str
    sections : List[Union[Textcontent,Imagecontent]]


class Country(BaseModel):
    name:str
    code:str

class state(BaseModel):
    name:str
    country :Country

class city(BaseModel):
    name:str
    city :state

class Address(BaseModel):
    street:str
    city:city
    postal_code:str

class Organization(BaseModel):
    name:str
    head_quarter:Address
    branches : List[Address]=[]
