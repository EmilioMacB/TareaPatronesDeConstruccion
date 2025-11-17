from abc import ABC, abstractmethod
from notifications import Notification, EmailNotification, SMSNotification, PushNotification

# en el monolito la clase de NotificationSystem tenia todos los metodos "create" que viola los principios 
# Open/Closed y Single Responsibility, por lo que voy a crear una clase abstracta Factory

# creador factory abstracto
class NotificationCreator(ABC):
   # interfaz de la Fábrica. Declara el "método de fábrica que las subclases deberán implementar.
    
    @abstractmethod
    def create_notification(self, **kwargs) -> Notification:
        pass


# creador de notificaciones email
class EmailCreator(NotificationCreator):
    
    def create_notification(self, **kwargs) -> Notification:
        return EmailNotification(
            recipient=kwargs.get('recipient'),
            subject=kwargs.get('subject'),
            body=kwargs.get('body'),
            priority=kwargs.get('priority', 'normal')
        )
    
# creador de notificaciones SMS
class SmsCreator(NotificationCreator):

    def create_notification(self, **kwargs) -> Notification:
        return SMSNotification(
            phone=kwargs.get('phone'),
            message=kwargs.get('message'),
            priority=kwargs.get('priority', 'normal')
        )
    
# creador de notificaciones push
class PushCreator(NotificationCreator):

    def create_notification(self, **kwargs) -> Notification:
        return PushNotification(
            user_id=kwargs.get('user_id'),
            title=kwargs.get('title'),
            message=kwargs.get('message'),
            priority=kwargs.get('priority', 'normal')
        )