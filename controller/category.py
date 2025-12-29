import uuid
from fastapi import Depends, HTTPException
from crud.category import DatabaseApi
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

def get_category_id(
    category_id: uuid.UUID,
    current_user=Depends(get_current_user)
):
    db_api = DatabaseApi(current_user)
    category_found_id = db_api.get_category_id(category_id)
    if category_found_id is None:
        return HTTPException(status_code=404, detail="Category not found")
    return category_found_id

def create_category(
    data: CategoryResponse,
    current_user=Depends(get_current_user),
):
    db_api = DatabaseApi(current_user)

    return db_api.create_category(
        name=data.name,
    )


def update_category(data: CategoryResponse, current_user=Depends(get_current_user)):
    db_api = DatabaseApi(current_user)

    return db_api.update_category(category_id=data.category_id, name=data.name)


def delete_category(category_id: str, current_user=Depends(get_current_user)):
    db_api = DatabaseApi(current_user)

    return db_api.delete_category(category_id=category_id)
