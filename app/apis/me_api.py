from fastapi import APIRouter
from app.dependencies import Current_user_dep

router=APIRouter()

@router.get("/me")
def handle_me(current_user:Current_user_dep):
    return {
        "text":f"User id: {current_user.user_id}"
    }