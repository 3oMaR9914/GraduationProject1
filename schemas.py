from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime, date


class UserCreate(BaseModel):
    first_name: str
    last_name: str 
    birthday:  date
    email: EmailStr
    password: str 


class UserRead(BaseModel):
    id: int 
    first_name: str 
    last_name: str  
    birthday: date 
    
    class Config:
        orm_mode = True


class TaskCreate(BaseModel):
    title: str 
    type: str           # [Development - Study - Meeting - Assignment - Work - Research - Personal]
    description: Optional[str] = ""
    
    status: str         # [In progress (pending) - Completed - failed]
    importance: str     # [Low - Medium - High]
    deadline: datetime 


class TaskRead(BaseModel):
    id: int 
    user_id: int
    
    title: str 
    type: str 
    description: str 
    
    status: str     
    importance: str
    deadline: datetime
    
    class Config:
        orm_mode = True 


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    id: Optional[str] = None
    