#Bill Genration Using The Basics Of Python
# def show_menu():
#     name=input("Enter The Customer Name").strip().lower()
#     while(name==""):
#         print("Customer Name Is Mandatory")
#         name=input("Enter The Name Again").strip().lower()
#     Quantity=int(1)
#     choices=0 
#     bill=""
#     total=0
#     while(True):
#         print("***Main Menu***")
#         print("***1.Pen:10$***")
#         print("***2.Notebook:50$***")
#         print("***3.Bag:500$***")
#         print("***4.Finish***")
#         print("Enter Choice:")
#         choices=int(input())
#         if choices==4:
#             break
#         if choices not in(1,2,3):
#             print("Invalid Choice.Try Again!")
#             continue
#         print("Enter Quantity:")
#         Quantity=int(input())
#         if Quantity<=0:
#             print("Quantity Must Be Atleast 1")
#             continue
#         if choices==1:
#             total_pen=get_price(10,Quantity)
#             bill += f"{'Pen':<10} x{Quantity:<3} {total_pen:>8.2f}\n"
#             total+=total_pen
#         elif choices==2:
#             total_notebook=get_price(50,Quantity)
#             bill += f"{'Notebook':<10} x{Quantity:<3} {total_notebook:>8.2f}\n"
#             total+=total_notebook
#         elif choices==3:
#             total_bag=get_price(500,Quantity) 
#             bill += f"{'Bag':<10} x{Quantity:<3} {total_bag:>8.2f}\n" 
#             total+=total_bag
#     if (total>=1000):
#         total=apply_Discount(total)
#     if(bill==""):
#         print("You Did Not Purchase Anything.Bill Not Generated")
#     else:
#         print_bill(name,bill,total)
# def get_price(price,quantity):
#     sub_T=price*quantity
#     return sub_T  
# def apply_Discount(total):
#     total-=total*(10/100)
#     return total
# def print_bill(name,bill,total):
#     print(f"\n----- BILL: {name} -----")
#     print(bill)
#     print(f"Total: {total:.2f}")
# show_menu()
    
