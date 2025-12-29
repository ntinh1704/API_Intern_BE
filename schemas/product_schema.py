from typing import Optional
from uuid import UUID
from pydantic import BaseModel


class CategoryBase(BaseModel):
    id: Optional[UUID] = None
    name: Optional[str] = None


class ProductCreate(BaseModel):
    id: Optional[UUID] = None
    name: str
    description: Optional[str] = None
    price: float
    category: Optional[CategoryBase]


class ProductUpdate(BaseModel):
    id: UUID
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    category: Optional[CategoryBase] = None
