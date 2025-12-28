from typing import List,Optional
from pydantic import BaseModel


class comment(BaseModel):
    id:int
    content : str
    replies: Optional[list['comment']] = None


comment.model_rebuild()


comment = comment(
     id : 1,
     content = "first comment",
     replies=[
         comment(id=2,content='reply1'),
         comment(id=3,content='reply4',replies=[]),
     ])