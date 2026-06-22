from fastapi import FastAPI
from pydantic import BaseModel
from scr. from 

emp_router = FastAPI()

@emp_router.get("/")
async def get_allbooks():
    return DB

@emp_router.patch("/{bookid}")
async def update_DB(
    bookid:int,
    book_update: updatebook
):
    for book in DB:
        if book["id"] == bookid:
            book["name"] = book_update.name
            book["com"] = book_update.com
            return book    
