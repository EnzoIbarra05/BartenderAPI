from ..database import Base
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey


class Herramientas(Base):
    __tablename__='Herramientas'
    id = Column(Integer, primary_key=True, index=True)
    nombre=Column(String(100),nullable=False)
    marca=Column(String(100),nullable=False)
