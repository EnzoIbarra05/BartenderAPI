from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime
from ..database import Base
from sqlalchemy.orm import relationship
from app.models.association import coctel_ingrediente

class Ingrediente(Base):
    __tablename__ = "ingredientes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)

    cocteles = relationship(
        "Coctel",
        secondary=coctel_ingrediente,
        back_populates="ingredientes"
    )