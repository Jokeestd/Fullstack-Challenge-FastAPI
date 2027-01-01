from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from app.services.delivery.base import InvalidFormatError, UnsupportedChannelError
from app.api.dependencies import get_notification_service
from app.models.notification import Notification
from app.schemas.notification import NotificationCreate, NotificationResponse
from app.services.notification import NotificationService, NotificationNotFoundError


router = APIRouter()

@router.get("/notifications", response_model=list[NotificationResponse])
def get_notifications(notification_service: NotificationService = Depends(get_notification_service)) -> list[Notification]:
    return notification_service.get_notifications()

@router.get("/notifications/{notification_id}", response_model=NotificationResponse, status_code=status.HTTP_200_OK)
def get_notification(notification_id: int, notification_service: NotificationService = Depends(get_notification_service)) -> Notification:
    notification_object = notification_service.get_notification_by_id(notification_id)
    if notification_object is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Notification not found")
    return notification_object

@router.post("/notifications", response_model=NotificationResponse, status_code=status.HTTP_201_CREATED)
def create_notification(notification: NotificationCreate, background_tasks: BackgroundTasks, notification_service: NotificationService = Depends(get_notification_service)) -> Notification:
    try:
        notification_object = notification_service.create_notification(notification, background_tasks)
    except (InvalidFormatError, UnsupportedChannelError) as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    return notification_object

@router.put("/notifications/{notification_id}", response_model=NotificationResponse, status_code=status.HTTP_200_OK)
def update_notification(notification_id: int, notification: NotificationCreate, notification_service: NotificationService = Depends(get_notification_service)) -> Notification:
    try:
        response = notification_service.update_notification(notification_id, notification)
    except NotificationNotFoundError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Notification not found")

    return response

@router.delete("/notifications/{notification_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_notification(notification_id: int, notification_service: NotificationService = Depends(get_notification_service)) -> None:
    try:
        notification_service.delete_notification(notification_id)
    except NotificationNotFoundError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Notification not found")