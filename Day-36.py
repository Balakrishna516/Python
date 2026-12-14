'''
Inheritance ----> it is one of the key Features Of OOP . IT allows the Properties of
Acqustion from one class to another Class base Class (Parent Class) and Derived class (Child Class)...
Properties (attributes and methods)

Inheritance Promotes ---> CODE Resuability,Maintainbility , Better Organization...

Syntax:
Class Baseclass:
       ............
       statements(s).....
       ............
Class DerivedClass(BaseClass):
      .........
      Statements(s).....


#Scenario of the user name Updating in the portal....

class Users: #base class
    """User details"""
    def __init__(self,fname,lname):
        self.fname = fname
        self.lname = lname
    def full_name(self):
        return self.fname + self.lname
user1=Users("BALU","BK")
print(user1.full_name())
print(user1.__dict__)

class UpdateUsers(Users): #derived class
    #pass
    def update_name(self):
        return self.fname.title().strip()+" "+self.lname.title().strip()
    
user2 = UpdateUsers("BALU","GAMER")
print(user2.full_name()) #BASE CLASS METHOD
#print(dir(user2))
print(user2.update_name()) #CHILD CLASS METHOD

#SINGLE INHERITANCE ----> IT Occurs when one Child Class Inherits
#The properties from one parent class ---> Fingerprint

class parent:
      pass
child Child(parent):
      pass
'''

#Banking Scenario
'''
class RBI:
    """Parent Class with Major Cash Holding"""
    available_cash = 10000000 # Class attribute
    @classmethod
    def rbi_cash(cls):
        print(f"RBI has {cls.available_cash}")
class SBI(RBI):
    pass
class HDFC(RBI):
    hdfc_cash = 5000000
    @classmethod
    def hd_cash(cls):
        print(f"HDFC Cash is {cls.hdfc_cash}")
        print(f"Total Cash is {cls.hdfc_cash + cls.available_cash}")
#sbi_accnt = SBI()
#print(dir(sbi_accnt))
#print(sbi_accnt.available_cash)
#sbi_accnt.rbi_cash()
        
hdfc = HDFC()
hdfc.hd_cash()
hdfc.rbi_cash()
'''
#EX:
'''
class RBI:
    """Parent Class with Major Cash Holding"""
    cash = 10000000 # Class attribute
    @classmethod
    def rbi_cash(cls):
        print(f"RBI has {cls.cash}")
class SBI(RBI):
    pass
class HDFC(RBI):
    cash = 5000000
    @classmethod
    def hd_cash(cls):
        print(f"HDFC Cash is {cls.cash}")
        print(f"Total Cash is {cls.cash + RBI.cash}")
#sbi_accnt = SBI()
#print(dir(sbi_accnt))
#print(sbi_accnt.available_cash)
#sbi_accnt.rbi_cash()
        
hdfc = HDFC()
hdfc.hd_cash()
hdfc.rbi_cash()       
'''

