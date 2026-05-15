from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from routers import router

app = FastAPI(title="Proyeccion Social")

# Montar archivos estaticos (CSS, JS, imagenes)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Incluir las rutas del router
app.include_router(router)
