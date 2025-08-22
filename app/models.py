from typing import List
from pydantic import BaseModel
class TranslateRequest(BaseModel):
    text: str

class TranslateResponse(BaseModel):
    signs: List[str]