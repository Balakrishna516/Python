'''
NOW we will be using python email package library to add subject and  to address in the mail...
'''
import smtplib
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
#give from address,to address,subject
From ="balakrishnauddandam@gmail.com"
To = "tejvardhanpolavarapu05@gmail.com"
Subject="Invitation for marriage"
msg=MIMEMultipart()
print(msg)
msg['From']=From
msg['To'] = To
msg['Subject'] = Subject
body ="hope u are looking at girls and having fun with girls"
msg.attach(MIMEText(body))
#entire message to string Format
text =msg.as_string()
#same as previous SMTP usage
server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(From,"hefa jkjz inhl avaz")
server.sendmail(From,To,text)
print("MAIL SENT")
server.quit()
