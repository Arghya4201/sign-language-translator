# main.py
from fastapi import FastAPI
from app.routes import router as base_router
from app.translate import router as translate_router

app = FastAPI(title="Sign Language Translator API")

# include routes
app.include_router(base_router)
app.include_router(translate_router)
