
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Sistema de Coletas")

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"

@app.get("/")
def home():
    return {
        "status": "online",
        "sistema": "Sistema de Coletas"
    }
