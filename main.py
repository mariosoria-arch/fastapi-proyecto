from fastapi import FastAPI, Depends
from routers import usuarios, productos
from dependencies import verify_api_token

app = FastAPI(
    title="Sistema FastAPI TP1",
    description="API modular con FastAPI - Trabajo Práctico 1",
    version="1.0.0",
)

# Router de usuarios: sin protección global
app.include_router(usuarios.router)

# Router de productos: TODOS los endpoints protegidos con el token
app.include_router(
    productos.router,
    dependencies=[Depends(verify_api_token)],
)

@app.get("/", tags=["Root"])
def root():
    return {"mensaje": "API FastAPI funcionando correctamente."}
