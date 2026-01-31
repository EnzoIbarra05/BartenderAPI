from pydantic import BaseModel

class herr_base(BaseModel):
    nombre:str
    marca:str

class herr_crear(herr_base):
    pass

class herr_response(herr_base):
    id: int

    class Config:
        orm_mode = True
