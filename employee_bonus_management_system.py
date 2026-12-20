#  1. qus... mini project... 
# Employee se ye details input lenge:
# Employee name
# Monthly salary
# Performance score (0–100)
# Attendance percentage (0–100)
# Bonus rules:
# Performance score Attendance Bonus
# 85 or above 90% or above 15%
# 70 or above 80% or above 10%
# 50 or above 75% or above 5%
# Otherwise — No


 
employee_name = input("enter your name:")
salary = float(input("enter montly salary:"))
performance= int(input("enter performance score :"))
attendance = int(input("enter attendance percentage:"))
print("employee:",employee_name)
print("montly salary:",salary)
print("performance:",performance)
print("attendance :",attendance )
if performance >=85 and attendance >=90:
    bonus = salary * 15/100
elif  performance >=70 and attendance >=80:
    bonus = salary * 10/100
elif performance >=50 and attendance >=75:
    bonus = salary * 5/100  
else:
    bonus =0
print("bonus:",bonus)
print("final salary:",salary+bonus)            


if bonus >0:
    print("bonus status:, eligible")
else:
    print("bonus staus:, not eligible")    
