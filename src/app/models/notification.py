from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime, String, Text, func
from datetime import datetime
from app.core.database import Base
from app.shared.channel import Channel

class Notification(Base):
  __tablename__ = "notification"
  
  id: Mapped[int] = mapped_column(primary_key=True)
  title: Mapped[str] = mapped_column(String(128))
  content: Mapped[str | None] = mapped_column(Text)
  channel: Mapped[Channel]
  recipient: Mapped[str]

  created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
  updated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), onupdate=func.now())
  