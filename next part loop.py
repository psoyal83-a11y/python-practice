# print ("hello world")

# /loop topice 
# Loop ka matlab hota hai same kaam baar-baar karna, 
# bina ek-ek line likhe.

# // for  loop :'Jab humein pata ho kitni baar repeat karna hai,
#  tab for loop use karte hain.
# for i in range(8):
#     print(i)

# exp.1 se 10 tak print karna:
# for i in range(1, 11):
#     print(i)

#  //While Loop:
# Jab humein pata na ho kitni baar repeat karna hai,
# sirf condition pata ho, tab while use karte hain.
# i = 1
# while i <= 5:
#     print(i)
#     i = i + 1
# 1 se 20 tak sirf even numbers print karo (for loop se)
# for i in range(1, 21):
#     if i % 2 == 0:
#         print(i)

# 10 se 1 tak countdown (while loop se) 
# i = 10
# while i >= 1:
#     print(i)
#     i = i - 1       

# Q1. for loop use karke 1 se 10 tak numbers print karo.
# for i in range( 1, 11):
#     print(i)

# Q2. for loop use karke 5 se 15 tak numbers print karo.    
# for i in range(5, 16):
#     print(i)

# Q3. for loop use karke apna naam 5 baar print karo.
# (Hint: for i in range(5): use karo,
#   andar print("apna naam") likho)    
# for i in range(5):
#     print("pooja soyal")

# Q4. for loop use karke 1 se 5 tak numbers print karo, but har number ke saath "Number hai:" bhi likho.
#  Jaise output aana chahiye:    
# for i in range(1, 6):
#     print("numbar hai: ", i)

# break aur continue ...
# for i in range (10):
#     if i ==5:
#         break
#     print(i)

# 1..Ek loop likho jo 1 se 10 tak ke numbers print kare,
#  lekin sirf even numbers (2,4,6,8,10).
# for i in range(1, 11):
#     if i%2==0:
#         print(i)

# //list topice .
# List ek container hoti hai jisme hum multiple values ek saath store kar sakte hain
# (ek hi variable mein).
# num = ["10", "20", "30"]
# print(num)

# elmentents access karna.....
# num = ["10", "20", "30"]
# print(num[0])
# print(num[1])
# print(num[2])

# # list  me naye item add karna
# # append.....
# num = ["10", "20", "30"]
# num. append("40")
# print(num)


# length use karna....
# numbers = [10, 20, 30, 40, 50]
# print(len(numbers))

# //remove....
# num =["10", "20","30"]
# num.remove ("10")
# print(num)

# list ko loop se print karna........
# Agar list ke saare items ek-ek karke print karne ho, toh for loop use karte hain:

# num = ["10" ,"20", "30"]
# for num in num :
#     print(num)

# numbars = ["10", "20" ,"30"]
# numbars[2] = "50"
# print(numbars)



# list ko modify karna....
# num = [1,2,3,4,5]
# num [0] ="10"
# print(num)

# . Slicing (list ka part nikalna),....
# num = [1, 2, 3, 4, 5]
# print(num[1:4])
# print(num[:3])
# print(num[2:])


# 1....
# Ek list banao 1 se 5 tak numbers ki,
#  phir loop use karke har number ka square print karo.
# numbers = [1, 2, 3, 4, 5]

# for num in numbers:
#     square = num * num
#     print(square)