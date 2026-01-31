from sqlalchemy.orm import Session
from ..models.Ingrediente import Ingrediente
from ..schemas.ingrediente_schemas import IngredienteCreate


#CREATE
def crear_ingrediente(db:Session,ingrediente:IngredienteCreate):
    nuevo_ingrediente= Ingrediente(nombre=ingrediente.nombre)
    
    db.add(nuevo_ingrediente)
    db.commit()
    db.refresh(nuevo_ingrediente)
    return nuevo_ingrediente

#FIND ALL
def obtener_ingredientes(db:Session):
    return db.query(Ingrediente).all()

#FIND BY ID
def obtener_ingredientes_id(db:Session, ing_id:int):
    return db.query(Ingrediente).filter(Ingrediente.id == ing_id).first()

#DELETE BY ID
def delete_ingredientes(db:Session, ing_id:int):
    ing=obtener_ingredientes_id(db,ing_id)
    if not ing:
        return 'No se encontro el ingrediente'
    db.delete(ing)
    db.commit()
    return ing


    