
import sqlalchemy as sa
from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Book(Base):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True)
    title = Column(String)
    author = Column(String)
    publication_year = Column(Integer)

    def __repr__(self):
        return f"Book(id={self.id}, title='{self.title}', author='{self.author}', publication_year={self.publication_year})"
