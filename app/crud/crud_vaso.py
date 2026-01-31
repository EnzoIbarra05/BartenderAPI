from sqlalchemy.orm import Session
from ..models.Vaso import Vaso 
from ..schemas.vaso_schema import vaso_create, vaso_update

#CREATE
def crear_vaso(db:Session,vaso_create=vaso_create):
    vaso_nuevo= Vaso(
        nombre=vaso_create.nombre,
        capacidad=vaso_create.capacidad)
    
    db.add(vaso_nuevo)
    db.commit()
    db.refresh(vaso_nuevo)
    return vaso_nuevo

#FIND ALL
def obtener_vasos(db:Session):
    return db.query(Vaso).all()

# FIND BY ID
def obtener_vaso_id(db:Session,id_vaso:int):
    return db.query(Vaso).filter(Vaso.id == id_vaso).first()

#DELETE
def delete_vaso(db:Session,id_vaso:int):
    vaso = obtener_vaso_id(db, id_vaso)
    if not vaso:
        return None

    db.delete(vaso)
    db.commit()
    return vaso

#UPDATE
def editar_vaso(db:Session,id_vaso:int , datos:vaso_update):
    vaso = obtener_vaso_id(db, id_vaso)
    if not vaso:
        return None
    
    for campo,valor in datos.model_dump(exclude_unset=True).items():
        setattr(vaso,campo,valor)
        
    db.commit()
    db.refresh(vaso)
    return(vaso)     
    
    

    
