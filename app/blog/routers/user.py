from fastapi import APIRouter, Depends, HTTPException , status
from sqlalchemy.orm import Session

from .. import schema , model , database, hashing
from ..repository import user

router = APIRouter(
    prefix='/user',
    tags =["users"]
)
get_db = database.get_db

@router.post("/", response_model=schema.ShowUser)
def create_user(request : schema.User , db : Session = Depends(get_db)):
    return user.create(request , db)

# @router.post("/user", response_model=schema.ShowUser , tags= ['users'])
# def create_user(request : schema.User , db : Session = Depends(get_db)):
#     user_new = model.User(username = request.username , email = request.email, password = hashing.bcrypt_hash(request.password))
#     db.add(user_new)
#     db.commit()
#     db.refresh(user_new)
#     return user_new

@router.get("/{id}", response_model=schema.ShowUser)
def get_user(id : int , db : Session = Depends(get_db)):
    return user.get_by_id(id , db)