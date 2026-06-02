from sqlalchemy import schema, Column , Integer , String , Boolean, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship 
from .database import Base

class Blog(Base):
    __tablename__ = "blogs"
    id = Column(Integer , primary_key=True , index= True)
    title = Column(String)
    body = Column(String)
    is_published = Column(Boolean)
    user_id = Column(Integer , ForeignKey("users.id"))
    creator = relationship("User" , back_populates="blogs")



class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True , index=True)
    username = Column(String) 
    email = Column(String)
    password = Column(String)
    DateCreate = Column(TIMESTAMP)
    blogs = relationship("Blog" , back_populates="creator")