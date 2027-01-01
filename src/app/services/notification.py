from app.models.notification import Notification
from app.schemas.notification import NotificationCreate, NotificationResponse
from sqlalchemy.orm import Session
from fastapi import BackgroundTasks
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from app.services.delivery.base import UnsupportedChannelError

from app.services.delivery.base import ChannelDelivery
from app.services.delivery.email import EmailDelivery
from app.services.delivery.sms import SMSDelivery
from app.services.delivery.push import PushDelivery
from app.shared.channel import Channel

class NotificationNotFoundError(Exception):
    pass


class NotificationService:
    def __init__(self, db: Session):
        self.db = db
        self.channel_deliveries: dict[Channel, ChannelDelivery] = {
            Channel.EMAIL: EmailDelivery(),
            Channel.SMS: SMSDelivery(),
            Channel.PUSH: PushDelivery(),
        }

    def create_notification(self, notification: NotificationCreate, background_tasks: BackgroundTasks) -> Notification:
        # Select the appropriate delivery channel based on the notification's channel
        channel_delivery = self.channel_deliveries.get(notification.channel)
        print("Selected channel delivery:", channel_delivery)
        if channel_delivery is None:
            raise UnsupportedChannelError(f"No delivery channel found for {notification.channel}")
        channel_delivery.validate(notification)

        notification_instance = Notification(
            title=notification.title,
            content=notification.content,
            channel=notification.channel,
            recipient=notification.recipient
        )

        try:
            self.db.add(notification_instance)
            self.db.commit()
        except SQLAlchemyError:
            self.db.rollback()
            raise
        self.db.refresh(notification_instance)
        
        background_tasks.add_task(channel_delivery.send, notification)
        return notification_instance

    def get_notifications(self) -> list[Notification]:
        return self.db.scalars(select(Notification)).all()

    def get_notification_by_id(self, notification_id: int) -> Notification | None:
        stmt = select(Notification).where(Notification.id == notification_id)
        return self.db.scalars(stmt).first()

    def update_notification(self, notification_id: int, notification: NotificationCreate) -> Notification:
        notification_object = self.get_notification_by_id(notification_id)
        if notification_object is None:
            raise NotificationNotFoundError("Notification not found")

        notification_object.title = notification.title
        notification_object.content = notification.content
        notification_object.channel = notification.channel

        try:
            self.db.commit()
        except SQLAlchemyError:
            self.db.rollback()
            raise

        self.db.refresh(notification_object)
        return notification_object

    def delete_notification(self,notification_id: int) -> None:
        notification = self.get_notification_by_id(notification_id)
        if notification is None:
            raise NotificationNotFoundError("Notification not found")

        try:
            self.db.delete(notification)
            self.db.commit()
        except SQLAlchemyError:
            self.db.rollback()
            raise
