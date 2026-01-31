from ..database import SessionLocal
from ..models import Herramientas
from ..schemas.herramientas_schema import herr_response, herr_crear
from ..crud import crud_heramientas
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

router = APIRouter(prefix="/Herramientas",tags=["Herramientas"]
)

# Dependency DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
        
        
        
#Create
@router.post('/', response_model=herr_response)
def crear_herramienta(crear_herr:herr_crear,db:Session = Depends(get_db)):
    return crud_heramientas.crear_herramienta(db,crear_herr)

#Find All
@router.get('/', response_model=List[herr_response])
def obtener_herramientas(db:Session = Depends(get_db)):
    return crud_heramientas.obtener_herramientas(db)
    
#Get by ID
@router.get('/{herra.id}', response_model=herr_response)
def obtener_by_id(id_obtener: int, bd:Session = Depends(get_db)):
    herramienta_buscada=crud_heramientas.obtener_herr_id(bd,id_obtener)
    if not herramienta_buscada:
        print('No se encontro la herramienta buscada.')
        raise HTTPException(status_code=404, detail="Herramienta no encontrada")
    return herramienta_buscada

@router.delete('/{herr.id}', response_model=herr_response)
def delete_herr(id_obtener: int,bd:Session=Depends(get_db)):
    herramienta_delete= crud_heramientas.delete_herramienta(bd,id_obtener)
    if not herramienta_delete:
        raise HTTPException(status_code=404, detail='Herramienta no encontrada')
    return {'message':'Herramienta eliminada con exito'}