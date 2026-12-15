'''
Polymorphism ---> Poly means many, Morph ---> Forms

Method OverLoading, Method Overriding, Operator OverLoading...
'''

#HotStar --> Free User, Premium User, VIP USer
'''
class Hotstar:
    """BAsic Example to understand Polymorphism"""
    def Watch(self):
        print(f"welcome to Hotstar Home page .... Content Loading")
    def watch(self,movie):
        self.movie = movie
        print(f"loaded Hotstar and watching {self.movie}")
user = Hotstar()
#user.watch("Loki")
'''

#NOw we Extended above method Overloading case with default Arguments
'''
class Hotstar:
    """MOl with default arguments"""
    def watch(self,movie=None):
        self.movie = movie
        if self.movie == None:
            print(f"welcome to the Hostar HOme page......content is loading")
        else:
            print(f"watching {self.movie}")
user1 = Hotstar()
user1.watch()
user1.watch("loki")
'''
#Method Overloading with Variable Length Arguments Usage
'''
class Hotstar:
    """MOL with * args Usage"""
    def add_to_watchlist(self,*movies):
        print(f"Movies added...")
        for movie in movies:
            print(f"user watching {movie}")
user = Hotstar()
user.add_to_watchlist("LEO","VIKRAM")
'''
#Method Overloading with type of  Arguments Usage
'''
class Hotstar:
    """Checking the type of the arguments usage"""
    def movies_list(self,content):
        if isinstance(content,str):
            print(f"watching{content}")
        elif isinstance (content,list):
            print(f"movies added")
            for movie in content:
                print(movie)

u1 = Hotstar()
u1.movies_list("vikram")
data =["leo","billa","raajasaab"]
u1.movies_list(data)
'''
# above Cases ---> Method Overloading (Compile time Polymorphism)
#method Overriding --> Inheritance Case ( As when Child class and PArent Class Posses the same method Name where we
#only want the Behaviour Change for the both parent and the child Classes)

#Different Subcription Plans In Hotstar...
'''
class Free_User:
    """Method Overriding with the Hoststar Scenario of the different Subscription Plan"""
    def watch(self):
        print(f"watching Free Content With the Advertisements")

class VIP_User(Free_User):
    def watch(self):
        print(f"watching Premium content Without Advertisements")

class Premimum_User(Free_User):
    def watch(self):
        print(f"watching live Content and Premium movies")

u1 = Free_User()
#u1.watch()
u2 = VIP_User()
#u2.watch()
u3 = Premimum_User()
u3.watch()
'''

#Different Objects with same Method Exhibiting Differnt Behaviour
#If you want to access parent Class method also instead of overriding
#Super()
'''
class Free_User:
    """Method Overriding with the Hoststar Scenario of the different Subscription Plan"""
    def watch(self):
        print(f"watching Free Content With the Advertisements")

class VIP_User(Free_User):
    def watch(self):
        super().watch()
        print(f"watching Premium content Without Advertisements")

class Premium_User(Free_User):
    def watch(self):
        super().watch()
        print(f"watching live Content and Premium movies")

u1 = Free_User()
#u1.watch()
u2 = VIP_User()
#u2.watch()
u3 = Premium_User()
u3.watch()
'''

#If YOU Can Transform the ABove hierarchial to Multilevel
#Premium user get all Access..

#Operator OverLoading ---> +,-,*,/
#Magic Methods  / Dunder Methods
'''
a=15 ; b=25
print(a+b)
print(a.__add__(35))
print("Codegnan"+"python")
print("codegnan".__add__("python"))

a="Codegnan is in Vizag"
print(a)
print(a.__str__())  #IT just returns same as above Output

a=[1,2,3,4];b = [3,4,5]
print(a+b) #merging
print(a.__add__(b))
'''
class WatchHistory:
     """watch Hsitory"""
     def __init__(self,hours):
         self.hours=hours
     def __add__(self,other):
        return self.hours + other.hours
     def  new(self):
        return f"watching content for {self.hours} hours"
#u1 = WatchHistory(100)
#u2 = WatchHistory(50)
#print(u1+u2)
#print(u1.hours +u2.hours)
u1 = WatchHistory(100)
u2 = WatchHistory(50)
print(u1+u2)
print(u1.new(),u2.new())
