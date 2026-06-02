from fastapi import FastAPI,Depends , status , HTTPException, Request
from typing import List
from starlette.middleware.base import BaseHTTPMiddleware
from sqlalchemy.orm import Session

from .blog import schema, model
from .blog.database import engine, sessionLocal, get_db
from .blog.hashing import hashing

from .blog.routers import blog , user , authentication
from .blog.logger import logger
from .blog.middleware import loggermiddleware
app = FastAPI()

extra = {
    'user' : "",
    'traceid' : '23424523535',
    'clientip' : '230974927309'
}

logger.info("API started" , extra=extra)

model.Base.metadata.create_all(engine)



app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)

app.add_middleware(BaseHTTPMiddleware , dispatch = loggermiddleware.logger_middleware)
    




