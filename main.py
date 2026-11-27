from fastapi import FastAPI
from routers import juegos, socios, lista, prestamo

app = FastAPI(title="API de jueguitos retroooo")

app.include_router(juegos.router)
app.include_router(socios.router)
app.include_router(lista.router)
app.include_router(prestamo.router)