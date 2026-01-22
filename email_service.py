import smtplib
from email.message import EmailMessage
from config import EMAIL, PASSWORD

def send_email(to):
    """Envoie un email de bienvenue"""
    msg = EmailMessage()
    msg["Subject"] = "Bienvenue sur Polytech_Website"
    msg["From"] = EMAIL
    msg["To"] = to
    msg.set_content("Votre inscription est réussie. Bienvenue sur Polytech_Website.")

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL, PASSWORD)
            server.send_message(msg)
        return True
    except Exception as e:
        print(f"Erreur lors de l'envoi de l'email: {e}")
        return False
