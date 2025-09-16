from enum import Enum as PyEnum

class VideoStatus(str, PyEnum):
    UPLOADED = "uploaded"
    PROCESSING = "processing"
    FAILED = "failed"
    COMPLETED = "completed"
    CANCELED = "canceled"