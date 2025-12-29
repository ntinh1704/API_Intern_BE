import uuid
from fastapi import HTTPException
from sqlalchemy.orm import Session
from db import models


class DatabaseApi:
    def __init__(self, current_user):
        db, token_data, _ = current_user
        self.db: Session = db
        self.user = token_data

    def get_list_category(
        self,
        offset: int = None,
        limit: int = None,
        text_search: str = None,
    ):
        data = self.db.query(models.Category)
        if text_search is not None:
            data = data.filter(models.Category.name.ilike(f"%{text_search.lower()}%"))
        total = data.count()
        if offset is not None and limit is not None:
            data = data.offset(offset).limit(limit)
        data = data.all()
        rc = [
            {
                "id": str(record.id),
                "name": record.name,
            }
            for record in data
        ]
        return rc, total
    
    def get_category_id(self, category_id: uuid.UUID):
        category = self.db.query(models.Category).filter(models.Category.id == category_id).first()
        if not category:
            return None
        return category
            

    def create_category(self, name: str):
        category = models.Category(
            id=uuid.uuid4(),
            name=name,
        )
        self.db.add(category)
        self.db.commit()
        self.db.refresh(category)
        return category

    def update_category(self, category_id: str, name: str):
        category = (
            self.db.query(models.Category)
            .filter(models.Category.id == category_id)
            .first()
        )
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
        if name is not None:
            category.name = name

        self.db.commit()
        self.db.refresh(category)
        return category

    def delete_category(self, category_id: str):
        category = (
            self.db.query(models.Category)
            .filter(models.Category.id == category_id)
            .first()
        )
        if not category:
            raise HTTPException(status_code=404, detail=("Category not found"))
        
        if category.products and len(category.products) > 0:
            raise HTTPException(status_code=400, detail="Cannot delete category because it has product")
        
        self.db.delete(category)
        self.db.commit()
        return {"detail": "Category deleted successfully"}
