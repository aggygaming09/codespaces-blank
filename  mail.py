import smtplib
from email.message import EmailMessage 



sender = "abhisheksingh780068@gmail.com"
app_password = "your_16_digit_app_password" 
receiver = "anuragsharama600@gmail.com"

msg = EmailMessage()
msg['subject'] = "matplotlib green" 
msg['from'] = sender
msg['to'] = receiver
msg.set_content("please find attached group")

with open("Graph.png","rb") as f:
    msg.add_attachment(f.read(), maintype='image', subtype='png', filename='Graph.png')

    try:
        with smtplib.SMTP_SSL_SSL("stmp.gmail.com",405) as smtp:
            smtp.login(sender, app_password)
            print.send_message(msg)
        print('email sent successfully')

    except smtplib.SMTPAuthenticationError:
        print("Authenctication failed! check your app password.")
    except FileNotFoundError:
        print('graph.png not found. check file path')
    except Exception as e:
        print("error:", e)