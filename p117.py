import random
class stationary:
    def __init__(self):
        self.items={}
    def add(self):
        found=0
        while True:
            pid=random.randrange(100,1000)
            for key in self.items.items():
                 if key==pid:
                     found=1
            if found==0:
                break
        name=input("Enter the name of the product:")
        brand=input("Enter the brand of the product:")
        quantity=int(input("Enter the quantity of the product:"))
        price=int(input("Enter the price of the product:"))
        self.items[pid]={'ProductName':name,'Brand':brand,'Quantity':quantity,'Price':price}
    def remove(self):
        name=input("Enter the product name:")
        brand=input("Enter the product brand:")
        found=0
        for key,value in self.items.items():
                   if value['ProductName']==name and value['Brand']==brand:
                       self.items.pop(key)
                       found=1
                       break
        if found==1:
            print("Successfully removed the item from the inventory")
        else:
            print("Couldn't find the item")
    def display(self):
        #print('Product ID\tProduct\tBrand\tQuantity\tPrice')
        for key,value in self.items.items():
            print('\t',key,'\t',value['ProductName'],'\t',value['Brand'],'\t',value['Quantity'],'\tRs',value['Price']),
products=stationary()
while True:
    ch=int(input('''Enter 1 to add the item
Enter 2 to delete the item
Enter 3 to display all the items
Enter 4 to exit\n'''))
    if ch==1:
        products.add()
    elif ch==2:
        products.remove()
    elif ch==3:
        products.display()
    else:
        break
