from notifications import EmailNotification
from typing import List

# tenemos un create_complex_email que tiene muchos parametros opcionales y hace que el metodo sea dificil de leer y mantener
# el Builder nos permite construir un objeto complejo paso a paso

class EmailBuilder:
    
    def __init__(self):
        #Todas las partes del futuro email se guardan aquí temporalmente.
        
        self.recipient: str = ""
        self.subject: str = "Sin Asunto"
        self.body_parts: List[str] = []
        self.attachments: List[str] = []
        self.cc: List[str] = []
        self.bcc: List[str] = []
        self.priority: str = 'normal'

    def set_recipient(self, recipient: str) -> 'EmailBuilder':
        self.recipient = recipient
        return self  

    def set_subject(self, subject: str) -> 'EmailBuilder':
        self.subject = subject
        return self
    
    def set_priority(self, priority: str) -> 'EmailBuilder':
            self.priority = priority
            return self
    
    def add_body_part(self, part: str) -> 'EmailBuilder':
        self.body_parts.append(part)
        return self

    def add_attachment(self, attachment: str) -> 'EmailBuilder':
        self.attachments.append(attachment)
        return self
    
    def add_cc(self, cc_recipient: str) -> 'EmailBuilder':
        self.cc.append(cc_recipient)
        return self
        
    def add_bcc(self, bcc_recipient: str) -> 'EmailBuilder':
        self.bcc.append(bcc_recipient)
        return self
    
    

    def build(self) -> EmailNotification:
        # se ensambla el objeto
        
        full_body = "\n\n".join(self.body_parts)
        
        return EmailNotification(
            recipient=self.recipient,
            subject=self.subject,
            body=full_body,
            priority=self.priority,
            attachments=self.attachments,
            cc=self.cc,
            bcc=self.bcc
        )
    
# Ejemplo de uso:
builder = EmailBuilder()
email = (builder
            .set_recipient("emilio@hotmail.com")
            .set_subject("Reunión Importante")
            .set_priority("high")
            .add_body_part("Hola Emilio,")
            .add_body_part("Te recuerdo que tenemos una reunión importante mañana a las 10 AM.")
            .add_body_part("Por favor, confirma tu asistencia.")
            .add_attachment("agenda.pdf")
            .build()
            )