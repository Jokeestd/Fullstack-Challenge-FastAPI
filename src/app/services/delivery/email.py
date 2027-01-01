from app.services.delivery.base import ChannelDelivery, InvalidFormatError
from app.schemas.notification import NotificationCreate
from app.shared.email_validator import validate_email
import logging

class EmailDelivery(ChannelDelivery):
    def validate(self, dto: NotificationCreate) -> None:
        if not validate_email(dto.recipient):
            raise InvalidFormatError("Invalid email address")

    def send(self, dto: NotificationCreate) -> None:
        email_content = self._generate_email_template(dto.title, dto.content)
        logging.info("Email recipient: %s\nEmail content:\n%s", dto.recipient, email_content)
        print("Email recipient:", dto.recipient)
        print("Email content:\n", email_content)

    @staticmethod
    def _generate_email_template(title:str, message: str) -> str:
        # subject and content for the email template
        subject = f"{title}"
        content = f"Dear,\n\n{message}\n\nBest regards,\nYour Company"
        return f"Subject: {subject}\n\n{content}"
        
