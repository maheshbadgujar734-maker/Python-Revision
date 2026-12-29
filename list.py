# Question 1:Understanding The Indexing of the list 
# l1=[20,67,89,98,78]
# print("First element of the list",l1[0])
# print("last element of the list",l1[-1])
# print("Length of the list",len(l1))

#Question 2:Print Sum and average of the length 
# l1=[]
# addition=0
# for i in range(0,5):
#     num=int(input("Enter The Number:"))
#     l1.append(num)
# for i in l1:
#     addition+=i
# average=addition/len(l1)
# print("Addition:",addition)
# print("Average:",average)

#Question 3:Find The largest and second largest value in the list
# l1=[45,82,19,82,67]
# max_num=max(l1)
# max_sec=0
# for i in l1:
#     if(i<max_num and max_sec<i):
#         max_sec=i
# print("Largest Number:",max_num)
# print("Second Largest Number:",max_sec)
   
# Question 4:Remove Duplicates From The List
# l1=[1, 2, 2, 3, 4, 4, 5]
# i=0
# while(i<len(l1)):
#     if l1[i] in l1[:i]:
#         l1.pop(i)
#     else:
#         i+=1
# print(l1)

#Question 5:Sperates the Even Odd Numbers
# even_list=[]
# odd_list=[]
# l1=[10, 15, 22, 33, 40]
# for i in l1:
#     if(i%2==0):
#         even_list.append(i)
#     else:
#         odd_list.append(i)
# print(even_list)
# print(odd_list)
        
# Question 6:Move the Last k items into the first
# l1=[1, 2, 3, 4, 5]
# k=2
# k=k%len(l1)
# if k==0:
#     print(l1)
# else:
#     l2=l1[-k:]
#     l3=l1[:-k]
#     l1=l2+l3
# print(l1)
    
#Question 7: Most Frequent Number
# l1=[4, 1, 2, 4, 3, 2, 4, 1]
# count=0
# max_count=0
# most_freq=None
# for i in l1:
#     for j in range(0,len(l1)):
#         if(i==l1[j]):
#             count+=1
#     if(count>max_count):
#         max_count=count
#         most_freq=i
#     count=0
# print(f"{most_freq} Appears {max_count} Times In entire List")

#Question 8:Handling Counts Without Repeating the count of every element
# l1=[4, 1, 2, 4, 3, 2, 4, 1]
# count=0
# seen=[]
# for i in l1:
#     if i in seen:
#         continue
#     else:
#         for j in range(0,len(l1)):
#                 if(i==l1[j]):
#                     count+=1
#                 seen.append(i)
#         print(f"{i} Appears {count} Times")
#         count=0
