from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
import crud
import schema
import database


app = FastAPI()


@app.on_event("startup")
async def on_startup():
    async with database.engine.begin() as conn:
        await conn.run_sync(database.Base.metadata.create_all)


async def get_db():
    async with database.SessionLocal() as db:
        yield db


@app.get("/")
async def root():
    return {"message": "Are you ready!"}


@app.post("/books/", response_model=schema.BookOut)
async def create_book(book: schema.BookCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_book(db=db, book=book)


@app.get("/books/", response_model=list[schema.BookOut])
async def get_books(db: AsyncSession = Depends(get_db)):
    return await crud.get_books(db=db)


@app.get("/books/{book_id}", response_model=schema.BookOut)
async def get_book(book_id: int, db: AsyncSession = Depends(get_db)):
    db_book = await crud.get_book(db=db, book_id=book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book yo karoche")
    return db_book


@app.put("/books/{book_id}", response_model=schema.BookOut)
async def update_book(book_id: int, book: schema.BookUpdate, db: AsyncSession = Depends(get_db)):
    db_book = await crud.update_book(db=db, book_id=book_id, book=book)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book yo karoche")
    return db_book


@app.delete("/books/{book_id}")
async def delete_book(book_id: int, db: AsyncSession = Depends(get_db)):
    is_deleted = await crud.delete_book(db=db, book_id=book_id)
    if not is_deleted:
        raise HTTPException(status_code=404, detail="Book yo karoche")
    return {"message": "Book ochrildi"}
