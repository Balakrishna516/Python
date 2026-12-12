'''
Email Automation using Python ---. Set up  Gmail App password (2-step verification on)
----> WE create a project specific Password

we will be using SMTP Library (Simple Mail Transfer Protocol)
'''

import smtplib
#Now we need to connect to the server --->Gmail
server = smtplib.SMTP("smtp.gmail.com",587)
print(server)
#Start the connection
server.starttls()
#give your login credentials
server.login("balakrishnauddandam@gmail.com","hefa jkjz inhl avaz")
print("success")
#give your desired message
message = "team tiger all set play the game"
server.sendmail("balakrishnauddandam@gmail.com","vijayrikka0@gmail.com",message)
server.close()
print("Mail sent")
