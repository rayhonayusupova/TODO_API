from fastapi import Depends
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from app.core.security import verify_token
from app.schemes.auth_schemes import LoggedinUser
from fastapi import Depends
from typing import Annotated

def get_current_user(playload:HTTPAuthorizationCredentials=Depends(HTTPBearer())):
    token=playload.credentials
    playload=verify_token(token)

    return LoggedinUser.model_validate(playload)

Current_user_dep=Annotated[LoggedinUser,Depends(get_current_user)]