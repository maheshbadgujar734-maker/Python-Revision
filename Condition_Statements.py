#Question 1:Check Wheather Number Is Positive,Negative And Zero
# num=int(input("Enter The Number:"))
# if(num==0):
#     print("Zero")
# elif(num>0):
#     print("Positive")
# else:
#     print("Negative")

#Question 2:Check Leap Year Or Not
# year=int(input("Enter The Year:"))
# if(year%4==0 and year%400==0):
#     print("Leap Year")
# elif(year%4==0 and year%100!=0):
#     print("Leap Year")
# else:
#     print("Year Is Not Leap Year")

#Question 3:Person Can Vote or Not
# age=int(input("Enter The Age:"))
# if(age>=18):
#     print("Eligible For Voting")
# else:
#     print("Not Eligible For Voting!")
    
#Question 4:Check Wheather Number Is Large Or Not
# num,num1=input("Enter The Number:").split()
# num,num1=int(num),int(num1)
# if(num==num1):
#     print("Numbers Are The Equal")
# elif(num>num1):
#     print(f"{num} Is Greater")
# else:
#     print(f"{num1} Is Greater")

#Question 5:Check Wheather Number Is Number is Divsible By 3 and 5
# num=int(input("Enter The Number:"))
# if(num%3==0 and num%5==0):
#     print("Number Is Divisible By 3 and 5")
# else:
#     print("Not Divisible")

#Question 6:Find The Largest Number 
# num1,num2,num3=input("Enter The Three Numbers").split()
# num1,num2,num3=int(num1),int(num2),int(num3)
# if(num1>num2 and num1>num3):
#     print(f"{num1} Is Greater")
# elif(num2>num1 and num2>num3):
#     print(f"{num2} Is Greater")
# else:
#     print(f"{num3} Is Greater")

#Question 7:Grade System
# marks=int(input("Enter The Marks Between 0-100:"))
# if(marks>=90 and marks<=100):
#     print("A Grade")
# elif(marks<90 and marks>=75):
#     print("B Grade")
# elif(marks<75 and marks>=60):
#     print("C Grade")
# elif(marks<60 and marks>=40):
#     print("D Grade")
# elif(marks>=0 and marks>=40):
#     print("Fail")
# else:
#     print("Invalid Marks")

#Question 8:Vowel And Consonent
# char=input("Enter The Character:")
# vowel="aeiouAEIOU"
# if(char in vowel):
#     print("Vowel")
# else:
#     print("consonent")

#Question 9:Check Character Type
# char=input("Enter The Character:")
# if(char.islower()):
#     print(f"{char} Is Lowercase Character")
# elif(char.isupper()):
#     print(f"{char} Is Uppercase Character")
# elif(char.isdigit()):
#     print(f"{char} Is Digit")
# elif(char.isalpha()):
#     print(f"{char} Is Special Character")
#else:
#     print("Other")

#Question 10:Login Credentials
# username,password=input("Enter The Username And Password:").split()
# if(username=="admin" and password=="1234"):
#     print("Login Successfully")
# else:
#     print("Invalid Credentials")


