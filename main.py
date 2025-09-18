from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.domain.errors import AuthError
from app.adapters.driver.controllers.upload_controller import router as upload_router

app = FastAPI()

@app.exception_handler(AuthError)
async def auth_error_handler(_, exc: AuthError):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.message})

@app.get("/")
def read_root():
    return {"message": "API de upload e processamento de vídeos"}

app.include_router(upload_router)
