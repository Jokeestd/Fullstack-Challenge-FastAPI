from app.services.delivery.base import ChannelDelivery, InvalidFormatError
from app.schemas.notification import NotificationCreate
from datetime import datetime

import logging
import enum

class PushDeliveryStatus(enum.Enum):
    SENT = "sent"
    FAILED = "failed"

class PushDelivery(ChannelDelivery):
    def validate(self, dto: NotificationCreate) -> None:
       # Validate that  dto.recipient is a valid device token
       #token format: token_<alphanumeric>
       if not dto.recipient or not isinstance(dto.recipient, str) or not dto.recipient.startswith("token_") or not dto.recipient[6:].isalnum():
           raise InvalidFormatError("Invalid device token")

    def send(self, dto: NotificationCreate) -> None:
        payload = self.format_payload(dto)
        status = PushDeliveryStatus.SENT
        logging.info("Push content:\n%s\nPush status: \n%s", payload, status.value)
        print("Push content:\n", payload)
        print("Push status:\n", status.value)


    # Format the payload for the push notification
    @staticmethod
    def format_payload(dto: NotificationCreate) -> dict:
        return {
            "recipient": dto.recipient,
            "title": dto.title,
            "content": dto.content,
            "sent_at": datetime.now().isoformat()
        }

