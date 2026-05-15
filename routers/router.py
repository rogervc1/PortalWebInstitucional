from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request, "index.html")


@router.get("/documentos", response_class=HTMLResponse)
async def documentos(request: Request):
    return templates.TemplateResponse(request, "documentos.html")


@router.get("/eventos", response_class=HTMLResponse)
async def eventos(request: Request):
    return templates.TemplateResponse(request, "eventos.html")


@router.get("/nosotros", response_class=HTMLResponse)
async def nosotros(request: Request):
    return templates.TemplateResponse(request, "nosotros.html")
