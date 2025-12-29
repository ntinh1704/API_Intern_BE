from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.database import get_db
from controller import user
from schemas.user_schema import LoginResponse, LoginRequest, UserBase

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("")
def get_list_user(data=Depends(user.get_list_user)):
    return data


@router.get("/info_user", response_model=UserBase)
def get_info_user(user_id: int, data=Depends(user.get_info_user)):
    return data


@router.post("/login", response_model=LoginResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    return user.login_user(data, db)


@router.post("/", response_model=UserBase)
def create_user(data=Depends(user.create_user)):
    return data


@router.put("/", response_model=UserBase)
def update_user(data=Depends(user.update_user)):
    return data


@router.delete("/")
def delete_user(data=Depends(user.delete_user)):
    return data
