elements=()
while True:
    ch=int(input("Enter 1 to insert element\nEnter 2 to search an element\nEnter 3 to choose elements having particular property\nEnter 4 to display all elements sorted by atomic number\nEnter 5 to display all elements of a particular row\nEnter 6 to display all elements of a particular column\nEnter 7 to exit\n"))
    if ch==1:
        element=dict({"Atomic Number":None,"Atomic Symbol":None,"Name":None,
              "Atomic Mass":None,
              "Row":None,"Column":None,"Character":None})
        element["Atomic Number"]=int(input("Enter the Atomic Number:"))
        element["Atomic Name"]=input("Enter the name of element:")
        element["Atomic Symbol"]=input("Enter the Atomic Symbol:")
        element["Atomic Mass"]=int(input("Enter the Atomic Mass:"))
        element["Row"]=int(input("Enter the period number:"))
        element["Column"]=int(input("Enter the group number:"))
        element["Character"]=input("Enter the nature of element:")
        elements+=(element,)
    elif ch==2:
        found=0
        elt=input("Enter the element symbol to search:")
        for i in elements:
            if i["Atomic Symbol"]==elt:
                found=1
                print("\t\t",i["Atomic Name"])
                print("Atomic Number:",i["Atomic Number"])
                print("Atomic Symbol:",i["Atomic Symbol"])
                print("Atomic Mass:",i["Atomic Mass"])
                print("Period:",i["Row"])
                print("Group:",i["Column"])
                print("Nature:",i["Character"])
        if found==0:
            print("No such element in periodic table")
    elif ch==3:
            property=input("Enter the property:\nMetal\nNon Metal\nMetalloid\nNoble Gas\nNewly Discovered\n")
            for i in elements:
                if i["Character"]==property:
                    print("\t\t",i["Atomic Name"])
                    print("Atomic Number:",i["Atomic Number"])
                    print("Atomic Symbol:",i["Atomic Symbol"])
                    print("Atomic Mass:",i["Atomic Mass"])
                    print("Period:",i["Row"])
                    print("Group:",i["Column"])
                    print("Nature:",i["Character"])
    elif ch==4:
        sorted_list=[]
        for i in elements:
            sorted_list.append(i["Atomic Number"])
        for i in range(0,len(elements)-1):
            for j in range(0,len(elements)-i-1):
                if sorted_list[j]>sorted_list[j+1]:
                    sorted_list[j]=sorted_list[j]^sorted_list[j+1]
                    sorted_list[j+1]=sorted_list[j]^sorted_list[j+1]
                    sorted_list[j]=sorted_list[j]^sorted_list[j+1]
        print("Atomic Number\tAtomic Name")
        for i in sorted_list:
            for j in elements:
                if j["Atomic Number"]==i:
                    print(i,"\t\t",j["Atomic Name"])
    elif ch==5:
        period=int(input("Enter the period number:"))
        for i in elements:
            if i["Row"]==period:
                print(i["Atomic Symbol"],end="  ")
        print()
    elif ch==6:
        group=int(input("Enter the group number:"))
        for i in elements:
            if i["Column"]==group:
                print(i["Atomic Symbol"])
    else:
        break



    
print(elements)