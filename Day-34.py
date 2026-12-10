'''
OOP ----> Object Oriented Programming it is a pardigm that will organizes Software Design around  objects arther than
functions and logic...
An Object is an entity which Consists of
----> Attributes(Data) --> Properties or characteristics of the Object
----->Methods (Behaviour): Functions or actions that object can Perform

OOP Focuses on creating reusable, scalable,Modular and Maintainable
COde....

Features of OOP ---> Encapsulation,Inheritance,Polymorphism and Abstraction....

Syntax:
class Class_Name:
      """DOC String"""
      attributes (variables)
      **********
      **********
      def fname(self):behaviour
            *******
            *******
obj=Class_Name()
'''
'''
#Wooden Chair ---> Chair as object,Class (blueprint which includes Complete Dimensions),
#Carpenter ---->User,Materials,Wood ---> Memory

#Ecommerce Platform --> Mobiles,Laptops---> Price,Features,Reviews
#we define Methods ----> Features(),Price(),Reviews()

#E-Commerce Products Class

class Product:
    """Product Class with attributes and Methods"""
    name="Laptop"
    price=65000
    quantity =3
#Methods(Functions)
    def display(self):
        print(f'product name is {self.name},price is {self.price} and \
                  Quantity is {self.quantity}')

#AN Object is an Instance of an Class
product1=Product()
print(product1)
print(product1.name,product1.price,product1.quantity)
product1.display()
product2=Product()
product2.display() #Result is same as we Have Taken Class Variables
#Modifying attributes
product2.name ="Iphone"
product2.price = 55000
product2.quantity =2
product2.display()
'''
class Product:
    """usage of class with Attributes"""
    platform="AMAZON" #Class attribute
    def store_products(self,name,price):
        self.name=name
        self.price=price
    def display_products (self):
        print(f"Product Name is {self.name}")
        print(f"Product Price is {self.price}")

Mobiles = Product()
print(dir(Mobiles))
print(Mobiles.platform)
Mobiles.store_products("Iphone",55000)
Mobiles.display_products()
Mobile2 = Product()
Mobile2.store_products("Nokia",10000)
Mobile2.display_products()
print(Mobiles.__dict__)
print(Mobile2.__dict__)

#Take Dynamic data from user
for i in range(5):
    name=input("Enter the product name:")
    price = float(input("enter the price:"))
    Mobiles=Product()
    Mobiles.store_products(name,price)
    Mobiles.display_products()
    print(Mobiles.__dict__)
                  
    
