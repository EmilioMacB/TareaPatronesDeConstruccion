from abc import ABC, abstractmethod

# primero voy a separar las clases de notification en una clase abstracta por que en el monolito 
# se repiten varias cosas con herencia y polimorfismo

class Notification(ABC):
    def __init__(self, priority="normal"):
        self.priority = priority    

    def send(self):
        print(f"\n{'='*50}")
        print(f"Enviando notificación de tipo: {self.__class__.__name__}")
        self._apply_priority()
        self._send_content()
        print(f"Prioridad: {self.priority}")
        print(f"{'='*50}\n")

    @abstractmethod
    def _apply_priority(self):
        pass

    @abstractmethod
    def _send_content(self):
        pass


class EmailNotification(Notification):
    def __init__(self, recipient, subject, body, attachments=None, cc=None, bcc=None, priority="normal"):
        super().__init__(priority)
        self.recipient = recipient
        self.subject = subject
        self.body = body
        self.attachments = attachments if attachments else []
        self.cc = cc if cc else []
        self.bcc = bcc if bcc else []

        def _apply_priority(self):
            if self.priority == "high":
                self.subject = f"[URGENTE] {self.subject}"

        def _send_content(self):
            print(f"Enviando Email a: {self.recipient}")
            print(f"Asunto: {self.subject}")
            print(f"Cuerpo: {self.body}")
            print(f"Adjuntos: {self.attachments}")
            print(f"CC: {self.cc}")
            print(f"BCC: {self.bcc}")


class SMSNotification(Notification):
    def __init__(self, phone_number, message, priority="normal"):
        super().__init__(priority)
        self.phone_number = phone_number
        self.message = message

    def _apply_priority(self):
        if self.priority == "high":
            self.message = f"[URGENTE] {self.message}"

    def _send_content(self):
        print(f"Enviando SMS a: {self.phone_number}")
        print(f"Mensaje: {self.message}")


class PushNotification(Notification):
    def __init__(self, user_id, title, message, priority="normal"):
        super().__init__(priority)
        self.user_id = user_id
        self.title = title
        self.message = message
        self.icon = 'default_icon.png'
        self.sound = 'default_sound.mp3'


    def _apply_priority(self):
        if self.priority == "high":
            self.sound = 'urgent_sound.mp3'
            self.title = f"⚠️ {self.title}"

    def _send_content(self):
        print(f"Enviando Push a usuario ID: {self.user_id}")
        print(f"Título: {self.title}")
        print(f"Mensaje: {self.message}")
        print(f"Icono: {self.icon}")
        print(f"Sonido: {self.sound}")
