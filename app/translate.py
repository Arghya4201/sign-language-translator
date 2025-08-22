# app/translate.py

from fastapi import APIRouter
from app.models import TranslateRequest, TranslateResponse
from app.utils import english_to_asl, map_to_signs

router = APIRouter(prefix="/translate", tags=["Translation"])

@router.post("/text", response_model=TranslateResponse)
def translate_text(request: TranslateRequest):
    asl_text = english_to_asl(request.text)
    signs = map_to_signs(asl_text)
    return TranslateResponse(signs=signs)
