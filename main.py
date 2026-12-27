from fastapi import FastAPI
from pydantic import BaseModel,Field

app = FastAPI()

class Book(BaseModel):
    name:str = Field(min_length=1,max_length=100)
    author:str
    year:int = Field(gt=1950)

books1 = [
    {"id": 1, "name": "secret", "author": "veera phani", "year": 1967},
    {"id": 2, "name": "santaclas", "author": "guna", "year": 1982}
]
# crud operation

# POST method
@app.post("/books")
def add_book(books:Book):
    new_book = {
        "id": len(books1) + 1,
       "name": books.name,
        "author":books.author,
        "year":books.year
    }
    books1.append(new_book)
    return new_book

# Get Method
@app.get("/books")
def get_books():
    return books1

# Update Method(PUT method)
@app.put("/books/{book_id}")
def put_books(book_id:int,book:Book):
    for b in books1:
        if b["id"] == book_id:
            b.update({
                "name": book.name,
                "author":book.author,
                "year":book.year
            })
            return b
    return {"error": "Book not found"}


# Delete Method
@app.delete("/books/{book_id}")
def delete_book(book_id:int):
    for x,y in enumerate(books1):
        if y["id"] == book_id:
            books1.pop(x)
            return {"deleted": book_id}
    return {"error":"book not found."}
