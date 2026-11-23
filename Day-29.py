'''
File Handling --->Open()

File and directory operations are essential to store the data...
Python Provides Build-in function--->open()
'''
'''
#Mode of operations -->"r","w","r+","w+"
#open(filename,mode) #default mode is "r"

file=open("new.txt","r")
#print(file)
#print(file.read()) #reads the entire Content

#output:
'''
'''
My name is Balakrishna 
I am from vizag
'''
'''
#print(file.readline()) ----->read a single line
#OUTPUT:
My name is Balakrishna

#print(file.readlines())

#OUTPUT:
['My name is Balakrishna \n', 'I am from vizag\n']

try:
    file = open('new.txt',"r")
    print(file)
    #print(file.read())  #reads the entire content
    #print(file.readline())  #reads a single line
    print(file.readlines()) #read all lines into a list
except Exception as e:
    print(e)
'''
'''
f=open('new.txt')
print(f.read())
f.close()
'''

#Best practice is we will use with statement
'''
with open('new.txt','r')as file:
    print(file)
    print(file.read())
'''
#writing to a File
'''
#'w' mode will create a new file if not existing,else if already existing it will override the content
g=open('new.txt','w')
print(g)
g.write("balu")
g.close()

h=open("today.txt","w")
h.write("my name is balu")
h.write("\n i am from etikoppaka")
logs=['\nbalu','\nFirst ID','\tbala']
#h.write(logs) #it needs only text
h.writelines(logs)#write lines(iterable)--->writes an iterable of strings(such as list or tuple)
h.close()
print("done")
'''
'''
subjects=["python","\nmysql","\n softskills"]
with open("qwerty.txt","w") as file:
    file.writelines(subjects)
    #print(file.read()) #io.UnsupportedOperation: not readable ERROR

'''
#When we use with block,we need not use close()

'''
#Appending to a file---> if file is already existing no change u can add the
#content, if not new File will be created
with open('today.txt','a') as file:
    file.write("\n students need to attend the AI MOCK interviews")
    file.writelines(["\balu","\t deepak","\t vinay","\n always cahjtting"])
    #print(file.read())
'''
#USECASE: Logging System
'''
def log_activity(activity):
    """user logs to be stored"""
    try:
        with open('log.txt','a') as log_file:
            log_file.write(activity+'\n')
            log_file.read() #it will get into except block
    except Exception as e:
        print("error is",e)
    finally:
        print("file handling is important")
log_activity("balu logged in a AI mock interview..")
log_activity("balu is testing  micro and camera...")
log_activity("balu is started his AI mock interview")
log_activity("balu is writing the code")
log_activity("balu is finished and report created")
'''
#r+ ---> read and write ----> is preserves the exisiting content(data),
#NEW writes overwrite the characters from the start of the cursor....
'''
with open("balu.txt","r+") as file:
    file.write("Testing phase")
    print(file.rea())
'''
#OUTPUT:[Errno 2] No such file or directory: 'balu.txt'
'''

with open('log.txt','r+') as log_file:
    print(log_file.read())
    log_file.write("end of the class")
'''
#NOW i will perform write first then read later
'''
with open('log.txt','r+')as log_file:
    log_file.write("pfs-vsp-007")
    print(log_file.read())
'''
#in the above case we are performing write first content is overwritten
#from the start of the cursour and when u read it rmng content will be shown
#Use Case: MODIFYING or Updating parts of an existing file




