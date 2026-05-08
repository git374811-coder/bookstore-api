
from typing import List
from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

class Book(Base):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True)
    title = Column(String)
    description = Column(String)

    authors = relationship('Author', secondary='book_authors')
    genres = relationship('Genre', secondary='book_genres')

    def __init__(self, title: str, description: str):
        self.title = title
        self.description = description

