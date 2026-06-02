from fastapi import APIRouter, Depends , HTTPException, status
from datetime import timedelta
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated

from .. import database, schema, model, hashing,  token
router = APIRouter(
    tags=['Authenticate'],
    prefix='/auth'
)


@router.post("/login")
def authentication(form_data: Annotated[OAuth2PasswordRequestForm, Depends()] , db : Session= Depends(database.get_db)):
    user = db.query(model.User).filter(model.User.email == form_data.username).first()

    if not user :
        raise HTTPException(status.HTTP_404_NOT_FOUND , "Invalid credentials")
    

    if not hashing.hashing.bcrypt_verify(form_data.password , user.password):
        raise HTTPException(status.HTTP_404_NOT_FOUND , "Invalid credentials")

    access_token = token.create_access_token(data = {"sub": user.email , "user_id" : user.id} , expires_delta= timedelta(token.ACCESS_TOKEN_EXPIRE_MINUTES))
    return schema.Token(access_token= access_token , token_type= "Bearer")