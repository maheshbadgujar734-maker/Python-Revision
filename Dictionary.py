#Question 1:Create The Dictionary Of The Single Student Or Add Edit Dictionary
# dic1={"Name":"Mahesh","Age":21,"City":"Pune"}
# dic1["City"]="Jalgaon"
# dic1["Course"]="Aiml"
# for key,value in dic1.items():
#     print(f"{key}:{value}")

#Question 2:Add Or Update The Dictionary Using The Input Value
# dic1={}
# for i in range(1,4):
#     name_=input("Enter The Name Of The Student:")
#     marks_=int(input("Enter The Marks:"))
#     dic1[name_]=marks_
# print(dic1)

#Question 3:Checking Wheather Data Contains Or Not 
# Dic1={"mahesh":90,"khush":89,"ketan":91}
# name_to_found=input("Enter The Name To Find").lower()
# if name_to_found in Dic1:
#     print(f"Name Found,{name_to_found}:{Dic1[name_to_found]}")
# else:
#     print("Name Not Found")

#Question 4:Find The Average And Show The Topper Name From The Dictionary
# dic1={"Asha": 85, "Ravi": 92, "Meena": 78}
# topper = max(dic1, key=dic1.get)
# print(f"Name: {topper}, Marks: {dic1[topper]}")

#Question 5:Store The Alphabet Count In Dictionary 
# count={}
# for ch in "banana":
#     if ch in count:
#         count[ch]=count[ch]+1
#     else:
#         count[ch]=1
# print(count) 
