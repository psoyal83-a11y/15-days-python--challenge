print ("hello world")
# operator .= yha ek symobol hota hain jodo yha zyada values per operation perform karta 
# a = 12
# b =12
# print(a+b )

# 1. Arithmetic op.
# a = 10
# b =12
# print(a+b )  /addition
# print(a-b)   /subtraction
# print(a*b)    /multiplication
# print(a/b)    /division
# print(a%b)    /modulus
# print(a**b)   /power
# print(a//b)    /floor division

# 2 comparison op.
# True  or False

# a =100
# b =200
# print(a==b)  /equal 
# print(a!=b)  /not equal
# print(a<b)  /less than
# print(a>b)  /greater than
# print(a>=b)  /greater than or equal 
# print(a<=b)  /less than or equal

# 3 logical op.
# and = dono conditions True
# or = koi bi ek conditions True
# not = result ko ulta karta hai

# age = 22
# print(age>18 and age<30)
# print(age>25 or age<30)
# print(not(age>18))


# 1 qus
# salary = 30000
# bouns =5000
# deduction =2000
# final_salary =salary +bouns -deduction
# print("final salary:",final_salary)

# # 2 
# salary =25000
# bouns =3000
# total_bill = salary +bouns
# print("total bill:",total_bill)


# # assignment op. =variable ki value ko assign update 
# # 1. simple assign
# a =10
# print(10)

# # 2. add and assign(+=)
# a = 10
# a += 5
# print(a)

# a= 20
# a+=10
# print(a)

# 3. subtract and assign(-=)
# a =10
# a -=3
# print(a)

# a =50
# a-=15
# print(a)

# # 4. multiply and assign(*=)
# a =10
# a*= 2
# print(a)

# a =5
# a *=4
# print(a)

# 5 .divide and assign (/=)
# a =10
# a/= 2
# print(a)

# bitwise op =  numbar ke binary form (0se1) pe kaam karta hai 
#  computernumbars ko 0se 1 ke form me samjta hai
# 5= 0101
# 3 =0011

# and op.  dono ek hoge tb hi 1 aws aayga

# a = 5
# b =3
# print(a&b)

# # or op .  ek bit ki value 1 ho tho anw 1 hoga 
# a =5
# b= 3
# print(a|b)

# # xop op.  dono bits alag hon tgo 1,same hon tho 0
# a = 5
# b= 3
# print(a^b)

# # not op.  bits ko reverse karta hai 
# a =5
# print(~a)


# left shift(<<)
# a = 5 
# print(a<<1)

# # right shift(>>)
# a =5
# print(a>>1)


#  membership & identity op. =yha check karte  hai  ki koi value kisi list ya string
#  ke andr present hay yha ni
# do operators hote hai
# in. value present hai yh Ni 
#  not in  . value present ni hai yh ni 

# fruits =["apple","mango","banna"]
# print("mango" in fruits)
# print("grapes" in fruits)

# fruits =["apple","mango"]
# print("apple" in fruits)

# name ="python"
# print("p" in name )
# print("z" not in name )


# identity op. ye check karta hai ki do variable ek hi object ko refre karta hai yha ni 
# do  hote hai 
# is 
# is not

# a =[10,20,30]
# b =a
# c= [10,20,30]
# print(a is b)
# print(a is c)
# print(a==c)

# a =[1,2]
# b=a
# print(a is b)


# a =[1,2]
# b= [1,2]
# print(a==b)



# mini project:
# student result calculator
# is project mein hum variable , Arithmetic,comparison aur logicl op,use kaerge

# student_name ="akshu"
# maths =85
# english =78
# computer =92
# total = maths+english+computer
# average =total/3
# print("maths marks:" ,maths)
# print("english marks:", english)
# print("computer marks:",computer)
# print("tatal marks:", total)
# print("average marks :",average)

# if average >=40:
#     print("result:pass")
# else:
#     print("result: fail") 



    # 2 mini
# student_name = "amit"  
# maths =65
# english =55
# computer =75
# total = maths+english+computer
# average =total/3
# print("maths marks:" ,maths)
# print("english marks:", english)
# print("computer marks:",computer)
# print("total marks:", total)
# print("average marks :",average)

# if average >=40:
#     print("result:pass")
# else:
#     print("result: fail") 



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


# 1 qus for interview
# gross and net salary me difference
# gross =  basic_salary +bonus
#          30000 +5000
#         35000
# net = tax + deduction minus  karne ke bd jo salary milti hai 
# 35000 -2000-1000=3200