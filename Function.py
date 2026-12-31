#Question 1:Even Check
# def is_even(num):
#     if(num%2==0):
#         return True
#     else:
#         return False
# val=is_even(12)
# print(val)

#Question 2:Calculate_Bill
# def calculate_bill(price,quantity=1,discount=0):
#     price=price*quantity
#     subtotal=price*(discount/100)
#     price=price-subtotal
#     return price
# print(calculate_bill(300))
# print(calculate_bill(300,3))
# print(calculate_bill(300,2,10))

#Question 3:Factorial Number
# def factorial(n):
#     mul=1
#     if(n==0):
#         return 1
#     for i in range(1,n+1):
#         mul=mul*i
#     return mul
# print(f"Factorial of Number:{factorial(1)}")

#Question 4:Vowel Counter
# def vowel_counter(text):
#     count_vowel=0
#     l1 = "aeiou"
#     ignoring_cases=0
#     for i in text:
#         if i in l1:
#             count_vowel+=1
#         else:
#             ignoring_cases+=1
#     return count_vowel,ignoring_cases
# v,i=vowel_counter("hello")
# print(f"Vowel Counts:{v},Ignoring Cases:{i}")

#Question 5:Printing The Prime Number Between The Given Range
# def is_prime(n):
#     if n<=1:
#         return False
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True
# def print_prime(start,end):
#     for i in range(start,end+1):
#         if is_prime(i):
#             print(i)
# print_prime(1,20)

            






                
                
                
        


        
