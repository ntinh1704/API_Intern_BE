from fastapi import APIRouter, Depends
from controller import category


router = APIRouter(prefix="/categories", tags=["Categories"])


@router.get("")
def get_list_category(data=Depends(category.get_list_category)):
    return data

@router.get("/category_id")
def get_category_id(data=Depends(category.get_category_id)):
    return data

@router.post("/")
def create_category(data=Depends(category.create_category)):
    return data


@router.put("/")
def update_category(data=Depends(category.update_category)):
    return data


@router.delete("/")
def delete_category(data=Depends(category.delete_category)):
    return data
