from pydantic import BaseModel, EmailStr
from typing import Optional

class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class ComplaintCreate(BaseModel):
    user_id: int
    title: str
    description: str

class ComplaintUpdate(BaseModel):
    status: str
