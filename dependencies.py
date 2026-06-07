from fastapi import Query, HTTPException
from typing import Annotated

def verify_api_token(token: Annotated[str, Query()] = "") -> None:
    """
    Dependencia de seguridad global.
    Lanza 401 si el token no coincide con el valor esperado.
    """
    if token != "nivel-intermedio-2026":
        raise HTTPException(
            status_code=401,
            detail="Acceso denegado: token inválido."
        )
