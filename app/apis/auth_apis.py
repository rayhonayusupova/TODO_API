from fastapi import APIRouter,Depends
from app.schemes.auth_schemes import SignupDto,SignupResponse,LoggedinResponse,LoggedinUser,LoginDto
from app.services import auth_services
from app.dependencies import DbDep,Current_user_dep


router=APIRouter()

@router.post("/singup",response_model=SignupResponse)
def sign_up(data:SignupDto, db=DbDep):
    return auth_services.handle_signup(data,db)

@router.post("/login",response_model=LoggedinResponse)
def log_in(data:LoginDto, db=DbDep):
    return auth_services.handle_login(data,db)