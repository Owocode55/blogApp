from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from .. import model,schema


def get_all(db : Session):
    blogs = db.query(model.Blog).all()
    return blogs

def create(request : schema.Blog , db : Session , user_data : schema.TokenData):
    blog_exist = db.query(model.Blog).filter(model.Blog.title == request.title and model.blog.user_data == user_data.user_id).first()
    if blog_exist:
        raise HTTPException("Duplicate blog. Blog with title already exist" , status_code= status.HTTP_409_CONFLICT)
    blog = model.Blog(title = request.title , body = request.body , is_published = request.is_published , user_id = user_data.user_id)
    
    db.add(blog)
    db.commit()
    db.refresh(blog)
    return blog

def get_by_id(id : int , db:Session):
    blog = db.query(model.Blog).filter(model.Blog.id == id).first()

    if not blog:
        raise HTTPException(status.HTTP_404_NOT_FOUND , f"blog with ID {id} not found")
    return blog

def destroy(id : int , db : Session):
    blog = db.query(model.Blog).filter(model.Blog.id == id)
    
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail="Blog with id not found")

    blog.delete(synchronize_session=False)
    db.commit()
    raise HTTPException(status.HTTP_200_OK , "Deleted")

def update(id : int , request : schema.Blog , db:Session):
    blog = db.query(model.Blog).filter(model.Blog.id == id)

    if not blog:
        raise HTTPException(status.HTTP_404_NOT_FOUND , "blog with id not found")
    
    blog.update({request} , synchronize_session= False)
    db.commit()
    return "updated"