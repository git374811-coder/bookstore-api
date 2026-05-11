
from fastapi import APIRouter, Depends
from bookstore_api.schemas.books import BookSchema
from bookstore_api.db.books import get_all_books, create_book, update_book, delete_book

router = APIRouter(prefix="/books")

@router.get("/")
async def read_books():
    return {"message": "Read all books"}

@router.get("/{book_id}")
async def read_book(book_id: int):
    book = await get_all_books().get(book_id)
    if not book:
        return {"message": "Book not found"}
    return BookSchema.from_orm(book).dict()

@router.post("/")
async def create_book_request(body: BookSchema):
    book = await create_book(body)
    return {"message": f"Book created with ID {book.id}"}

@router.put("/{book_id}")
async def update_book_request(book_id: int, body: BookSchema):
    if not (await get_all_books()).get(book_id):
        return {"message": "Book not found"}
    await update_book(book_id, body)
    return {"message": f"Book updated with ID {book_id}"}

@router.delete("/{book_id}")
async def delete_book_request(book_id: int):
    if not (await get_all_books()).get(book_id):
        return {"message": "Book not found"}
    await delete_book(book_id)
    return {"message": f"Book deleted with ID {book_id}"}
