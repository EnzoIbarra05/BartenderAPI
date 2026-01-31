from sqlalchemy.orm import Session
from ..schemas.herramientas_schema import herr_crear
from ..models.Herramientas import Herramientas

#Create
def crear_herramienta(bd:Session,data:herr_crear):
    nueva_herramienta=Herramientas(
        nombre=data.nombre,
        marca=data.marca)
    
    bd.add(nueva_herramienta)
    bd.commit()
    bd.refresh(nueva_herramienta)
    return nueva_herramienta

#Find All
def obtener_herramientas(bd:Session):
    return bd.query(Herramientas).all()

#Find by id
def obtener_herr_id(bd:Session,id_herramienta:int):
    herramienta_buscada=bd.query(Herramientas).filter(Herramientas.id == id_herramienta).first()
    
    if not herramienta_buscada:
        print('No se encontro la herramienta buscada')
        return None
    
    return herramienta_buscada

#Delete row
def delete_herramienta(bd:Session,id_herramienta:int):
    herramienta_borrar= obtener_herr_id(bd,id_herramienta)
    
    if not herramienta_borrar:
        print('No se encontro la herramienta a borrar!')
        return None
    bd.delete(herramienta_borrar)
    bd.commit()
    return herramienta_borrar


