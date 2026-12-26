from fastapi import FastAPI
from pydantic import BaseModel,Field

app = FastAPI()

# describing the shape of the book
class Book(BaseModel):
    title: str
    author: str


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
def create_book(book : Book):
    new_book = {
        "id" : len(books)+1,
        "author" : book.author,
        "title" : book.title
    }
    books.append(new_book)
    return new_book


class author_details(BaseModel):
    name: str = Field(min_length=1,max_length=100)
    phone_number:str
    age:int = Field(gt=25)


@app.post("/authors")
def create_new_authors(author:author_details):
    new_author = {
        "id":len(authors)+1,
        "name": author.name,
        "age":author.age,
        "phone_number":author.phone_number
    }
    authors.append(new_author)
    return new_author



@app.get("/authors")
def get_authors():
    return authors