#Now Let us Implement the same Using Constructor
#KID ------> Father Scenario
'''
class Father:
    """Father Class will have some Property Value"""
    def __init__(self):
        self.property = 5000000
    def father_property(self):
        print(f"father Property is {self.property}")
class Kid(Father):
    pass
k=Kid()
print(k.property)
k.father_property()
'''
#NOW we Extended SAME EXAMPLE
'''
class Father:
    """Father Class will have some Property Value"""
    def __init__(self):
        self.property = 5000000
    def father_property(self):
        print(f"father Property is {self.property}")
class Kid(Father):
    def __init__(self):
        self.property =100000
    def kid_property(self):
        print(f"kid own property is {self.property}")
        print(f"kid final property is {self.property + self.property}")
        #print(f"kid final property is {self.property + Father.property}")
k=Kid()
k.kid_property()
k.father_property() #Constructor Overriding is happening

In the above  Case Parent Class Constructor is overridden so now we have the usage of
super()---->CONSTRUCTOR Overriding
--->super().__init__() ---> calls superclass Constructor
---->super().__init__(args) --->calls superclass Constructor with args
-----> super().method() --->calls superclass Method...
'''
'''
class Father:
    """Father Class will have some Property Value"""
    def __init__(self):
        self.property1 = 5000000
    def father_property(self):
        print(f"father Property is {self.property1}")
class Kid(Father):
    def __init__(self):
        super().__init__() #CALLING Superclass Constructor
        self.property =100000
    def kid_property(self):
         print(f"kid own property is {self.property}")
         print(f"kid final property is {self.property + self.property1}")
k=Kid()
k.kid_property()
k.father_property()
'''
#Calling Superclass Constructor With Arguments
'''
class Father:
    """Father Class will have some Property Value"""
    def __init__(self,fproperty):
        self.fproperty = fproperty
    def father_property(self):
        print(f"father Property is {self.fproperty}")
class Kid(Father):
    def __init__(self,kproperty,fproperty):
        self.kproperty =kproperty
        super().__init__(fproperty) #Calling Superclass Consttructor With attributes
    def kid_property(self):
         print(f"kid own property is {self.kproperty}")
         print(f"kid final property is {self.kproperty + self.fproperty}")
data = Kid(500000,1000000)
data.kid_property()
data.father_property()


#Now Let us understand ----> Method Overriding ----> What if parent Class And CHILD has Same Instance Method names,
#Now it overRides So it Avoid #we can either Change the method name or use Super().method()

#Area Calculation Scenarios

class Square:
    """Square Area Calculation with Constructor and the method Overriding"""
    def __init__(self,x):
        self.x =x #Instance attributes
        #instance Method
    def sarea(self):
        print(f"Area of Square is {self.x * self.x}")
class Rectangle(Square):
    """Rectangle is childclass"""
    def __init__(self,x,y):
        super().__init__(x) #Calling SuperClass Constructor
        self.y=y
    def rarea(self):
        print(f"Area of the Rectangle is {self.x * self.y}")
cal = Rectangle(7,5)
print(dir(cal))
cal.rarea()
cal.sarea()
'''

#Now in above Case make Method names as Same....
'''
class Square:
    """Square Area Calculation with Constructor and the method Overriding"""
    def __init__(self,x):
        self.x =x #Instance attributes
        #instance Method
    def area(self):
        print(f"Area of Square is {self.x * self.x}")
class Rectangle(Square):
    """Rectangle is childclass"""
    def __init__(self,x,y):
        super().__init__(x) #Calling SuperClass Constructor
        self.y=y
    def area(self):
        #super().area() #CAlling SuperClass Method
        print(f"Area of the Rectangle is {self.x * self.y}")
        super().area()

#f= Rectangle(7,8)
#print(dir(cal))
#f.area()
x,y = map(float,input("enter the values:").split(","))
result = Rectangle(x,y)
result.area()
'''

#Multiple Inheritance ---> One Child Class Acquiring Propertied From Multiple parent Classes....
'''
Class BaseClass1:
        pass
Class BaseClass2:
        pass
Class BaseClass3(BaseClass1,BaseClass2):
       pass
'''

#Whatsapp Scenario:
'''
class Users:
    """users with simple Feature"""
    def send_message(self):
        print("Sending Message")

class Notifications:
    """USers sending NOtifications"""
    def notification(self):
        print("Notification SENT")
class PremiumUsers(Users,Notifications):
    """premium user"""
    def Premium(self):
        print("Accessing Premium Features")
u1 = PremiumUsers()
u1.send_message()
u1.notification()
u1.Premium()
'''

#OUTPUT:
'''
Sending Message
Notification SENT
Accessing Premium Features
'''
#MultiLevel ---> One Class Acquires Properties From ANother Class in Level by Level
'''
class Grandparent:
         pass
class parent(Grandparent):
         pass
class Child(Parent):
        pass
'''
class Users:
    def make_calls(self):
        print("Making Viedo calls")
class BusinessUsers(Users):
    def create_catalog(self):
        print("Display Catalog")
class VerifiedBusinessUsers (BusinessUsers):
    def verification_badge(self):
        print("Blue Ticket Verified")
user1 = VerifiedBusinessUsers()
user1.make_calls()
user1.create_catalog()
user1.verification_badge()
user2 = BusinessUsers()
user2.create_catalog()
user2.make_calls()

