import smtplib
import os
from email.message import EmailMessage
from dotenv import load_dotenv

# Cargar las variables de entorno desde el archivo .env
load_dotenv()


def send_email(
    subject="Reporte de ventas",
    body="Adjunto encontrarás el reporte de ventas y la gráfica generada.",
    attachments=None,
):
    """
    Envía un correo electrónico con archivos adjuntos.

    Args:
        subject (str): Asunto del correo.
        body (str): Cuerpo del correo en texto plano.
        attachments (list, optional): Lista de rutas a los archivos que se adjuntarán.
    """
    # Obtener credenciales desde las variables de entorno
    remitente = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")

    if not remitente or not password:
        print("❌ Error: No se encontraron las credenciales en el archivo .env")
        return

    # Configurar el mensaje del correo
    msg = EmailMessage()
    msg["subject"] = subject
    msg["From"] = remitente
    msg["To"] = remitente  # Se envía a sí mismo como reporte
    msg.set_content(body)

    # Adjuntar archivos si se proporcionan
    if attachments:
        for ruta in attachments:
            try:
                with open(ruta, "rb") as archivo:
                    content = archivo.read()
                    name = os.path.basename(ruta)

                    # Añadir el archivo como adjunto
                    msg.add_attachment(
                        content,
                        maintype="application",
                        subtype="octet-stream",
                        filename=name,
                    )
            except Exception as e:
                print(f"❌ Error: no se pudo adjuntar {ruta}: {e}")

    # Conectar al servidor SMTP de Gmail y enviar
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
            servidor.login(remitente, password)
            servidor.send_message(msg)

        print("📨 Correo enviado correctamente")

    except Exception as r:
        print(f"❌ Error al enviar el correo: {r}")
