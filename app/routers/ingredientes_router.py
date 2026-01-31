from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import SessionLocal
from app.crud import crud_ingrediente
from app.schemas import ingrediente_schemas

router=APIRouter(
    prefix='/ingredientes',
    tags=['Ingredientes']
)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
#Create

@router.post('/', response_model= ingrediente_schemas.IngredienteResponse)
def crear(ingrediente: ingrediente_schemas.IngredienteCreate, db: Session = Depends(get_db)):
   return crud_ingrediente.crear_ingrediente(db,ingrediente)   

# READ ALL
@router.get("/", response_model=List[ingrediente_schemas.IngredienteResponse])
def listar(db: Session = Depends(get_db)):
    return crud_ingrediente.obtener_ingredientes(db)

# READ BY ID
@router.get("/{ing_id}", response_model=ingrediente_schemas.IngredienteResponse)
def obtener(ing_id: int, db: Session = Depends(get_db)):
    ing = crud_ingrediente.obtener_ingredientes_id(db, ing_id)
    if not ing:
        raise HTTPException(status_code=404, detail="Ingrediente no encontrado")
    return ing

# DELETE
@router.delete("/{ing_id}")
def eliminar(ing_id: int, db: Session = Depends(get_db)):
    ing = crud_ingrediente.delete_ingredientes(db, ing_id)
    if not ing:
        raise HTTPException(status_code=404, detail="Ingrediente no encontrado")
    return {"message": "Ingrediente eliminado correctamente"}


