from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# describing the shape of the book
class Book(BaseModel):
    title:str
    author:str


books = [
    {"id": 1, "author":"veera phani", "title":"life of a pie"},
    {"id": 1, "author":"veera phani", "title":"life of a pie"},
    {"id": 1, "author":"veera phani", "title":"life of a pie"},
    {"id": 1, "author":"veera phani", "title":"life of a pie"},
    {"id":2, "author":"pavani", "title":"story of a girl"}
]

authors = []
@app.get("/health")
def health_check():
    return {"status":"ok"}

@app.get("/books")
def get_books(author:str | None=None, limit:int = 10):
    results = books
    if author:
        results = [book for book in books if book['author'] == author]
    return results[:limit]


@app.get("/author")
def get_author():
    for x in books:
        if x["author"] not in authors:
            authors.append(x["author"])
    return authors

@app.get("/books/{book_id}")
def get_book_by_id(book_id:int):
    for x in books:
        if x["id"] == book_id:
            return x

@app.get("/authors/{author_name}")
def get_author_name(author_name : str):
    x = [book for book in books if book["author"] == author_name]
    return x



# post requests
@app.post("/books")
def create_book(book = Book):
    new_book = {
        "id" : len(books)+1,
        "author" : book.author,
        "title" : book.title
    }
    return new_book
