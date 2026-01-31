from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from ..database import Base
from app.models.association import coctel_ingrediente

class Coctel(Base):
    __tablename__ = "cocteles"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(String(255))
    con_alcohol = Column(Boolean)
    tipo = Column(String(50))
    creado_en = Column(DateTime, default=datetime.utcnow)

    vaso_id = Column(
        Integer,
        ForeignKey("vasos.id"),
        nullable=False
    )

    ingredientes = relationship(
        "Ingrediente",
        secondary=coctel_ingrediente,
        back_populates="cocteles"
    )

    vaso = relationship(
        "Vaso",
        back_populates="cocteles"
    )
