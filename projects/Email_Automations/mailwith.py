'''
NOW we will be using python email package library to add subject and  to address in the mail...
'''
import smtplib
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
#give from address,to address,subject
From ="balakrishnauddandam@gmail.com"
To = "ratnaladeepak66@gmail.com"
Subject="Invitation for marriage"
app_password="hefa jkjz inhl avaz"
body="come to the cabin"
msg=MIMEMultipart()
#print(msg)
msg['From']=From
msg['To'] = To
msg['Subject'] = Subject

#now we need to attach a file
attach ="mail_with_subject.py"
msg.attach(MIMEText(body))

#NOW we need to get the file header
part=MIMEBase("application","octer-stream")

#print(part)
part.set_payload(open(attach,'rb').read())

#Once we set the payload we need to encode the data...
encoders.encode_base64(part)
part.add_header("Content-Disposition",'attachment;filename="%s" ' %(os.path.basename(attach)))
#entire message to string Format
text =msg.as_string()
#same as previous SMTP usage
server=smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(From,app_password)
server.sendmail(From,To,text)
print("MAIL SENT")
server.quit()
