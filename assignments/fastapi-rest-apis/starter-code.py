from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

books = [
    {"id": 1, "title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937},
    {"id": 2, "title": "Charlotte's Web", "author": "E.B. White", "year": 1952},
]


class Book(BaseModel):
    # Add title, author, and year fields
    pass


@app.get("/")
def read_root():
    # Return a welcome message
    pass


@app.get("/books")
def read_books():
    # Return the books list
    pass


@app.get("/books/{book_id}")
def read_book(book_id: int):
    # Return the matching book or raise HTTPException with status code 404
    pass


@app.post("/books")
def create_book(book: Book):
    # Add the book and return it
    pass


@app.put("/books/{book_id}")
def update_book(book_id: int, book: Book):
    # Update and return the matching book or raise HTTPException with status code 404
    pass


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    # Remove and return the matching book or raise HTTPException with status code 404
    pass
