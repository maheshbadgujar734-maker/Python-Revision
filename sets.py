# Question 1:Prints The length Of The And Unique Values 
# l1=[1, 2, 2, 3, 4, 4, 5]
# s1=set(l1)
# print("Set:",s1)
# print("Length Of The Unique Values:",len(s1))

#Question 2:Take The Input To The Set
# s1=set()
# name=""
# for i in range(1,6):
#     name=input("Enter Your Name")
#     s1.add(name)
# print(s1)
#Repeated Name Get Deleted or Does Not Get Add

#Question 3:Set Operations
# maths = {"Asha", "Ravi", "Meena"}
# science = {"Ravi", "John", "Meena"}
# print("Both Subjects:",maths.intersection(science))
# print("Take Only Math:",maths.difference(science))
# print("Take Only Science:",science.difference(maths))
# print("Atleast One Subject:",maths.union(science))



#Question 4:Counting Vowels In The Senstence Using The Set
# s1=set()
# l1=['a','e','i','o','u','A','E','I','O','U']
# sentence=input("Enter The Senstence:").lower()
# for i in sentence:
#     for j in l1: 
#         if i==j:
#             s1.add(i)
# print(len(s1))

#Question 5:Counting The Numbers That Appear More Than Once Using The List And Set
# l1=[1, 2, 3, 2, 4, 1, 5]
# seen=set()
# repeated_set=set()
# for i in l1:
#     if i in seen:
#         repeated_set.add(i)
#     else:
#         seen.add(i)
# print(repeated_set)




