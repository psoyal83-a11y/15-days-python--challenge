# input() = user se information lene ke liye kaam aata hai

# name = input("enter your name:")
# print("welcome",name)


# # print() = use screen per result dekne ke liye kaam 
# name ="akshu"
# print(name)

# type conversion = input() se milne wala data default mein string hota hai
# age = int(input("enter your age:"))
# print("next year age:", age+1)

# integer input using int()
# age = int(input("enter your numbar:"))
# print("your age is:", age)
# print(type(age))


# decimal input using float...
# price = float(input("enter your price:"))
# print("price:", price)
# print(type(price))


# performing  calculation
# addition to numbar
# a = int(input("enter first numbar:"))
# b = int(input("enter second numbar:"))
# result =(a+b)
# print("addition:",result)

# a = (input("enter first numbar:"))
# b = (input("enter second numbar:"))
# result =(a+b)
# print("addition:",result)

# decimal input  two numbar
# a = float(input("enter first value:"))
# b = float(input("enter second value:"))
# print("tatal:",a+b)


# int()or float ().....
# a = int("24")
# b = float("26.3")
# print(a)
# print(b)


# multiple input ..... =
# a,b = input().split()
# first_name, last_name = input("enter your name:").split()
# print("first_name:", first_name)
# print("last_name:", last_name)

# # separate input ...       
# a =input()
# b = input()

# name = input("enter your name:")
# age = input("enter your age:")
# city = input("enter your city:")
# print("name:", name)
# print("age:",age)
# print("city:", city)

# basic output using print()
# name = "akshu"
# age = 24
# print("name:", name)
# print("age:", age)

# # multipie values...
# a =10
# b =20
# print("sum=", a+b)

# output formatting.....
# place variable or expressions inside{}...
# name = "akshu"
# marks = 85
# print(f"my name is {name}")
# print(f"my marks in {marks}")

# input and formatted output.........
# string input..
# name = input("enter your name:")
# print(f" welcome, {name}!")

# numeric input....
# num1 = int(input("enter first numbar:"))
# num2 = int(input("enter second numbar:"))
# total = num1 +num2
# print(f"total ={total}")

# formatting calculated ......
# price =float(input("enter product price:"))
# quantity =int(input("enter quantity:"))
# total = price* quantity
# print(f"total bill:",{total})

# 1.qus ... 
# employee_monthly_salary =25000

# employee_monthly_salary = int(input("enter employee_monthly_salary:"))
# annual_salary = employee_monthly_salary *12
# annunal_salary = 25000*12
# print(f"annunal_salary:",annunal_salary)


# 2 .qus....
# employee_monthly_salary =30000
# bonus =10%
# employee_monthly_salary = int(input("enter employee_monthly_salary:"))
# annual_salary = employee_monthly_salary *12
# annunal_salary = 30000*12
# print(f"annunal_salary:",annunal_salary)

# bonus =annunal_salary*10/100
# print(f"bouns:",bonus)

# total =annunal_salary +bonus
# print(f"total bill:",total)


monthly_salary = int(input("enter monthly_salary:"))
annual_salary = monthly_salary *12
annunal_salary = 40000*12
print(f"annunal_salary:",annunal_salary)

bonus =annunal_salary*10/100
print(f"bouns:",bonus)
