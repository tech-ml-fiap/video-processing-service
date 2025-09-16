from sqlalchemy.orm import Session

from app.adapters.driven.models.video import VideoModel
from app.database import SessionLocal
from app.domain.ports.upload_port import UploadPort
from app.domain.entities.video import Video


class VideoRepository(UploadPort):
    def __init__(self):
        # Cria uma nova sessão para interagir com o banco de dados
        self.db = SessionLocal()

    def save_video(self, video: Video) -> Video:
        db_video = VideoModel(
            filename=video.filename,
            path=video.path,
            user_id=video.user_id,
            status=video.status
        )

        # Adiciona o vídeo à sessão e persiste no banco
        self.db.add(db_video)
        self.db.commit()
        self.db.refresh(db_video)

        # Retorna o vídeo com o ID atribuído
        video.id = db_video.id
        return video

    def get_video_status(self, video_id: int) -> str:
        db_video = self.db.query(VideoModel).filter(VideoModel.id == video_id).first()
        return db_video.status if db_video else "not found"
