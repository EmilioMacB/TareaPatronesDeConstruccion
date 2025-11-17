"""
Sistema de Notificaciones Empresariales - SIN PATRONES DE DISEÑO
Problema: Código difícil de mantener, extender y con mucha duplicación
"""

class NotificationSystem:   # patron builder
    def __init__(self):
        self.notifications = []
    
    def create_email_notification(self, recipient, subject, body, priority="normal"):
        """Crear notificación por email"""
        notification = {
            'type': 'email',
            'recipient': recipient,
            'subject': subject,
            'body': body,
            'priority': priority,
            'attachments': [],
            'cc': [],
            'bcc': []
        }
        
        # Lógica específica de email
        if priority == "high":
            notification['subject'] = f"[URGENTE] {subject}"
        
        self.notifications.append(notification)
        return notification
    
    def create_sms_notification(self, phone, message, priority="normal"):
        """Crear notificación por SMS"""
        notification = {
            'type': 'sms',
            'phone': phone,
            'message': message[:160],  # Límite SMS
            'priority': priority
        }
        
        # Lógica específica de SMS
        if priority == "high":
            notification['message'] = f"URGENTE: {message[:150]}"
        
        self.notifications.append(notification)
        return notification
    
    def create_push_notification(self, user_id, title, message, priority="normal"):
        """Crear notificación push"""
        notification = {
            'type': 'push',
            'user_id': user_id,
            'title': title,
            'message': message,
            'priority': priority,
            'icon': 'default_icon.png',
            'sound': 'default_sound.mp3'
        }
        
        # Lógica específica de push
        if priority == "high":
            notification['sound'] = 'urgent_sound.mp3'
            notification['title'] = f"⚠️ {title}"
        
        self.notifications.append(notification)
        return notification
    
    def create_complex_email(self, recipient, subject, intro, main_content, 
                            conclusion, attachments=None, cc=None):
        """Crear email complejo paso a paso"""
        body = f"{intro}\n\n{main_content}\n\n{conclusion}"
        
        notification = {
            'type': 'email',
            'recipient': recipient,
            'subject': subject,
            'body': body,
            'priority': 'normal',
            'attachments': attachments if attachments else [],
            'cc': cc if cc else [],
            'bcc': []
        }
        
        self.notifications.append(notification)
        return notification
    
    def create_marketing_email_campaign(self, recipients_list):
        """Crear campaña de emails de marketing"""
        notifications = []
        
        # Plantilla de marketing (duplicada en el código)
        template = {
            'subject': '🎉 ¡Oferta Especial para ti!',
            'body': '''
            Hola {name},
            
            Tenemos una oferta exclusiva solo para ti.
            Aprovecha un 50% de descuento en todos nuestros productos.
            
            ¡No dejes pasar esta oportunidad!
            
            Saludos,
            Equipo de Marketing
            ''',
            'priority': 'normal',
            'attachments': ['offer_banner.jpg'],
            'cc': [],
            'bcc': ['marketing@empresa.com']
        }
        
        for recipient in recipients_list:
            # Crear copia manual de la plantilla para cada destinatario
            notification = {
                'type': 'email',
                'recipient': recipient['email'],
                'subject': template['subject'],
                'body': template['body'].format(name=recipient['name']),
                'priority': template['priority'],
                'attachments': template['attachments'].copy(),
                'cc': template['cc'].copy(),
                'bcc': template['bcc'].copy()
            }
            notifications.append(notification)
        
        self.notifications.extend(notifications)
        return notifications
    
    def create_welcome_email(self, recipient, name):
        """Crear email de bienvenida (otra plantilla duplicada)"""
        template = {
            'subject': '¡Bienvenido a nuestra plataforma!',
            'body': f'''
            Hola {name},
            
            ¡Bienvenido a nuestra plataforma!
            Estamos emocionados de tenerte con nosotros.
            
            Para comenzar, te recomendamos:
            1. Completa tu perfil
            2. Explora nuestras funcionalidades
            3. Únete a nuestra comunidad
            
            Saludos,
            Equipo de Onboarding
            ''',
            'priority': 'high',
            'attachments': ['welcome_guide.pdf'],
            'cc': [],
            'bcc': ['onboarding@empresa.com']
        }
        
        notification = {
            'type': 'email',
            'recipient': recipient,
            'subject': template['subject'],
            'body': template['body'],
            'priority': template['priority'],
            'attachments': template['attachments'].copy(),
            'cc': template['cc'].copy(),
            'bcc': template['bcc'].copy()
        }
        
        self.notifications.append(notification)
        return notification
    
    def send_notification(self, notification):
        """Enviar notificación"""
        print(f"\n{'='*50}")
        print(f"Enviando notificación tipo: {notification['type']}")
        
        if notification['type'] == 'email':
            print(f"Para: {notification['recipient']}")
            print(f"Asunto: {notification['subject']}")
            print(f"Cuerpo: {notification['body'][:100]}...")
            if notification['attachments']:
                print(f"Adjuntos: {notification['attachments']}")
        
        elif notification['type'] == 'sms':
            print(f"Teléfono: {notification['phone']}")
            print(f"Mensaje: {notification['message']}")
        
        elif notification['type'] == 'push':
            print(f"Usuario: {notification['user_id']}")
            print(f"Título: {notification['title']}")
            print(f"Mensaje: {notification['message']}")
        
        print(f"Prioridad: {notification['priority']}")
        print(f"{'='*50}\n")


