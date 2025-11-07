import smtplib
from email.mime.text import MIMEText

email_address = ""
email_password = ""
to_email = "ddimitrov@elsys-bg.org"

body = (
    "Здравей!\n\n"
    "Имаме нещо ново, което прави всичко по-интуитивно и удобно.\n"
    "Без излишни стъпки, без усложнения — просто върши работа.\n\n"
    "Ако ти е интересно, пиши ми да ти разкажа повече.\n\n"
    "С най-добри пожелания,\n"
    "Михаил Несторов"
)

message = MIMEText(body)
message["From"] = email_address
message["To"] = to_email
message["Subject"] = "Python Email"

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(email_address, email_password)
    server.send_message(message)

print("Email sent successfully.")
