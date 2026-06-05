# backend/app/schemas.py
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    class Config:
        orm_mode = True

class SessionCreate(BaseModel):
    title: str
    duration_min: int

class SessionOut(BaseModel):
    id: int
    title: str
    duration_min: int
    status: str
    class Config:
        orm_mode = True
