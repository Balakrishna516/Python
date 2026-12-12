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
