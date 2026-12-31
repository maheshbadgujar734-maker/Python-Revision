#Question 1:Sum Of All Even Numbers
# num=int(input("Enter The Number"))
# sum_even,sum_odd=0,0
# for i in range(1,num+1):
#     if(i%2==0):
#         sum_even+=i
#     else:
#         sum_odd+=i
# print("Sum of all Even Numbers:",sum_even)
# print("Sum of all Odd Numbers:",sum_odd)

#Question 2:Reverse Without The using the strings
# num=int(1234)
# remainder=0
# new_dig=0
# sum_num=0
# while(num>0):
#     new_dig=num%10
#     remainder=(remainder*10)+new_dig
#     num=num//10
#     sum_num+=new_dig
# print(remainder,sum_num)

#Question 3:Prime Number Check
# num=int(input("Enter The Number:"))
# flag=True
# if(num<=1):
#     flag=False 
# else:   
#     for i in range(2,num):
#         if(num%i==0):
#             flag=False
#             break
# if(flag is False):
#     print("Number Is Not Prime")
# else:
#     print("Number Is Prime")

#Question 4:Pattern Program
# n=4
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j,end=" ") 
#     print()

#Question 5:Guessing Game
# num=0
# sec_num=14
# chances=5
# while(chances!=0):
#     chances-=1
#     num=int(input("Enter The number:"))
#     if(num==sec_num):
#         print("You Guessed It Correct")
#         break
#     elif(num>sec_num):
#         print("Too High")
#     elif(num<sec_num):
#         print("Too low")
#     if(chances==0):
#         print("You Run Out Of Your Attempts")
    