from fastapi import FastAPI

from app.routes.messages import router as messages_router


app = FastAPI(
    title="ClassificaIA",
    description="API inteligente para classificação de mensagens",
    version="1.0.0"
)


app.include_router(messages_router)


@app.get("/")
def home():
    return {
        "projeto": "ClassificaIA",
        "status": "online",
        "mensagem": "API funcionando corretamente"
    }
