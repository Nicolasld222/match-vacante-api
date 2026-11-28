import re
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://portafolio-web-nu-sandy.vercel.app"],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)

SKILLS = {
    "php": "Proyecto donde lo usaste",
    "laravel": "Proyecto donde lo usaste",
    "mysql": "Proyecto donde lo usaste",
    "javascript": "Envío de mensajes a Discord",
    "git": "Mis repositorios en GitHub",
}

class Vacante(BaseModel):
    texto: str = Field(max_length=5000)

@app.post("/match")
def match(vacante: Vacante):
    texto = vacante.texto.lower()
    return [
        {"skill": s, "evidencia": e}
        for s, e in SKILLS.items()
        if re.search(rf"(?<!\w){re.escape(s)}(?!\w)", texto)
    ]