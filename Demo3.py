#write a program for simple interest
principal = 100000
roi = 10
time = 1
si = principal*roi*time /100
print("Simple intrest=" , si)

# Program to convert Fahrenheit to Centigrade (Celsius)
f = float(input("Enter temperature in Fahrenheit: "))
c = (f - 32) * 5/9
print("Temperature in Centigrade =", c)

# Program to convert Centigrade (Celsius) to Fahrenheit
c = float(input("Enter temperature in Centigrade: "))
f = (c * 9/5) + 32
print("Temperature in Fahrenheit =", f)

# Program to swap two numbers
val1 = 3
val2 = 2
temp = val1
val1 = val2
val2 = temp
print("After swapping:")
print("val1 =", val1)
print("val2 =", val2)

#swapping two number part 2 
a = 100
b = 200
a = a+b
b = b-a
a = a-b
print("After swapping:")
print("a =", a)
print("b =", b)