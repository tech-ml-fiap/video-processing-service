from app.domain.ports.customer_auth_port import CustomerAuthPort
from app.domain.ports.upload_port import UploadPort
from app.domain.entities.video import Video


class UploadService:
    def __init__(self, upload_port: UploadPort, customer_auth: CustomerAuthPort):
        self.upload_port = upload_port
        self.customer_auth = customer_auth

    def upload_video(self, filename: str, path: str, token: str) -> Video:
        # Criar o vídeo
        user_id = self.customer_auth.verify_token(token)
        video = Video(id=0, filename=filename, path=path, user_id=user_id, status="uploaded")
        # Salva o vídeo no repositório
        return self.upload_port.save_video(video)

    def get_video_status(self, video_id: int) -> str:
        # Recupera o status do vídeo
        return self.upload_port.get_video_status(video_id)
