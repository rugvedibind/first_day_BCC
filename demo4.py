#swapping two number part 2 
a = 100
b = 200
a = a+b
b = a-b
a = a-b
print("After swapping:")
print("a =", a)
print("b =", b)

#WAP to enter height of user in feet and convert it into inch and centimeter 
feet = 6
inch = feet * 12
cm = feet * 30.48
print("Height in inches =", inch)
print("Height in centimeters =", cm)

#reverse printing
num = 123 
print(num)
a = num % 10 # 3
num = num // 10 #num=12
b = num % 10 #b=2
c = num // 10 #num=1
rev = a*100 + b*10 + c*1 # 300+20+1
print(rev) #321

# Reverse a 7 numbers
num = 1234567
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10
print("Reversed number =", rev)

