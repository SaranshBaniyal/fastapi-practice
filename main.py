from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from functools import wraps

app = FastAPI()

# We use functools.wraps inside decorators to preserve the original function’s metadata
# like its name, docstring, and annotations. Without it, 
# frameworks like FastAPI that rely on function signatures for validation and documentation won’t work correctly
def custom_logger(func):
    @wraps((func))
    def wrapper(*args, **kwargs):
        print(f"Start {func.__name__}")
        result = func(*args, **kwargs)
        print(f"End {func.__name__}")
        return result
    
    return wrapper

class User(BaseModel):
    name: str
    email: str

users: List[User] = []


@app.get("/")
@custom_logger
def root():
    return {"success": True, "message": "Hello World"}

@app.get("/users")
def get_users():
    return users

@app.post("/user")
def add_user(user: User):
    users.append(user)
    return {"message": "User added successfully"}

@app.patch("/user/{user_id}")
def update_user(user_id: int, user: User):
    for index, user_item in enumerate(users):
        if user_id == index:
            users[index] = user
            return {"message": "User updated successfully"}
    return {"message": "User not found"}

@app.delete("/user/{user_id}")
def delete_user(user_id: int):
    for index, user_item in enumerate(users):
        if user_id == index:
            users.pop(1)
            return {"message": "User deleted successfully"}
    return {"message": "User not found"}

