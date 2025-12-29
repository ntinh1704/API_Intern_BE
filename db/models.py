from sqlalchemy import Column, Integer, String, DECIMAL, Boolean, text
from db.database import Base
from passlib.hash import bcrypt

import uuid
from sqlalchemy.dialects.postgresql import UUID


MAX_BCRYPT_LENGTH = 72

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Enum,
    ForeignKey,
    Date,
    DateTime,
    DECIMAL,
    func,
    UniqueConstraint,
    Index,
    Computed,
    Float,
)
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class User(Base):
    __tablename__ = "user"

    # uuid = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    id = Column(Integer, primary_key=True, unique=True, nullable=False)
    username = Column(String(255))
    password = Column(String(255))

    def verify_password(self, password: str) -> bool:
        truncated_password = password.encode("utf-8")[:MAX_BCRYPT_LENGTH]
        return bcrypt.verify(truncated_password, self.password)

    def set_password(self, password: str):
        truncated_password = password.encode("utf-8")[:MAX_BCRYPT_LENGTH]
        self.password = bcrypt.hash(truncated_password)


class Product(Base):
    __tablename__ = "product"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255))
    description = Column(Text)
    price = Column(Float)
    category_id = Column(UUID(as_uuid=True), ForeignKey("category.id"), default=uuid.uuid4)
    category = relationship("Category", back_populates="products")

class Category(Base):
    __tablename__ = "category"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False)
    name = Column(String(255))
    products = relationship("Product",back_populates="category")
