item_names = ["Apple", "Bread", "Milk", "Eggs"]

item_prices = [1.0, 2.50, 3.00, 4.50]

item_stock = [100, 20, 50, 4]

name= input()
quantity=int(input())

def find_index(name_to_find):
   for i in range((len(item_names))):
        if item_names[i]==name_to_find:
          return i
   return -1

index=find_index(name)

if index == -1:
  print("Item not found")
         
elif(quantity>item_stock[index]):
  print("Not Enough Stock")

else:
   if item_stock[index]<5:
     print(item_names[index], item_prices[index], item_stock[index], "LOW STOCK")
     
   else:
     print(item_names[index], item_prices[index], item_stock[index])
     
     total_cost = item_prices[index]*quantity
     item_stock[index] -= quantity

   print(total_cost)