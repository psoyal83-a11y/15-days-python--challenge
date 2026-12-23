# loop .....= ek hi code ko bar bar run karna hota hai , tab hum loop ko use karte hai.
# loop 2 type ke hote hai .
# for loop
# while loop

# for loop ......
for i in range (1,6):
    print(i , end="")

for i in [1,2,3,4,5]:
    print(i)    


# loop for string.
for i in "python":
    print(i)  


# loop for list...
fruits =["apple", "manga",]
for fruits in fruits:
    print(fruits)


#  //While Loop:
# Jab humein pata na ho kitni baar repeat karna hai,
# sirf condition pata ho, tab while use karte hain.
i = 1
while i <= 5:
    print(i)
    i = i + 1

# 1 se 20 tak sirf even numbers print karo (for loop se)
for i in range(1, 21):
    if i % 2 == 0:
        print(i)

# 10 se 1 tak countdown (while loop se) 
i = 10
while i >= 1:
    print(i)
    i = i - 1       

# Q1. for loop use karke 1 se 10 tak numbers print karo.
for i in range( 1, 11):
    print(i)

# Q2. for loop use karke 5 se 15 tak numbers print karo.    
for i in range(5, 16):
    print(i)

# Q3. for loop use karke apna naam 5 baar print karo.
# (Hint: for i in range(5): use karo,
#   andar print("apna naam") likho)    
for i in range(5):
    print("pooja soyal")

# Q4. for loop use karke 1 se 5 tak numbers print karo, but har number ke saath "Number hai:" bhi likho.
#  Jaise output aana chahiye:    
for i in range(1, 6):
    print("numbar hai: ", i)

# break aur continue ...
for i in range (10):
    if i ==5:
        break
    print(i)

# 1..Ek loop likho jo 1 se 10 tak ke numbers print kare,
#  lekin sirf even numbers (2,4,6,8,10).
for i in range(1, 11):
    if i%2==0:
        print(i)


# nested loop for python....

for i in range(1,4):
    for i in range (1,4):
        print("*", end=" ")
    print()           