'''
#Basic operations
a=10
b=20
c=a+b
d=a-b
e=a*b
f=a/b
print(c)
print(d)
print(e)
print(f)'''



'''
#bitwise operators
x=5
y=3
z=x&y
p=x|y
q=x^y
print(z)
print(p)
print(q)'''

'''#lists, tuples, sets
#lists
L1= [1,2,3,'hello',11.5]
print(L1)

#tuples
t1={1,2,3,4,'lesson',5}
print(t1)

#set
s1= {1,2,3,4,5}
print(s1)'''

'''#Implicit typecasting (integer to float)
a=5
b=2.3
c=a+b
print(c,type(c))

#Implicit typecasting (boolean to interger)
x=True
y=5
z=x+y
print(z,type(z))

#Implicit typecasting (boolean to float)
p=True+2.5
print(p,type(p))

#Implicit typecasting(Integer to complex number:a+ib)
q=10
r=2+3j
s=q+r
print(s,type(s))'''

'''#Identity operators
x=[1,2,3]
y=[1,2,3]
z=x
print (x==y)
print (x is y)
print (x is z)'''

'''#Membership operators
x=[1,2,3]
print(1 in x)
print(4 not in x)
print(3 not in x)'''

'''name=input('What is your name?')
age=int(input('How old are you?'))
print(f'Hello {name}! You are {age} years old.')'''

'''name=input('Enter your name:')
age=int(input('Enter you age:'))
favourite_number=int(input('Enter your favourite number:'))
print(f'Hello {name}! You are {age} years old, and your favourite number is {favourite_number}.')'''

numbers = [3, 7, 2, 3, 5]

largest = numbers[0]  # Step 1: assume first is largest
for num in numbers:
    if num > largest:   # Step 3: compare
        largest = num   # Step 4: update

print("The largest number is:", largest)