# PROBLEMAS DE ESTE CÓDIGO:
# 1. Código duplicado en cada método de creación
# 2. Difícil de extender con nuevos tipos de notificaciones
# 3. Plantillas duplicadas en múltiples lugares
# 4. No hay manera elegante de crear variantes (iOS vs Android push, etc.)
# 5. La construcción de mensajes complejos es difícil de seguir
# 6. No se pueden clonar fácilmente plantillas predefinidas


def main():
    """Demostración del sistema sin patrones"""
    system = NotificationSystem()
    
    # Crear diferentes tipos de notificaciones
    print("CREANDO NOTIFICACIONES SIN PATRONES DE DISEÑO\n")
    
    # Email simple
    email = system.create_email_notification(
        recipient="usuario@ejemplo.com",
        subject="Reunión importante",
        body="Recordatorio de reunión mañana a las 10am",
        priority="high"
    )
    system.send_notification(email)
    
    # SMS
    sms = system.create_sms_notification(
        phone="+52123456789",
        message="Tu código de verificación es: 123456",
        priority="high"
    )
    system.send_notification(sms)
    
    # Push notification
    push = system.create_push_notification(
        user_id="user_123",
        title="Nueva actualización",
        message="Hay nuevas características disponibles",
        priority="normal"
    )
    system.send_notification(push)
    
    # Email complejo
    complex_email = system.create_complex_email(
        recipient="cliente@ejemplo.com",
        subject="Reporte Mensual",
        intro="Estimado cliente,",
        main_content="Adjunto encontrará el reporte mensual de actividades.",
        conclusion="Quedamos atentos a cualquier duda.",
        attachments=["reporte_mensual.pdf"]
    )
    system.send_notification(complex_email)
    
    # Campaña de marketing (usando plantilla duplicada)
    recipients = [
        {'email': 'cliente1@ejemplo.com', 'name': 'Juan'},
        {'email': 'cliente2@ejemplo.com', 'name': 'María'}
    ]
    campaign = system.create_marketing_email_campaign(recipients)
    for notif in campaign:
        system.send_notification(notif)
    
    # Email de bienvenida (otra plantilla duplicada)
    welcome = system.create_welcome_email("nuevo@ejemplo.com", "Carlos")
    system.send_notification(welcome)


if __name__ == "__main__":
    main()