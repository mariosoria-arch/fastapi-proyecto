from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Annotated
from dependencies import verify_api_token

router = APIRouter(prefix="/products", tags=["Productos"])
db_productos: list[dict] = []

class ProductoCreate(BaseModel):
    nombre: str
    precio: float

@router.post("/agregar", status_code=201)
def agregar_producto(
    producto: Annotated[ProductoCreate, None],
    _: Annotated[None, Depends(verify_api_token)]
):
    nuevo = {"id": len(db_productos) + 1, **producto.model_dump()}
    db_productos.append(nuevo)
    return {"mensaje": "Producto agregado exitosamente.", "producto": nuevo}

@router.get("/listar")
def listar_productos():
    # FastAPI exige el token porque el router está protegido en main.py
    return {"total": len(db_productos), "productos": db_productos}
