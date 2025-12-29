# crud/user_crud.py
from sqlalchemy.orm import Session
from db import models
from router import user
from schemas import user_schema
from fastapi import UploadFile
import shutil
import os
from fastapi import HTTPException, Depends
from datetime import datetime, timedelta
from schemas.user_schema import UserCreate


class DatabaseApi:
    def __init__(self, current_user):
        db, token_data, _ = current_user
        self.db: Session = db
        self.user = token_data

    def get_list_user(
        self,
        offset: int = None,
        limit: int = None,
        text_search: str = None,
    ):
        data = self.db.query(models.User)
        if text_search is not None:
            data = data.filter(models.User.username.ilike(f"%{text_search.lower()}%"))
        total = data.count()
        if offset != None and limit != None:
            data = data.offset(offset).limit(limit)
        data = data.all()
        rc = [
            {
                # "uuid": str(record.uuid),
                "id": str(record.id),
                "username": record.username,
                "password": record.password,
            }
            for record in data
        ]
        return rc, total

    def create_user(self, user_name: str, pass_word: str):
        new_user = models.User(
            username=user_name,
            password=pass_word,
        )
        new_user.set_password(pass_word)
        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)
        return new_user

    def get_info_user(self, user_id: int):
        user = self.db.query(models.User).filter(models.User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    def update_user(self, user_id: int, user_name: str = None, pass_word: str = None):
        user = self.db.query(models.User).filter(models.User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        if user_name is not None:
            user.username = user_name
        if pass_word is not None:
            user.set_password(pass_word)

        self.db.commit()
        self.db.refresh(user)
        return user

    def delete_user(self, user_id: int):
        user = self.db.query(models.User).filter(models.User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        self.db.delete(user)
        self.db.commit()
        return {"detail": "User deleted successfully"}
