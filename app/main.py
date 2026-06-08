from fastapi import FastAPI
from app.database import engine
from app.models import Base
from app.routers import leads
from app.routers import dashboard

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SAFE CRM",
    version="0.1"
)

app.include_router(dashboard.router)
app.include_router(leads.router)