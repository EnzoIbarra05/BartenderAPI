from sqlalchemy import Table, Column, Integer, ForeignKey
from app.database import Base

coctel_ingrediente = Table(
    "coctel_ingrediente",
    Base.metadata,
    Column("coctel_id", Integer, ForeignKey("cocteles.id")),
    Column("ingrediente_id", Integer, ForeignKey("ingredientes.id"))
)
