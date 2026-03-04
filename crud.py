from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
import models
import schema


async def create_book(db: AsyncSession, book: schema.BookCreate):
    db_book = models.Book(
        name=book.name,
        description=book.description,
        price=book.price,
    )
    db.add(db_book)
    await db.commit()
    await db.refresh(db_book)
    return db_book



async def get_books(db: AsyncSession):
    result = await db.execute(select(models.Book))
    return list(result.scalars().all())


async def get_book(db: AsyncSession, book_id: int):
    result = await db.execute(select(models.Book).where(models.Book.id == book_id))
    return result.scalars().first()


async def update_book(db: AsyncSession, book_id: int, book: schema.BookUpdate):
    db_book = await get_book(db, book_id)
    if not db_book:
        return None

    db_book.name = book.name
    db_book.description = book.description
    db_book.price = book.price

    await db.commit()
    await db.refresh(db_book)
    return db_book


async def delete_book(db: AsyncSession, book_id: int):
    db_book = await get_book(db, book_id)
    if not db_book:
        return False

    await db.delete(db_book)
    await db.commit()
    return True
