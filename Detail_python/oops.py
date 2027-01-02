
# ============================================================
# TOPIC: OBJECT-ORIENTED PROGRAMMING (OOP)
# Concepts: Class, Object, Constructor, self, Attributes, Methods
# ============================================================


# ------------------------------------------------------------
# 1. CLASS
# ------------------------------------------------------------

# Class ek blueprint (design) hoti hai.
# Is blueprint ki help se hum multiple objects bana sakte hain.
#
# Example:
# ChaiOrder class ek design hai jo batayegi ki har chai order
# mein kaunsi information (type, size) hogi aur kya kaam (method)
# perform kiya ja sakta hai.

class ChaiOrder:


    # --------------------------------------------------------
    # 2. CONSTRUCTOR (__init__)
    # --------------------------------------------------------

    # __init__ ek special method hai jo automatically call hota
    # hai jab hum class ka naya object create karte hain.
    #
    # PURPOSE OF CONSTRUCTOR:
    # Object create karte waqt hi uski initial values assign karna.
    #
    # Agar constructor use nahi karte:
    # 1. Pehle object create karna padega.
    # 2. Uske baad attributes ko manually assign karna padega.
    #
    # With constructor:
    # order = ChaiOrder("Masala", 200)
    #
    # Without constructor:
    # order = ChaiOrder()
    # order.type = "Masala"
    # order.size = 200
    #
    # self:
    # self current object ko refer karta hai.
    # Jab order object create hota hai, self = order.
    # Jab order_two object create hota hai, self = order_two.
    #
    # type_ = Chai ka type (Masala, Ginger, etc.)
    # size  = Chai ka size (200ml, 220ml, etc.)

    def __init__(self, type_, size):

        # ----------------------------------------------------
        # 3. ATTRIBUTES
        # ----------------------------------------------------

        # Attribute ek variable hota hai jo object se belong karta hai.
        #
        # self.type = type_
        # Matlab current object ke type attribute mein type_ ki value
        # store kar do.
        #
        # self.size = size
        # Matlab current object ke size attribute mein size ki value
        # store kar do.
        #
        # IMPORTANT:
        # Har object ke apne separate attribute values hote hain.
        # Ek object ki values change karne se doosre object ki values
        # automatically change nahi hoti.

        self.type = type_
        self.size = size


    # --------------------------------------------------------
    # 4. METHOD
    # --------------------------------------------------------

    # Method ek function hota hai jo class ke andar define hota hai.
    #
    # Method ka purpose:
    # Object ke data par koi operation perform karna.
    #
    # Yahan summary() method chai order ki information return karega.
    #
    # self current object ko refer karta hai.
    #
    # order.summary() call karne par self = order.
    # order_two.summary() call karne par self = order_two.

    def summary(self):

        # f-string ki help se variables ko string ke andar use kar rahe hain.
        #
        # self.size = Current object ka size.
        # self.type = Current object ka chai type.
        #
        # return result ko caller ke paas wapas bhejta hai.
        # print() result ko screen par display karta hai.

        return f"{self.size}ml of {self.type} chai"


# ============================================================
# 5. CREATING OBJECTS
# ============================================================

# OBJECT 1: MASALA CHAI
#
# ChaiOrder class se ek naya object create kar rahe hain.
#
# "Masala" -> Constructor ke type_ parameter mein jayega.
# 200      -> Constructor ke size parameter mein jayega.
#
# Python automatically __init__() call karega.
# Is object ke attributes initialize ho jayenge.

order = ChaiOrder("Masala", 200)


# OBJECT 2: GINGER CHAI
#
# Same class se ek doosra object create kar rahe hain.
# Lekin is baar values different hain.
#
# "Ginger" -> type_ parameter ki value.
# 220      -> size parameter ki value.
#
# Is baar self current object order_two ko refer karega.

order_two = ChaiOrder("Ginger", 220)


# ============================================================
# 6. CALLING METHODS
# ============================================================

# order.summary():
# First object ka summary() method call hoga.
# self = order.

print(order.summary())


# order_two.summary():
# Second object ka summary() method call hoga.
# self = order_two.

print(order_two.summary())


# ============================================================
# 7. ACCESSING ATTRIBUTES DIRECTLY
# ============================================================

