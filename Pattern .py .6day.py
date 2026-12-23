for i  in range (5):
    for  j in range (5):
          print("*", end='')
          print() 
                             

# 2q
for i in range (5):
    for j in range (i+1):
        print ("*",end=' ')
    print()# 


# 3q
for i in range (5,0, -1):
    for i in range (i):
        print("*", end = '')
    print()


for i in range (5,0, -1):
    for i in range (i):
        print("*", end = '')
    print()
        

# 4
for i in range (1, 6):
    for i in range(1,i+1):
        print("j",end ='')
    print()
 
 # 5q 

# for i in range (1,6):
#     for i in range(1,i+1):
#         print("i",end ='')
#     print()


# 6
# for i in range (1,6):
#     for i in range(1,6):
#         print("i",end ='')
#     print()

# 7
# for i in range (1,6):
#     for i in range (65,65+i):
#         print(chr(i), end ='')
#     print()

# 8
# for i in range (5):
#     for i in range(5):
#         print(chr(65+i),end='')

#     print()

# 9
# for  i in range (5,0,-1):
#     for i in range (i):
#         print(i+1,end ='')
#     print()    

# 10
# temp = 1
# for i in range (1,5):
#     for j in range(i):
#         print(temp,end = ' ')
#         temp+=1
#     print()


# temp=1
# for i in range (1,5):
#     for j in range (1,5):
#         if(j<=i):
#             print(temp, end='')
#             temp+=1
#         else:
#             print(" ",end= '')
#     print()        
    

        # foor loop  normal qus..
# for i in range (1, 11):
#     print(i)
    
    
# for i in range (0,100):
#     print(i)
    

# for i in range (200,400,2):
#     print(i)


# for i in range (101,301,3):
#     print(i)


# 2
# sum  qus first 10 numbars
# sum =0
# for i in range(1,11):
#     sum += i
# print("sum=",sum)     


# sum =5
# for i in range(10,100):
#     sum += i
# print("sum=",sum)  
# 

# include = apki range me hai 
# exclude =  yha chiz apki range ke bhar hogyi

# for i in range (1,10):   #1 is include or 10 ex.
#     print(i)

# for i in range (1,12,2):
#     print(i)

# 2 numbar list

# m = int(input("enter a numbar="))
# n = int(input("enter a last numbar="))
# z = n+1

# for i  in range (m, z, +1):
#     print(m)
#     m += 1


# m = int(input("enter a numbar="))
# n = int(input("enter a last numbar="))

# for i in range(m,n ,-1):
#     print(m)
#     m -= 1

# 1 to 100%3

for i in range (1,100):
    if i % 9 == 0:
        print(i)


# for i in range(1, 5):
#         for j in range(1, i+1):
#                 print("#", end=" ")
#         print()

# # new p tag
# for i in range(4):
#     for j in range(4):
#         print("*", end=" ")
#     print()


# for i in range(1, 5):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# for i in range(4, 0, -1):
#     for j in range(i):
#         print("*", end=" ")
#     print()



# for i in range (5):
#     for i in range(5):
#         print(chr(65+i),end='')

#     print()


# for i in range(1, 6):
#     for j in range(1, i+1):
#         print(j, end="")
#     print()

for i in range(5):
    print("*" * 5)

n = 5
for i in range(n):
    print(" " * (n - i - 1) + "*" * (2 * i + 1))



n=5
# # # Upper part
for i in range(n):
    print(" " * (n - i - 1) + "*" * (2 * i + 1))

for i in range(n - 2, -1, -1):
    print(" " * (n - i - 1) + "*" * (2 * i + 1))


for i in range(5, 0, -1):
    print("*" * i)


for i in range(1, 6):
    print("*" * i)

# n = 5
# num = 1

# for i in range(n, 0, -1):
#     print(" " * (n - i), end="")
#     for j in range(1, i + 1):
#         if j == 1 or j == i or i == n:
#             print(num, end="")
#         else:
#             print(" ", end="")
#     print()
#     num += 1


