'''
Regular Expressions --> A regular Expressions (RegEx) is a sequence of characters that defines a search pattern
It is used to search, find , match , extract , validate and replace text efficientlt....

Python provides a built - in  module --> re --> we development , data validation , data cleaning and text processing...

#\w --> any word character (letters,underscore,digits) [a-zA-Z0-9]
#\d --> any digits [0-9]
#\W --> any non word character (spaces,symbols) --> [^a-zA-z0-9]
#\D --> any non digit --> [^0-9]
#\s --> any white space characters --> [\t\n\r]
import re

text = "Order ID : 4321"
result = re.search(r'\d+',text)
res = re.search(r'\w+',text)
print(res)
print(res.group())
print(result)
print(result.group()) #returns the grouped object
print(result.start()) #returns index of start of the substring 
print(result.end()) #returns the index of end of the substring

import re
a = '\n'
print(a)
print(len(a)) #A raw string tells python to treat backslashes (\) also a char
b = r'\n'
print(b)
print(len(b)) #Python treats \ and n as two characters

#regular expression functions --> re.match(),re.search(),re.findall(),re.fullmatch,re.sub(),re.split()
#re.match() --> It checks whether the pattern matches only at the begining of the string
#If the beginning matches -- it returns a match object
#import re

result = "Hello World"
g = re.match(r"Hello",result)
print(g)
if g:
    print("Match is found")
else:
    print("No Match")


#re.search() -->searches the entire string and returns only the first occurance of the pattern

text = "Codegnan is my favourite institute with legacy of 9 years with 3 branches with 101 centers"
#result = re.search(r"\d+",text)
#print(result)
#print(result.group())
#re.findall() --> returns all matching patterns as a list
h = re.findall(r"\d+",text)
#print(h)
#print(*h)

subject = "Python 3 Java 21 C++ 23 HTML 5 CSS 3"
#from the above case get all tech stack names
#stack = re.findall(r"\w+",subject)
stack = re.findall(r'[A-Za-z]+',subject)
print(*stack)
versions = re.findall(r'[0-9]+',subject)
print(*versions)

#re.finditer(),re.sub(),re.compile(),re.split()

#re.finditer()--> returns an iterator of match objects . Each match object contains info such as
#maatched text , starting index , ending index

#we will use it when we need both matched value and its position

text = "Python 45 Aptitude 50 FastAPI 45"
result = re.finditer(r"[A-Za-z]+",text)
print(result)
#print(*result)
for i in result:
    print(i.group(),i.start(),i.end())

#you have text as below get only special character from it

text = "Python@123#"
h = re.findall(r"\w+",text)
print(h)
k = re.findall(r"^\w+",text)
print(k)
I = re.findall(r"\W+",text) #it returns 
print(I)
'''
'''
import re
#res.sub() --->it will substitute the given matched pattern
#replaces the matched text--> replaces all the occurances

text = "Ilove cat and the cat is in the room,the cat is sleeping."
result = re.sub(r"cat","dog",text)
print(result)
g = re.sub(r"\s","$",text)#whereever we have space it will be replaced
print(g)
text = "Python 45days Codegnan9 years"
j = re.sub(r'\d+',"**",text)
print(j)

j = re.sub(r'\d',"**",text)
print(j)

k = re.sub(r'\w', '*', text)
print(k)

k = re.sub(r'\D', '*', text)
print(k)

k = re.sub(r'\W', '*', text)
print(k)


#re.fullmatch() ---> checks whether the entire string matches the given patterns
#---> mainly used in data validations such as Email Validation,Mobile Number,
#PAN Validation,Aadhar Validations
import re
result = re.fullmatch(r'\d{10}',"8064297713")
print(result)
print(result.group())

#Mobile Number validation ---->must start with 6,7,8,9
#Must contain only 10 digits
mobile = input("enter the mobile number:")
if re.fullmatch(r"^[6-9]\d{9}$",mobile):
    print("valid Mobile Number")
    with open("data.txt","w")as f:
        f.write(mobile)
else:
    print("Invalid Mobile NUmber")
'''

#Email ID Validation --->
#^ ----> beginning of the string
#[A-Za-z0-9._%+-]+----->username
#@-----> Mandatory Symbol
#[A-Za-z0-9.-]+Domain names
#\. --->Dot
#[A-Za-z]{2,} ----> Domain name extensions (.com,.in,.org etc.,)
#$---->End of the String
import re
'''
email =input("enter the email:")
if re.fullmatch(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$",email):
    print("valid email")
else:
    print("invalid email")
'''
#re.split(),re.compile()
#re.split() ---> splits a string whenever the given pattern matches
text="apple,banana;orange,grapes:kiwi"
result = re.split(r"[,:;]",text)
print(result)

#re.compile() ---> when the same pattern is used many times in a program

text="python 30 aptitude 20 sql 20 softskills 15 problemsolving 15"
pattern= re.compile(r"[A-Za-z]+")
print(pattern)
for i in pattern.findall(text):
    print(i)
for i in pattern.finditer(text):
    print(i.group(),i.start(),i.end())

#Tasks:
#Tasks:
#PAN VAlidation ---> Validate the input as PAN Number
#Aadhar Validation ---> Must contain 12 digits
#User name Validation ---> only alphabets,digits,underscore,no spaces,no symbol
    
