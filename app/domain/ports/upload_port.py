from abc import ABC, abstractmethod
from app.domain.entities.video import Video


class UploadPort(ABC):

    @abstractmethod
    def save_video(self, video: Video) -> Video:
        pass

    @abstractmethod
    def get_video_status(self, video_id: int) -> str:
        pass
