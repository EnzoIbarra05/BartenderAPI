from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base

class Vaso(Base):
    __tablename__ = "vasos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), nullable=False)
    capacidad= Column(String(50), nullable=False)

    cocteles = relationship("Coctel",back_populates="vaso")
