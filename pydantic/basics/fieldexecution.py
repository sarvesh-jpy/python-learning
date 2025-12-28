from pydantic import BaseModel
from typing import List,Dict,Optional

class cart(BaseModel):
    user_id: int
    items:List[str]
    quantity : Dict[str,int]


class blog(BaseModel):
    title : str
    content : str
    image_url : Optional[str] = None


cart_data = {
    "user_id" : 120
 , "items" : ["laptop", "mouse","key"],
   "quantities" : {"laptop":1,"mouse" :8}}

cart = cart(**cart_data)
