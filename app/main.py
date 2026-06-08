from fastapi import FastAPI

app = FastAPI(
    title="SAFE CRM",
    description="CRM para SAFE Agency",
    version="0.1"
)

@app.get("/")
def home():
    return {
        "message": "Bienvenido a SAFE CRM"
    }