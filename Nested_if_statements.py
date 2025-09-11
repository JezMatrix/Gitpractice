#1 Nested if example
p=int(input('Enter first number'))
q=int(input('Enter second number'))
r=int(input('Enter third number'))
if p>q:
    if p>r:
        print(p,'is greater')
    else:
        print(r,'is greater')
elif q>p and q>r :
    print(q,'is greater')
    