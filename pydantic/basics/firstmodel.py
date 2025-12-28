from pydantic import BaseModel

class user(BaseModel):
    id:int
    name : str
    is_active : bool

import_data = {'id': 21, 'name': "554", 'is_active':True}


user = user(**import_data)
print(user)