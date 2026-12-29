#Question 1:Showing The First,Last,Middle Elements Using The *
# t1=("Apple","BlueBerry","Pine-Apple","Waatermelon","Grapes")
# first,*middle,last=t1
# print("First Element:",first)
# print("Middle Elements:",middle)
# print("Last Element:",last)

#Question 2:Packing And Unpacking Of The Tuple
# student = ("Ravi", 20, "Pune")
# name,age,city=student 
# print(f"Name:{name},Age:{age},City:{city}")

#Question 3:Finding The Min-Max Numbers From The Tuple
# def min_max(numbers):
#     max_num=max(numbers)
#     min_num=min(numbers)
#     return max_num,min_num
# t1=(12,34,56,78,90)
# numbers=t1
# t2=min_max(numbers)
# print("Maximum Number:",t2[0])
# print("Minimum Number:",t2[1])

#Question 4:Trying To Change The Item Of The List
# t1=(10,20,30)
# l1=list(t1)
# l1[1]=25
# t1=tuple(l1)
# print(t1)

#Question 5:Looping Through The Tuple
# lt1=[("Asha", 85), ("Ravi", 92), ("Meena", 78)]
# max_marks=0
# topper_name=None
# for name,marks in lt1:
#     if marks>max_marks:
#         max_marks=marks
#         topper_name=name
# print(f"Name:{topper_name}")
# print(f"Marks:{max_marks}")