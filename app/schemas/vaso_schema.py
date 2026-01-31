from pydantic import BaseModel
from typing import Optional

class vaso_model(BaseModel):
     nombre:str
     capacidad:str
     
class vaso_create(vaso_model):
    pass

class vaso_update(BaseModel):
    nombre: Optional[str] = None
    capacidad: Optional[str] = None
    
class vaso_response(vaso_model):
    id: int
    class Config:
        orm_mode = True