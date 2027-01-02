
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
