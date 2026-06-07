from fastapi import APIRouter, HTTPException, Path, Query
from pydantic import BaseModel, field_validator
from typing import Annotated

router = APIRouter(prefix="/users", tags=["Usuarios"])
db_usuarios: list[dict] = []

class UsuarioCreate(BaseModel):
    username: str
    edad: int

    @field_validator("username")
    @classmethod
    def validar_username(cls, v: str) -> str:
        if len(v) < 5:
            raise ValueError("El username debe tener al menos 5 caracteres.")
        return v

    @field_validator("edad")
    @classmethod
    def validar_edad(cls, v: int) -> int:
        if v < 18:
            raise ValueError("La edad mínima es 18 años.")
        return v

@router.post("/registro", status_code=201)
def registrar_usuario(usuario: Annotated[UsuarioCreate, None]):
    for u in db_usuarios:
        if u["username"] == usuario.username:
            raise HTTPException(status_code=409, detail="Usuario ya existe.")
    nuevo = {"id": len(db_usuarios) + 1, "username": usuario.username, "edad": usuario.edad}
    db_usuarios.append(nuevo)
    return {"mensaje": f"Bienvenido/a, {usuario.username}!", "usuario": nuevo}

@router.get("/{user_id}")
def obtener_usuario(
    user_id: Annotated[int, Path(gt=0, description="ID del usuario (mayor a 0)")],
    categoria: Annotated[str, Query(min_length=3)] = "general"
):
    for u in db_usuarios:
        if u["id"] == user_id:
            return {"usuario": u, "categoria": categoria}
    raise HTTPException(status_code=404, detail="Usuario no encontrado.")
