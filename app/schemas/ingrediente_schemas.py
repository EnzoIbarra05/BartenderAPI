from pydantic import BaseModel

class IngredienteBase(BaseModel):
    nombre: str
    
class IngredienteCreate(IngredienteBase):
    pass

class IngredienteResponse(IngredienteBase):
    id: int

    class Config:
        orm_mode = True
