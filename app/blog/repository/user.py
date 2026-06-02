from fastapi import status , HTTPException
from sqlalchemy.orm import Session

from .. import schema, model, hashing


def create(request: schema.User , db : Session):
    user_new = model.User(username = request.username , email = request.email, password = hashing.hashing.bcrypt_hash(request.password))
    db.add(user_new)
    db.commit()
    db.refresh(user_new)
    return user_new


def get_by_id(id : int , db:Session):
   user = db.query(model.User).filter(model.User.id == id).first()
   if not user:
        raise HTTPException(status.HTTP_404_NOT_FOUND , "User with id not found")
    
   return user
