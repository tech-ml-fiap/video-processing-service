import os

from fastapi import APIRouter, File, UploadFile, Depends, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.adapters.driven.gateways.customer_auth_http import CustomerAuthHttp
from app.domain.services.upload_service import UploadService
from app.adapters.driven.repositories.video_repository import VideoRepository
import shutil

router = APIRouter()
security = HTTPBearer(auto_error=False)


@router.post("/upload/")
async def upload_video(file: UploadFile = File(...),
                       credentials: HTTPAuthorizationCredentials = Security(security)):
    video_repository = VideoRepository()
    customer_auth = CustomerAuthHttp()
    upload_service = UploadService(upload_port=video_repository, customer_auth=customer_auth)

    # Definir o caminho de upload
    upload_path = f"uploads/{file.filename}"

    # Cria o diretório 'uploads' se ele não existir
    os.makedirs(os.path.dirname(upload_path), exist_ok=True)

    # Salva o arquivo
    with open(upload_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    video = upload_service.upload_video(file.filename, upload_path, credentials.credentials)

    return {"video_id": video.id, "status": video.status}
