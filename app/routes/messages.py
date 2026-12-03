from fastapi import APIRouter, HTTPException

from app.schemas.message import (
    MessageRequest,
    ClassificationResult
)

from app.services.ai_service import classify_message


router = APIRouter(
    prefix="/messages",
    tags=["Mensagens"]
)


@router.post(
    "/classify",
    response_model=ClassificationResult
)
def classify(request: MessageRequest):

    try:
        result = classify_message(request.message)
        return result

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao classificar mensagem: {str(error)}"
        )
