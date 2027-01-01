from pydantic import BaseModel, ConfigDict, Field, StringConstraints
from typing import Annotated
from app.shared.channel import Channel
from datetime import datetime

class NotificationCreate(BaseModel):
  title: Annotated[str, StringConstraints(min_length=1, max_length=128, strip_whitespace=True)]
  content: str | None = None
  channel: Channel = Field(..., description="The channel through which the notification will be sent")
  recipient: str = Field(..., description="The recipient of the notification")

class NotificationResponse(BaseModel):
  id: int
  title: str
  content: str | None = None
  channel: Channel
  recipient: str
  created_at: datetime
  updated_at: datetime | None = None

  model_config = ConfigDict(from_attributes=True)
