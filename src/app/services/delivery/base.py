from abc import ABC, abstractmethod
from app.schemas.notification import NotificationCreate

class ChannelDelivery(ABC):

    @abstractmethod
    def validate(self, dto: NotificationCreate) -> None:
        pass

    @abstractmethod
    def send(self, dto: NotificationCreate) -> None:
        pass

class InvalidFormatError(Exception):
    pass

class UnsupportedChannelError(Exception):
    pass