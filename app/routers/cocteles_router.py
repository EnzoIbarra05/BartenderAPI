from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import SessionLocal
from app.crud import crud_coctel
from app.schemas import coctel_schema

router = APIRouter(
    prefix="/cocteles",
    tags=["Cocteles"]
)

# Dependency DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CREATE
@router.post("/", response_model=coctel_schema.CoctelResponse)
def crear(coctel: coctel_schema.CoctelCreate, db: Session = Depends(get_db)):
    return crud_coctel.crear_coctel(db, coctel)

# READ ALL
@router.get("/", response_model=List[coctel_schema.CoctelResponse])
def listar(db: Session = Depends(get_db)):
    return crud_coctel.obtener_cocteles(db)

# READ BY ID
@router.get("/{coctel_id}", response_model=coctel_schema.CoctelResponse)
def obtener(coctel_id: int, db: Session = Depends(get_db)):
    coctel = crud_coctel.obtener_coctel_por_id(db, coctel_id)
    if not coctel:
        raise HTTPException(status_code=404, detail="Cóctel no encontrado")
    return coctel

# UPDATE
@router.put("/{coctel_id}", response_model=coctel_schema.CoctelResponse)
def actualizar(
    coctel_id: int,
    datos: coctel_schema.CoctelUpdate,
    db: Session = Depends(get_db)
):
    coctel = crud_coctel.actualizar_coctel(db, coctel_id, datos)
    if not coctel:
        raise HTTPException(status_code=404, detail="Cóctel no encontrado")
    return coctel

# DELETE
@router.delete("/{coctel_id}")
def eliminar(coctel_id: int, db: Session = Depends(get_db)):
    coctel = crud_coctel.eliminar_coctel(db, coctel_id)
    if not coctel:
        raise HTTPException(status_code=404, detail="Cóctel no encontrado")
    return {"message": "Cóctel eliminado correctamente"}
