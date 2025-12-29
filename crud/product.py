import uuid
from fastapi import HTTPException
from db import models
from sqlalchemy.orm import Session


class DatabaseApi:
    def __init__(self, current_user):
        db, token_data, _ = current_user
        self.db: Session = db
        self.user = token_data

    def get_list_product(
        self,
        offset: int = None,
        limit: int = None,
        text_search: str = None,
    ):
        data = self.db.query(models.Product)
        if text_search is not None:
            data = data.filter(models.Product.name.ilike(f"%{text_search.lower()}%"))
        total = data.count()
        if offset is not None and limit is not None:
            data = data.offset(offset).limit(limit)
        data = data.all()
        rc = [
            {
                "id": str(record.id),
                "name": record.name,
                "description": record.description,
                "price": record.price,
                "category": (
                    {"id": str(record.category.id), "name": record.category.name}
                    if record.category
                    else None
                ),
            }
            for record in data
        ]
        return rc, total

    def get_product_id(self, product_id: uuid.UUID):
        product = (
            self.db.query(models.Product)
            .filter(models.Product.id == product_id)
            .first()
        )
        if not product:
            return None
        return product

    def create_product(
        self,
        name: str,
        description: str,
        price: float,
        category_id: uuid.UUID,
    ):

        if category_id:
            category = (
                self.db.query(models.Category)
                .filter(models.Category.id == category_id)
                .first()
            )
            if not category:
                raise HTTPException(404, "Category not found")
        else:
            category = None

        product = models.Product(
            name=name,
            description=description,
            price=price,
            category_id=category_id,
        )

        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def update_product(
        self,
        product_id: str,
        name: str,
        description: str,
        price: float,
        category_id: str,
    ):
        product = (
            self.db.query(models.Product)
            .filter(models.Product.id == product_id)
            .first()
        )
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")

        if name is not None:
            product.name = name
        if description is not None:
            product.description = description
        if price is not None:
            product.price = price

        if category_id is not None:
            category = (
                self.db.query(models.Category)
                .filter(models.Category.id == category_id)
                .first()
            )
            if not category:
                raise HTTPException(status_code=404, detail="Category not found")

            product.category_id = category.id

        self.db.commit()
        self.db.refresh(product)
        return product

    def delete_product(self, product_id: str):
        product = (
            self.db.query(models.Product)
            .filter(models.Product.id == product_id)
            .first()
        )
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")

        self.db.delete(product)
        self.db.commit()
        return {"detail": "Product deleted successfully"}
