'''#for loop , iterative actions
#Example 1
L1=[1,2,3,4]
for a in L1:
    print(a)

#range function range(stop)(starts from zero, loops till given number)
for i in range(10):
    print(i)

#range(start,stop)
for b in range (5,11):
    print(b)

#range(start,stop,step)
for c in range(1,11,2):
    print(c)'''

#sum of numbers
sum1=0
for x in range(11):
    sum1=sum1+x
    print(sum1)
print('The sum of numbers is', sum1)

#to find factorial value
fact=1
for y in range (1,6):
    fact=fact*y
    print(fact)
print('The factorial of 5 is',fact)
