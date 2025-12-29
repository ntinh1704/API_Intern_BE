from os import name
import uuid
from fastapi import Depends, HTTPException
from crud.category import DatabaseApi
from db import models
from schemas.category_schema import CategoryResponse
from setting.utils import get_current_user, get_offset_limit, get_pages_records


def get_list_category(
    text_search: str = None,
    current_user=Depends(get_current_user),
    offset_limit=Depends(get_offset_limit),
):
    db = DatabaseApi(current_user)
    offset, limit = offset_limit
    data, total = db.get_list_category(offset, limit, text_search)
    if not data:
        raise HTTPException(status_code=404, detail="No products found")
    data = data, total
    return get_pages_records(data, offset_limit)


def get_category_id(category_id: uuid.UUID, current_user=Depends(get_current_user)):
    db_api = DatabaseApi(current_user)
    result = db_api.get_category_id(category_id)
    if result is None:
        return HTTPException(status_code=404, detail="Category not found")
    return result


def create_category(
    data: CategoryResponse,
    current_user=Depends(get_current_user),
):
    db_api = DatabaseApi(current_user)
    result = (
        db_api.db.query(models.Category)
        .filter(models.Category.name == data.name)
        .first()
    )
    if result:
        raise HTTPException(status_code=400, detail="Category already exists")
    category_name = data.name

    return db_api.create_category(category_name)


def update_category(data: CategoryResponse, current_user=Depends(get_current_user)):
    db_api = DatabaseApi(current_user)
    result = db_api.update_category(category_id=data.id, name=data.name)
    if result is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return result


def delete_category(category_id: str, current_user=Depends(get_current_user)):
    db_api = DatabaseApi(current_user)
    result = db_api.delete_category(category_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Category not found")
    if result == "CATEGORY_HAS_PRODUCTS":
        raise HTTPException(
            status_code=400,
            detail="Cannot delete category because it has product",
        )

    return result
