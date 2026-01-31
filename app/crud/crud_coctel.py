from sqlalchemy.orm import Session
from ..models.Coctel import Coctel
from ..schemas.coctel_schema import CoctelCreate, CoctelUpdate
from ..models.Ingrediente import Ingrediente
from ..models.Vaso import Vaso

# CREATE
def crear_coctel(db: Session, coctel: CoctelCreate):
    ingredientes = db.query(Ingrediente).filter(
        Ingrediente.id.in_(coctel.ingredientes_ids)
    ).all()
    vaso=db.query(Vaso).filter(Vaso.id == coctel.vaso_id).first()

    nuevo = Coctel(
        nombre=coctel.nombre,
        descripcion=coctel.descripcion,
        con_alcohol=coctel.con_alcohol,
        tipo=coctel.tipo,
        ingredientes=ingredientes,
        vaso=vaso
        
    )

    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo


# READ - todos
def obtener_cocteles(db: Session):
    return db.query(Coctel).all()

# READ - por id
def obtener_coctel_por_id(db: Session, coctel_id: int):
    return db.query(Coctel).filter(Coctel.id == coctel_id).first()

# UPDATE
def actualizar_coctel(db: Session, coctel_id: int, datos: CoctelUpdate):
    vaso = obtener_coctel_por_id(db, coctel_id)
    if not vaso:
        return None

    for campo, valor in datos.dict(exclude_unset=True).items():
        setattr(vaso, campo, valor)

    db.commit()
    db.refresh(vaso)
    return vaso

# DELETE
def eliminar_coctel(db: Session, coctel_id: int):
    coctel = obtener_coctel_por_id(db, coctel_id)
    if not coctel:
        return None

    db.delete(coctel)
    db.commit()
    return coctel
