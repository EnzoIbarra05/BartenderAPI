from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import SessionLocal
from app.crud import crud_vaso
from app.schemas import vaso_schema

router = APIRouter(
    prefix="/vasos",
    tags=["Cristaleria"]
)

# Dependency DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
# CREATE
@router.post("/", response_model=vaso_schema.vaso_response)
def crear(vaso: vaso_schema.vaso_create, db: Session = Depends(get_db)):
    return crud_vaso.crear_vaso(db, vaso)

# READ ALL
@router.get("/", response_model=List[vaso_schema.vaso_response])
def listar(db: Session = Depends(get_db)):
    return crud_vaso.obtener_vasos(db)

# READ BY ID
@router.get("/{vaso_id}", response_model=vaso_schema.vaso_response)
def obtener(vaso_id: int, db: Session = Depends(get_db)):
    vaso = crud_vaso.obtener_vaso_id(db, vaso_id)
    if not vaso:
        raise HTTPException(status_code=404, detail="Vaso no encontrado")
    return vaso

# UPDATE
@router.put("/{vaso_id}", response_model=vaso_schema.vaso_response)
def actualizar(
    vaso_id: int,
    datos: vaso_schema.vaso_update,
    db: Session = Depends(get_db)
):
    vaso = crud_vaso.editar_vaso(db, vaso_id, datos)
    if not vaso:
        raise HTTPException(status_code=404, detail="Vaso no encontrado")
    return vaso

# DELETE
@router.delete("/{vaso_id}")
def eliminar(vaso_id: int, db: Session = Depends(get_db)):
    vaso = crud_vaso.delete_vaso(db, vaso_id)
    if not vaso:
        raise HTTPException(status_code=404, detail="Vaso no encontrado")
    return {"message": "Vaso eliminado correctamente"}
