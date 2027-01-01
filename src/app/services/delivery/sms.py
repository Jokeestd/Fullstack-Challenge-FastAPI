from app.services.delivery.base import ChannelDelivery, InvalidFormatError
from app.schemas.notification import NotificationCreate
from datetime import datetime

import logging

class SMSDelivery(ChannelDelivery):
    def validate(self, dto: NotificationCreate) -> None:
       # Validate that the recipient is a valid phone number and allow country codes
       if not dto.recipient or not isinstance(dto.recipient, str) or not dto.recipient.lstrip("+").isdigit():
           raise InvalidFormatError("Invalid phone number")
       # validate content is max 160 characters
       if len(dto.content) > 160:
           raise InvalidFormatError("SMS content exceeds 160 characters")

    def send(self, dto: NotificationCreate) -> None:
        logging.info("SMS recipient: %s\nSMS content:\n%s", dto.recipient, dto.content)
        print("SMS recipient:", dto.recipient)
        print("SMS message:\n", dto.content)
        print("SMS sent date:\n", datetime.now())

        
