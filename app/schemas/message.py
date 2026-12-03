from pydantic import BaseModel, Field


class MessageRequest(BaseModel):
    message: str = Field(
        min_length=5,
        max_length=5000,
        description="Mensagem enviada pelo cliente"
    )


class ClassificationResult(BaseModel):
    categoria: str
    tipo: str
    prioridade: str
    departamento: str
    resumo: str
    justificativa: str
    mensagem_original: str
