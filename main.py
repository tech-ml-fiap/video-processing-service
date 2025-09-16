# app/main.py

from fastapi import FastAPI
from app.adapters.driver.controllers.upload_controller import router as upload_router

app = FastAPI()

app.include_router(upload_router)

# Página inicial
@app.get("/")
def read_root():
    return {"message": "API de upload e processamento de vídeos"}
