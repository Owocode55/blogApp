from fastapi.testclient import TestClient
from fastapi import status
from typing import List
from pydantic import parse_obj_as
from pydantic import TypeAdapter
from .blog.logger import logger
from .main import app
from .blog import schema , model
import pytest

client  = TestClient(app)

@pytest.fixture(scope="session")
def auth_token():

    response = client.post("/auth/login", data={"username": "owocode55@gmail.com", "password": "password", "grant_type": "password"},
                            headers={"content-type": "application/x-www-form-urlencoded"})
    print(response.json())
    assert response.status_code == 200
    response_data = response.json()
    assert "access_token" in response_data
    assert response_data.get("token_type") == "Bearer"
    return response_data["access_token"]


def test_login_ok(auth_token):
    assert auth_token is not None
    assert isinstance(auth_token, str)

        
def test_login_notfound():
    response = client.post("/auth/login", data={"username": "", "password": "", "grant_type": "password"},
                            headers={"content-type": "application/x-www-form-urlencoded"})
    assert response.status_code == status.HTTP_404_NOT_FOUND

def test_get_all_blogs_NotAuthorished():
    response = client.get("/blog")
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_get_all_blogs_Ok(auth_token):
    #global auth_token
    assert auth_token is not None, "Auth token is missing. Ensure test_login_ok runs successfully first."

    response = client.get("/blog" , headers={"Authorization": f"Bearer {auth_token}"},)
    response_body = response.json()
    assert response.status_code == status.HTTP_200_OK
    parsed_blogs = parse_obj_as(List[schema.ShowBlog], response_body)
    blog_adater = TypeAdapter(List[schema.ShowBlog])
    parse_blogs_new = blog_adater.validate_python(response_body)    
    # Ensure the response matches the schema
    assert parsed_blogs is not None, "Response does not match the expected schema."
    assert parse_blogs_new is not None , "Response doesn't match the expected scema"

@pytest.fixture 
def creat_blog_request():
    return {"title" : "new blog" , "body" : "this is a very interestin blog" , "is_published" : False}

def test_creat_blog_OK(auth_token , creat_blog_request):
    response = client.post("/blog" , json = creat_blog_request ,headers={"Authorization": f"Bearer {auth_token}"},)
    assert response.status_code == 201
    response_body = response.json()
    assert response_body["title"] == creat_blog_request["title"]
    assert response_body["body"] == creat_blog_request["body"]
    assert "id" in response_body

def test_creat_blog_Duplicate(auth_token , creat_blog_request):
    response = client.post("/blog" , json = creat_blog_request ,headers={"Authorization": f"Bearer {auth_token}"},)
    assert response.status_code == 201
    response_body = response.json()
    assert response_body["title"] == creat_blog_request["title"]
    assert response_body["body"] == creat_blog_request["body"]
    assert "id" in response_body