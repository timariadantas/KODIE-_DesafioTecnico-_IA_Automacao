import os
from dotenv import load_dotenv
from google import genai

from app.schemas.message import ClassificationResult
from app.prompts.classification_prompt import CLASSIFICATION_PROMPT

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY não configurada.")

client = genai.Client(api_key=API_KEY)


def classify_message(message: str) -> ClassificationResult:

    prompt = f"""
    {CLASSIFICATION_PROMPT}

    Mensagem do cliente:
    {message}
    """

    response_format = {
        "type": "text",
        "mime_type": "application/json",
        "schema": ClassificationResult.model_json_schema()
    }

    interaction = client.interactions.create(
        model=MODEL,
        input=prompt,
        response_format=response_format
    )

    if not interaction.output_text:
        raise ValueError("O Gemini não retornou uma resposta.")

    return ClassificationResult.model_validate_json(
        interaction.output_text
    )
