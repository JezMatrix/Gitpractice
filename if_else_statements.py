# if-else statements
#To check if a number is even or odd
a=int(input('Enter a number:'))
if a%2==0:
    print('It is even number')
else:
    print('It is odd number')

#Password
d=int(input('Enter your password'))
if d==1234:
    print('Password is correct!')
else:
    print('Password is incorrect!')

#To check if you have qualified an exam
Roll_Numbers_Qualified =[16,82,63,34,25,56,37,80,79]
b=int(input('Enter your Roll Number:'))
if b in Roll_Numbers_Qualified:
    print('You have qualified the exam')
else:
    print('You have not qualified the exam')

#Practice assignment: To check whether a person is eligible to vote
Age=int(input('Enter your age:'))
if Age>18:
    print("You are ELIGIBLE to vote")
else:
    print('You are NOT ELIGIBLE to vote')