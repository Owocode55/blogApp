from pydantic import BaseModel
from typing import Optional

class Blog(BaseModel):
    title : str
    body : str
    is_published : Optional[bool]




class User(BaseModel):
    username : str
    email : str
    password : str

class ShowUser(BaseModel):
    username :str
    email : str
    blogs : list[Blog]
    class Config():
        orm_mode : True
    
class ShowBlog(BaseModel):
    title : str
    id : int
    body : str
    creator : ShowUser
    class Config():
        orm_mode : True

class Authenticate(BaseModel):
    username : str
    password : str

class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None
    user_id : int 