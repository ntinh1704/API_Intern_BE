import uuid
from fastapi import Depends, HTTPException
from crud.product import DatabaseApi
from db import models
from schemas.product_schema import ProductCreate, ProductUpdate
from setting.utils import get_current_user, get_offset_limit, get_pages_records


def get_list_product(
    text_search: str = None,
    current_user=Depends(get_current_user),
    offset_limit=Depends(get_offset_limit),
):
    db = DatabaseApi(current_user)
    offset, limit = offset_limit
    data, total = db.get_list_product(offset, limit, text_search)
    if not data:
        raise HTTPException(status_code=404, detail="No products found")
    data = data, total
    return get_pages_records(data, offset_limit)


def get_product_id(product_id: uuid.UUID, current_user=Depends(get_current_user)):
    db_api = DatabaseApi(current_user)

    result = db_api.get_product_id(product_id)

    if result is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return result


def create_product(
    data: ProductCreate,
    current_user=Depends(get_current_user),
):
    db_api = DatabaseApi(current_user)

    if data.category is not None:
        category_id = data.category.id
    else:
        category_id = None

    result = db_api.create_product(
        name=data.name,
        description=data.description,
        price=data.price,
        category_id=category_id,
    )

    if result is None:
        raise HTTPException(status_code=404, detail="Category not found")

    return result


def update_product(
    data: ProductUpdate,
    current_user=Depends(get_current_user),
):
    db_api = DatabaseApi(current_user)

    if data.category is not None:
        category_id = data.category.id
    else:
        category_id = None

    result = db_api.update_product(
        product_id=data.id,
        name=data.name,
        description=data.description,
        price=data.price,
        category_id=category_id,
    )

    if result is None:
        raise HTTPException(status_code=404, detail="Product not found")

    if result == "CATEGORY_NOT_FOUND":
        raise HTTPException(status_code=404, detail="Category not found")

    return result


def delete_product(
    product_id: str,
    current_user=Depends(get_current_user),
):
    db_api = DatabaseApi(current_user)
    result = db_api.delete_product(product_id)

    if result is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return result
