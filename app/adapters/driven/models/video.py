from sqlalchemy import Column, Integer, String, Enum
from app.database import Base
from app.shared.enums.status import VideoStatus


class VideoModel(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    path = Column(String)
    user_id = Column(Integer)
    status = Column(Enum(VideoStatus), default=VideoStatus.UPLOADED)