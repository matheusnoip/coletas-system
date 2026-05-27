
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Sistema de Coletas")

app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
def home():
    return {
        "status": "online",
        "sistema": "Sistema de Coletas"
    }