# Hum object ke attributes ko directly bhi access kar sakte hain.
# Object name ke baad dot (.) lagakar attribute access hota hai.

print("First Chai Type:", order.type)
print("First Chai Size:", order.size)

print("Second Chai Type:", order_two.type)
print("Second Chai Size:", order_two.size)


# ============================================================
# FINAL OUTPUT:
#
# 200ml of Masala chai
# 220ml of Ginger chai
# First Chai Type: Masala
# First Chai Size: 200
# Second Chai Type: Ginger
# Second Chai Size: 220
#
# ============================================================


# ============================================================
# QUICK REVISION:
#
# CLASS       = Blueprint / Design.
#
# OBJECT      = Class se bana actual instance.
#
# CONSTRUCTOR = Object create hote hi initial values initialize karta hai.
#
# ATTRIBUTE   = Object ka data store karta hai.
#
# METHOD      = Class ke andar defined function.
#
# SELF        = Current object ko refer karta hai.
#
# RETURN      = Result ko caller ke paas wapas bhejta hai.
#
# PRINT       = Result ko screen par display karta hai.
#
# ============================================================















# ============================================================
# TOPIC: OOP WITHOUT CONSTRUCTOR (__init__)
# Concepts: Class, Object, Attributes, Methods, self
# ============================================================


# ------------------------------------------------------------
# 1. CLASS
# ------------------------------------------------------------

# Class ek blueprint (design) hoti hai.
# Is blueprint se hum multiple objects create kar sakte hain.
#
# Yahan ChaiOrder class banayi hai.
# Lekin notice karo: Is class mein humne constructor nahi banaya.


class ChaiOrder:

    # --------------------------------------------------------
    # 2. METHOD
    # --------------------------------------------------------

    # Method ek function hota hai jo class ke andar define hota hai.
    #
    # self current object ko refer karta hai.
    #
    # Yahan summary() method chai order ki information return karega.
    #
    # IMPORTANT:
    # Humne yahan __init__() constructor nahi banaya.
    # Isliye object create karte waqt koi custom initial values
    # automatically assign nahi hongi.

    def summary(self):

        # self.type = Current object ka chai type.
        # self.size = Current object ka chai size.
        #
        # Ye attributes hum object create hone ke BAAD manually assign karenge.

        return f"{self.size}ml of {self.type} chai"


# ============================================================
# 3. CREATING OBJECTS
# ============================================================

# OBJECT 1: MASALA CHAI
#
# ChaiOrder class se ek object create kar rahe hain.
#
# Constructor define nahi kiya hai, isliye hum arguments pass nahi karenge.
# Python ka default object initialization use hoga.

order = ChaiOrder()


# ------------------------------------------------------------
# 4. MANUALLY ASSIGNING ATTRIBUTES
# ------------------------------------------------------------

# Constructor nahi hai, isliye attributes ko manually assign karna padega.
#
# order.type = "Masala"
# Matlab order object ke andar type naam ka attribute banao
# aur usmein "Masala" store karo.
#
# order.size = 200
# Matlab order object ke andar size naam ka attribute banao
# aur usmein 200 store karo.

order.type = "Masala"
order.size = 200


# OBJECT 2: GINGER CHAI
#
# Same class se ek aur object create kar rahe hain.
# Is object ke attributes bhi manually assign karne padenge.

order_two = ChaiOrder()

order_two.type = "Ginger"
order_two.size = 220


# ============================================================
# 5. CALLING METHODS
# ============================================================

# First object ka summary() method call kar rahe hain.
# self = order.

print(order.summary())


# Second object ka summary() method call kar rahe hain.
# self = order_two.

print(order_two.summary())


# ============================================================
# 6. ACCESSING ATTRIBUTES
# ============================================================

# Object ke attributes ko dot (.) operator se access kar sakte hain.

print("First Chai Type:", order.type)
print("First Chai Size:", order.size)

print("Second Chai Type:", order_two.type)
print("Second Chai Size:", order_two.size)


# ============================================================
# FINAL OUTPUT:
#
# 200ml of Masala chai
# 220ml of Ginger chai
# First Chai Type: Masala
# First Chai Size: 200
# Second Chai Type: Ginger
# Second Chai Size: 220
#
# ============================================================


