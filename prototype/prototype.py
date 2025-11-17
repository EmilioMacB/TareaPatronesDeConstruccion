from notifications import Notification
from copy import deepcopy


# en el monolito tenemos los metodos de create pero hacen basicamente lo mismo, si le queremos cambiar algo, tenemos
# que cambiar el codigo original y con prototype podemos clonar en vez de crear desde cero

class NotificationPrototype:

    def clone(self) -> Notification:
        return deepcopy(self)
    
class EmailNotificationPrototype(NotificationPrototype):
    def __init__(self, recipient="", subject="Sin Asunto", body="", attachments=None, cc=None, bcc=None, priority="normal"):
        self.recipient = recipient
        self.subject = subject
        self.body = body
        self.attachments = attachments if attachments else []
        self.cc = cc if cc else []
        self.bcc = bcc if bcc else []
        self.priority = priority

    

class MarketingEmailPrototype(EmailNotificationPrototype):
    def __init__(self):
        super().__init__()
        self.subject = '🎉 ¡Oferta Especial para ti!'
        self.priority = 'normal'
        self.attachments = ['offer_banner.jpg']
        self.cc = []
        self.bcc = ['marketing@empresa.com']
        self.body = '''
        Hola {name},

        Tenemos una oferta exclusiva solo para ti.
        Aprovecha un 50% de descuento en todos nuestros productos.

        ¡No dejes pasar esta oportunidad!
            
        Saludos,
        Equipo de Marketing
        '''


class WelcomeEmailPrototype(EmailNotificationPrototype):
    def __init__(self):
        super().__init__()
        self.subject = '¡Bienvenido a nuestra plataforma!'
        self.priority = 'high'
        self.attachments = ['welcome_guide.pdf']
        self.cc = []
        self.bcc = ['onboarding@empresa.com']
        self.body = '''
        Hola {name},

        ¡Bienvenido a nuestra plataforma!
        Estamos emocionados de tenerte con nosotros.
            
        Para comenzar, te recomendamos:
        1. Completa tu perfil
        2. Explora nuestras funcionalidades
        3. Únete a nuestra comunidad

        Saludos,
        Equipo de Onboarding
        '''


