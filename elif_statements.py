#1
a=int(input('Enter an integer value:'))
if a>0:
    print('It is a positive integer')
elif a==0:
    print('It is zero')
else:
    print('It is a negative integer')

#2: Practice assignment: To find the largest number
x=int(input('Enter your first number:'))
y=int(input('Enter your second number:'))
z=int(input('Enter your third number:'))
if x>y and x>z:
        print(x,'is the largest')
elif y>x and y>z:
     print(y,'is the largest')
else:
     print(z,'is the largest')

