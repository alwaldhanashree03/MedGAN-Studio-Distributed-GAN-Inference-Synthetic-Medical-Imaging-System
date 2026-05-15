from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import bcrypt

from db import create_user, find_user

router = APIRouter()

class UserRequest(BaseModel):
    email: str
    password: str

@router.post("/signup")
def signup(user: UserRequest):
    hashed_password = bcrypt.hashpw(
        user.password.encode("utf-8"),
        bcrypt.gensalt()
    )

    created = create_user(
        user.email,
        hashed_password.decode("utf-8")
    )

    if not created:
        raise HTTPException(status_code=400, detail="User already exists")

    return {"message": "Signup successful"}

@router.post("/login")
def login(user: UserRequest):
    existing_user = find_user(user.email)

    if not existing_user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    password_match = bcrypt.checkpw(
        user.password.encode("utf-8"),
        existing_user["password"].encode("utf-8")
    )

    if not password_match:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    return {"message": "Login successful", "email": user.email}