# ============================================================
# QUICK REVISION:
#
# WITHOUT CONSTRUCTOR:
# 1. Object pehle create hota hai.
# 2. Attributes manually assign karte hain.
# 3. Uske baad methods call karte hain.
#
# self = Current object ko refer karta hai.
#
# Attribute = Object ka data.
#
# Method = Class ke andar defined function.
#
# ============================================================


class student:
    def __init__(self,name, roll, classs):
        self.name = name
        self.roll= roll
        self.classs = classs

    def detail_st(self):
            return(
                  f"name of student: {self.name}\n"
                 f"name of roll: {self.roll}\n"
                f"name of class: {self.classs}"
        )
            

s1 = student('ankit', 2, 4)

print(s1.detail_st())

class Bank_aC:
    def __init__(self, ac_holder,balance):
         self.name = ac_holder
         self.money = balance

    def show_bal(self):
         return(
              f"name of ac_holder is:{self.name}\n"
              f"bal of Ac {self.money}"
         )  

    def deposit(self,deposit):
        add = self.money + deposit      
        return (
             f"updated amout in bank {add}"
        )

    def withdraw(self,reduce):
         sub = self.money - reduce
         return(
              f"currenct money {sub}"
         )


p1 = Bank_aC("ank",5000)
print(p1.show_bal())     
print(p1.deposit(200))     
print(p1.withdraw(2000))     

class Student:
    def __init__(self, name):
        self.name = name
        self.college = "Delhi University"
        self.age = 20

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"College: {self.college}")
        print(f"Age: {self.age}")

student1 = Student("Ankit")
student2 = Student("Rahul")


print(student2.show_details())

class Student:
    def __init__(self, name):
        # __init__ is a constructor. Jab hum class ka object banate hain,
        # toh ye automatically call hota hai.

        # Constructor mein 2 parameters hain:
        # 1. self = Current object ko represent karta hai.
        # 2. name = Ye value hum object banate time pass karte hain.

        self.name = name
        # Yahan name ki value object ke andar store ho rahi hai.
        # self.name = Object ka attribute (variable).
        # name = Constructor mein receive hui value.

        self.college = "Delhi University"
        # Yahan humne college ki value directly assign kar di.
        # Isliye object banate time college pass karne ki zaroorat nahi.
        # Ye default value hai, permanently fixed nahi.
        # Baad mein change bhi kar sakte hain.

        self.age = 20
        # Same concept: Age ki default value 20 hai.
        # Iske liye bhi constructor mein alag argument nahi diya.


# OBJECT CREATION
student1 = Student("Ankit")
# Yahan hum Student class ka object bana rahe hain.
# Sirf "Ankit" pass kiya because constructor mein
# self aur name parameters hain.
#
# Python automatically self mein student1 object pass karta hai.
# Humein manually self pass nahi karna hota.
#
# Object create hone ke baad:
# student1.name = "Ankit"
# student1.college = "Delhi University"
# student1.age = 20


# SECOND OBJECT
student2 = Student("Rahul")
# Same class se ek aur object create kiya.
# Is object ke attributes ki apni separate values hongi.
#
# student2.name = "Rahul"
# student2.college = "Delhi University"
# student2.age = 20


# CHANGING ATTRIBUTE
student1.age = 21
# Hum student1 ki age change kar rahe hain.
# Sirf student1 ki age change hogi.
# student2 ki age abhi bhi 20 rahegi.


# PRINTING DETAILS
print(student1.name)
print(student1.college)
print(student1.age)

# Output:
# Ankit
# Delhi University
# 21



#-----------------------------------------+++++++++++++++++++++++

#We use class attributes when we want to store a common value that is shared by all objects of a class,
#  instead of assigning the same value separately to every object.

class Student:

    # CLASS ATTRIBUTE
    # Ye class ke andar hai, lekin __init__ ke bahar.
    # Iski value sabhi students ke liye common hai.
    college = "Delhi University"

    def __init__(self, name, age):

        # INSTANCE ATTRIBUTES
        # Ye har object ke liye alag-alag hongi.
        self.name = name
        self.age = age

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"College: {self.college}")


# Creating objects
student1 = Student("Ankit", 20)
student2 = Student("Rahul", 22)


# Calling methods
student1.show_details()
print("----------------")
student2.show_details()
