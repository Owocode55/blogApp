from fastapi import APIRouter , Depends , status, HTTPException
from typing import List
from sqlalchemy.orm import Session

from .. import schema, model, database, oaut2
from ..repository import blog
get_db = database.get_db
router = APIRouter(
    tags= ["blogs"],
    prefix= '/blog'
)

@router.get('/', response_model= List[schema.ShowBlog] , tags= ['blogs'])
def get_blogs(db :Session = Depends(get_db) , get_current_user: schema.TokenData =Depends(oaut2.get_current_user)):
    return blog.get_all(db)

@router.post("/",status_code= status.HTTP_201_CREATED , tags= ['blogs'])
def create(request : schema.Blog , db : Session = Depends(get_db), get_current_user: schema.TokenData =Depends(oaut2.get_current_user)):
    return blog.create(request , db , get_current_user)
    

@router.get('/{id}', response_model= schema.ShowBlog , tags= ['blogs'])
def get_blogs(id : int,db :Session = Depends(get_db)):
    return blog.get_by_id(id , db)

@router.delete("/{id}", status_code= status.HTTP_204_NO_CONTENT , tags= ['blogs'])
def delete(id : int , db : Session = Depends(get_db)):
   return blog.destroy(id , db)


@router.put("/{id}" , status_code= status.HTTP_202_ACCEPTED , tags= ['blogs'])
def update(id : int, request : schema.Blog , db : Session = Depends(get_db)):
    return blog.update(id , request , db)
