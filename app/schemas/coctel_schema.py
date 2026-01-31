from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from .ingrediente_schemas import IngredienteResponse

class CoctelBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    con_alcohol: bool
    tipo: str
    ingredientes_ids: list[int] = []
    vaso_id:int

class CoctelCreate(CoctelBase):
    pass

class CoctelUpdate(BaseModel):
    nombre: Optional[str]
    descripcion: Optional[str]
    con_alcohol: Optional[bool]
    tipo: Optional[str]

class CoctelResponse(CoctelBase):
    id: int
    creado_en: datetime
    ingredientes: list[IngredienteResponse]

    class Config:
        orm_mode = True