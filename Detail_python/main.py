#%%
print("hello")

total = 10 - 7
print(total)

string = 'my name is dev'

detail = '''
dev is a youtuber who teach 
'''

print(string,detail)

first_name = 'dev'
last_name = 'ebbelaar'

full_name = first_name + " " + last_name

lonng_dash = "_" * 12

print(lonng_dash)
print(full_name)
len(lonng_dash)

age = 25
print(age == 25)
print(age  != 30)

is_ready = True

age = 80
can_vote = age >= 18
print(can_vote)

temperature = 24
  
if temperature > 25:   
    print("it is hot")

elif temperature > 30:
    print("v hot")

else:
    print("thik h ")


age = 25
has_license = True

if age >= 18 and has_license:
    print("u can drive")

weekend = False
holiday = False    

if weekend or holiday:
    print("np work")

else:
    print("go to work") 

for i in range(5):
    print("hello")

for i in range(1,5):
    print(i)

for i in range(0, 20, 4):
    print(i)    

count = 0

while count <= 5:
    print(f'count is {count}')
    count += 1


#Data structures

number = [1,2,3,4]

number.append(5)
print(number)

number.insert(1,6)
print(number)

addtional = [4,4,5,5]

number.extend(addtional)

print(number)

print(number.count(4))

number.sort()
print(number)

def check_weather():
    temperature = 55
    if temperature > 30:
        print("It's hot!")
    else:
        print("Nice weather!")

# Use the function
check_weather()

def scrore():
    marks = 25
    if marks > 33:
        print("he is pass")
    else:
        print("fail")    

scrore()       

def add (a,b):
    print(a+b)

print_result = add(4,4)
print(print_result) # it will not print u cant store

def multi (a,b,c):
    return a*b*c

result = multi(2,2,2)
#now u can store it 
print(result)  