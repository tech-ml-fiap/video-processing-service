import os, shutil
from fastapi import APIRouter, File, UploadFile, Security, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.adapters.driven.gateways.customer_auth_http import CustomerAuthHttp
from app.domain.services.upload_service import UploadService
from app.adapters.driven.repositories.video_repository import VideoRepository

router = APIRouter()
security = HTTPBearer(auto_error=False)

@router.post("/upload/")
async def upload_video(
    file: UploadFile = File(...),
    credentials: HTTPAuthorizationCredentials | None = Security(security),
):
    token = credentials.credentials if credentials else None
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciais ausentes")

    upload_path = f"uploads/{file.filename}"
    os.makedirs(os.path.dirname(upload_path), exist_ok=True)
    with open(upload_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    upload_service = UploadService(
        upload_port=VideoRepository(),
        customer_auth=CustomerAuthHttp(os.getenv("CUSTOMER_SERVICE_URL")),
    )

    video = upload_service.upload_video(file.filename, upload_path, token)
    return {"video_id": video.id, "status": video.status}
