from fastapi import FastAPI

from sqlmodel import SQLModel

from app.core.database import engine

from app.api.routes_main import api_router

app = FastAPI()

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)


# Main chamando apenas uma vez e acessando todas as rotas (somente uma no momento)
app.include_router(api_router)
