from fastapi import APIRouter, Depends
from controller import product
from schemas.product_schema import ProductCreate, ProductUpdate

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("")
def get_list_product(data=Depends(product.get_list_product)):
    return data

@router.get("/product_id", response_model=ProductCreate)
def get_product_id(data=Depends(product.get_product_id)):
    return data

@router.post("/", response_model=ProductCreate)
def create_product(data=Depends(product.create_product)):
    return data


@router.put("/", response_model=ProductUpdate)
def update_product(data=Depends(product.update_product)):
    return data


@router.delete("/")
def delete_product(product_id: str, data=Depends(product.delete_product)):
    return data
