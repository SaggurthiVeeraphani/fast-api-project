from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "author":"veera phani", "title":"life of a pie"},
    {"id":2, "author":"pavani", "title":"story of a girl"}
]

authors = []
@app.get("/health")
def health_check():
    return {"status":"ok"}

@app.get("/books")
def get_books():
    return books


@app.get("/author")
def get_author():
    for x in books:
        if x["author"] not in authors:
            authors.append(x["author"])
    return authors