from fastapi import FastAPI

from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

class User(BaseModel):
    name : str
    age : int = Field(ge=0, le=120)
    email : EmailStr

users = []

@app.post("/users")
def create_user(user : User):
    users.append(user)
    return{
        "message": "User created successfully",
        "data": user
    }


@app.get("/users/{user_id}")
def get_user(user_id: int):
    return users[user_id]