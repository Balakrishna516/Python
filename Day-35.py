'''
Encapsulation --> It is one of the key features of OOP --> It actually bundles
the attributes(data) and methods(functions) into a whole single unit(class).
It helps to maintain data integrity,privacy,maintainability,security..where it
restricts the direct external account to prevent modifications

Types of Attributes:
Public --> can be accessible anywhere inside and outside the class
Protected --> we wanted to make it for internal use and can be accessible outside the class
Private ----> hidden cannot be accessed directly

For usage of above attributes we use underscore  notation...
'''
#Usage  of the Public Attributes
'''
class Users:
    """Public Attributes Usage"""
    def __init__(self,name):
        self.name = name #Public attribute
    def display(self):
        return f"{self.name} is a student of PFS-VSP-007 batch"

user1 =Users("Balu")
print(user1.display())
user2 =Users("Vijay")
print(user2.display())
print(user2.name)
user2.name ="Rikka Vijay  Reddy" #here we are Modifying the attribute
print(user2.display())
user1.age=24 #here age is used in runtime
print(user1.age)
user2.place="vizag"
print(user2.place)
print(user1.__dict__)
print(user2.__dict__)
'''
#output:
'''
Balu is a student of PFS-VSP-007 batch
Vijay is a student of PFS-VSP-007 batch
Vijay
Rikka Vijay  Reddy is a student of PFS-VSP-007 batch
24
vizag
{'name': 'Balu', 'age': 24}
{'name': 'Rikka Vijay  Reddy', 'place': 'vizag'}
'''
#EX:
'''
class Users:
    """Public Attributes Usage"""
    def __init__(self,name):
        self.name = "kaushik"  #Public attribute
    def display(self):
        return f"{self.name} is a student of PFS-VSP-007 batch"
st1   = Users("Vijay")
print(st1.display())
print(st1.name)
st2 =Users("Deepak")
print(st2.display())
st2.name="Deepak"
print(st2.display())
'''

#OutPUT:
'''
kaushik is a student of PFS-VSP-007 batch
kaushik
kaushik is a student of PFS-VSP-007 batch
Deepak is a student of PFS-VSP-007 batch
'''

#Usage of protected attributes ---> we use Single Leading Underscore
#It is  just signaled or intended only for internal USe with in Class
#And its SUbclass...
'''
class Users:
    """Users Calss with Protected Attributes"""
    def __init__(self,name,_otp):
        self.name=name
        self._otp=_otp #Protected attribute
    #Instance Method
    def  display(self):
        print(f"{self.name} is in PFS-vsp-007 batch and is lazy sometimes")
        print(f"otp to get access is  {self._otp}")

user1=Users("balu",12345)
print(user1.name,user1._otp)
user1.display()
 #we can also MOdify The Protected Attributes
user1._otp=35123
user1.display()
user1._otp=78906
user1.display()
'''
#OUTPUT:
'''
balu 12345
balu is in PFS-vsp-007 batch and is lazy sometimes
otp to get access is  12345
balu is in PFS-vsp-007 batch and is lazy sometimes
otp to get access is  35123
'''

#Private Attributes --->We use Special Notation as doubleLeading UnderScore
#Such as __Password  ---> Accessible Only inside the Class and Cannot Be
#Directly modified
'''
class CodegnanPortal:
    """Codegnan Portal With Users data"""
    def __init__(self,username,_otp,__password):
        self.user =username #Public Attribute
        self._otp=_otp #Protected Attribute
        self.__password = __password #Private Attributes
        #To access student Details
    def display(self):
        print(f"Student Username is {self.user}")
        print(f"Student has  Received OTP as {self._otp}")
u1 = CodegnanPortal("Kaushik",2415,"Kaushikvijay")
#print(u1.user,u1._otp,u1.__password) #AttribueError as Password is Private
print(u1.__dict__)
print(u1._CodegnanPortal__password)  #HERE password can be called using
#NameMangling ---> Here it is stored with Classname as SpecialCase....
u1.display()
'''
#OUTPUT:
'''
{'user': 'Kaushik', '_otp': 2415, '_CodegnanPortal__password': 'Kaushikvijay'}
Kaushikvijay
Student Username is Kaushik
Student has  Received OTP as 2415
'''
#In above case we prefer NameMangling but the right way usage of
#Accessors and Modifiers in Python (getter() and setter() methods)

class CodegnanPortal:
    """Codegnan Portal With Users data"""
    def __init__(self,username,_otp,__password):
        self.user =username #Public Attribute
        self._otp=_otp #Protected Attribute
        self.__password = __password #Private Attribute
    #Usage of getter() Method
    def get_password(self):
        #return "******"
        return self.__password
    #to modify the private Attribute we use Setter() Method
    def set_password(self,new_password):
        if len(new_password) <=6:
            print("password Criteria not matched,enter more than 6 Characters")
        else:
            self._password =new_password
            print("now Password is updated")
u1 = CodegnanPortal("bala",1423,"jaibalaya")
print(u1.get_password())
u1.set_password("bhoom")
print(u1.get_password())
u1.set_password("BALU@2003")
print(u1.get_password())
print(u1.__dict__)

            
