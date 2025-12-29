from fastapi import HTTPException, Depends
from sqlalchemy.orm import Session
from crud import crud
import db
from router import user
from schemas.user_schema import LoginRequest, LoginResponse, UserCreate, UserBase
from setting.utils import get_offset_limit, get_pages_records, get_current_user
from db.database import get_db
from crud.crud import DatabaseApi
from db.models import User
from setting.utils import create_access_token, create_refresh_token
from passlib.hash import bcrypt


def login_user(data: LoginRequest, db: Session = Depends(get_db)) -> LoginResponse:
    user = db.query(User).filter(User.username == data.username).first()
    if not user or not user.verify_password(data.password):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token_data = {"user_id": str(user.id), "username": user.username}
    access_token = create_access_token(token_data)
    refresh_token = create_refresh_token(token_data)

    return LoginResponse(access_token=access_token, refresh_token=refresh_token)


def create_user(user_data: UserCreate, current_user=Depends(get_current_user)):
    db_api = DatabaseApi(current_user)

    existing = db_api.db.query(User).filter(User.username == user_data.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username already exists")

    user_name = user_data.username
    pass_word = user_data.password

    return db_api.create_user(user_name, pass_word)


def get_list_user(
    text_search: str = None,
    current_user=Depends(get_current_user),
    offset_limit=Depends(get_offset_limit),
):
    db = DatabaseApi(current_user)
    offset, limit = offset_limit
    data, total = db.get_list_user(offset, limit, text_search)
    if not data:
        raise HTTPException(status_code=404, detail="No users found")
    data = data, total
    return get_pages_records(data, offset_limit)


def get_info_user(
    user_id: int,
    current_user=Depends(get_current_user),
):
    db_api = DatabaseApi(current_user)
    user_found_id = db_api.get_info_user(user_id)
    if user_found_id is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user_found_id


def update_user(
    data: UserBase,
    current_user=Depends(get_current_user),
):
    db_api = DatabaseApi(current_user)
    user_update = db_api.update_user(
        user_id=data.id, user_name=data.username, pass_word=data.password
    )
    if user_update is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user_update


def delete_user(
    user_id: int,
    current_user=Depends(get_current_user),
):
    db_api = DatabaseApi(current_user)
    result = db_api.delete_user(user_id)

    if result is None:
        raise HTTPException(status_code=404, detail="User not found")

    return result
