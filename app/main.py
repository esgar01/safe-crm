from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="base.html",
        context={}
    )


@app.get("/leads", response_class=HTMLResponse)
async def leads(request: Request):

    lista = []

    return templates.TemplateResponse(
        request=request,
        name="leads.html",
        context={
            "leads": lista
        }
    )

@app.get("/leads/new", response_class=HTMLResponse)
async def new_lead(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="new_lead.html",
        context={}
    )