from fastapi import APIRouter
from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.database import SessionLocal
from app.crud import get_leads

router = APIRouter(
    prefix="/leads"
)

templates = Jinja2Templates(
    directory="templates"
)


@router.get(
    "/",
    response_class=HTMLResponse
)
async def list_leads(request: Request):

    db = SessionLocal()

    lista = get_leads(db)

    db.close()

    return templates.TemplateResponse(
        request=request,
        name="leads.html",
        context={
            "leads": lista
        }
    )