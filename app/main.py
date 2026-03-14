from fastapi import FastAPI
from pydantic import BaseModel
from .db.database import SQLModel, engine
SQLModel.metadata.create_all(engine)
api = FastAPI()

class LoginRequest(BaseModel):
    username: str
    password: str

@api.post("/login")
async def login(request: LoginRequest):
    # Here you would normally check the username and password against a database
    if request.username == "admin" and request.password == "password":
        return {"message": "Login successful"}
    else:
        return {"message": "Invalid username or password"}
