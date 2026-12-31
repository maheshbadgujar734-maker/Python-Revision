#Question 1:List Comprehensions
# l1=[i*i*i for i in range(1,11)]
# print(l1)

#Question 2:Filtering In The List
# l1=[n for n in [12, 7, 25, 30, 9] if n>10]
# print(l1)

#Question 3:Capatalize The Given Strings
# l1=[ch.capitalize() for ch in ["asha", "ravi"]]
# print(l1)

#Question 4:Conditions Statements With IF-Else
# l1=["Pass" if n>40 else "Fail" for n in [85, 32, 67, 28, 90]]
# print(l1)

#Questions 5:Retrieve The Top Student From The Dictionary Using List Comprehensions
# marks={"Asha": 85, "Ravi": 92, "Meena": 78}
# top_marks=[name for name,marks in marks.items() if marks>80]
# print(top_marks)

