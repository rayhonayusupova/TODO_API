from pydantic import BaseModel

class SignupDto(BaseModel):
    username: str
    password:str

class SignupResponse(BaseModel):
    id: int
    username:str

class LoginDto(BaseModel):
    username: str
    password:str

class LoggedinUser(BaseModel):
    user_id:int

class LoggedinResponse(BaseModel):
    access_token:str    