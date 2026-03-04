from sqlalchemy import Column, Integer, String
from database import Base

class Book(Base):
    __tablename__ = "book"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(20), nullable=False)
    description = Column(String)
    price = Column(Integer, nullable=False)
