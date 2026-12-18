# //company mini project
# employee salary management

# data  diya hai
# details         amoount
# basic salary     30000
# bonus            5000
# tax              2000
# deduction        1000
basic_salary = 30000
bonus =5000
tax = 2000 
deduction = 1000
total_salary = basic_salary + bonus 
print("total salary:", total_salary )
final_salary = total_salary+  -deduction -tax
print("final salary:", final_salary)
if  final_salary >= 30000:
     print("eligible")
else:
     print("not eligible") 


