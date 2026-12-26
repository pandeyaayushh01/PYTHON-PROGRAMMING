#printing numbers from 1 to 10
for i in range(1,11):
    print (i)

#printing even numbers from 1 to 20
i=2
while i<=20:
    print(i)
    i+=2

# #multiplication table
num = int(input("Enter  a number: "))
for i in range(1,11):
    print(num,"X",i,"=",num*i)

#Sum of first n natural numbers
n = int(input("Enter a number: "))
sum = 0
for i in range(1,n+1):
    sum += i
print("Sum of first",n,"natural numbers is",sum)

#Square of a number
for i in range(1,6):
    print("The square of",i,"is",i**2)

#Elements of a list
my_list = ["ayush","sachin","rohit","virat"]  
for i in my_list:
    print(i)

#Reverse order of numbers from 10 to 1
i=10
while i>=1:
    print(i)  
    i-=1

#Count numbers in a list
my_list = [10,20,30,40,50,10,10,10,20,30]
num = int(input("Enter a number to count: "))
count = my_list.count(num)
print("The count of",num,"in the list is:",count)

#Count of characters in a name
name = str(input("Enter a name: "))
count = len(name)
print("The count of characters in the name is:",count)

#Positive or Negative Number
num = int(input("Enter a number: "))
if num > 0:
    print("The number is positive.")
elif num < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

#Fibonacci series
n = int(input("Enter the number of terms: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b



#prime number check
num = int(input("Enter a number: "))    
is_prime = True
if num > 1:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
else:
    is_prime = False

if is_prime:
    print(num, "is a prime number.")
else:
    print(num, "is not a prime number.")

#CONTROL FLOW STATEMENTS
#skipping number 5
for i in range(1, 11):
    if i == 5:
        continue
    print(i)

#stoping at 7
for i in range(1, 11):
    if i == 7:
        break
    print(i)

#using pass statement
for i in range(1, 6):
    if i == 3:
        pass  # Placeholder for future code
    else:
        print(i)

#printing odd numbers
for i in range(1, 11):
    if i % 2==0:
        continue    
    print(i)

#stoping at number divisible by 4
for i in range(1, 11):
    if i % 4 == 0:
        break
    print(i)
       
#skipping 3 and 6
for i in range(1, 11):
    if i == 3 or i == 6:
        continue
    print(i)

#password validation
correct_password="Ayush@123"
attempts=0

while attempts<3:
    password=input("Enter the password: ")
    if password==correct_password:
        print("Password is correct.")
        break
    else:
        print("Password is incorrect. Please try again.")
        attempts+=1
if attempts==3:
    print("Maximum attempts reached. Access denied.")   

#passing at 3

for i in range(1,6):
    if i==3:
        pass
    else:
        print(i)

#keep asking until the input is stop
while True:
    user_input = input("Enter a value (or 'stop' to exit): ")
    if user_input == "stop":
        break
    print("You entered:", user_input)

#star pattern
for i in range(1, 6):
    for j in range(1, i + 1):
        print("*", end="")
    print()
