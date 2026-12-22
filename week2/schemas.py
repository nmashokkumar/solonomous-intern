from pydantic import BaseModel, EmailStr

class InternCreate(BaseModel):
    name : str
    email : EmailStr
    department : str