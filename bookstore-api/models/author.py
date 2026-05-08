
import uuid
from sqlalchemy import Column, String, Integer, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base
from bookstore_api.models.base import Base

class Author(Base):
    __tablename__ = 'authors'

    id = Column(UUID(as_text=True), primary_key=True)
    name = Column(String)
    email = Column(String)

    books = db.relationship('Book', backref='author')
