class Library:
    def __init__(self):
        self.books={}
    def addbook(self):
        bookno=int(input("Enter the book id:"))
        bookname=input("Enter the book name:")
        bookauthor=input("Enter the book author:")
        book=(bookname,bookauthor)
        self.books[bookno]=book
    def searchbook(self):
        found=0
        book=input("Enter the book ID or name:")
        for key,value in self.books.items():
            if str(key)==book or self.books[key][0]==book:
                found=1
                print(f"Book Number:{key}")
                print(f"Book Name:{self.books[key][0]}")
                print(f"Book Author:{self.books[key][1]}")
        if found==0:
            print("No such book found")
    def displaybook(self):
         for key,value in self.books.items():
                print(f"Book Number:{key}")
                print(f"Book Name:{self.books[key][0]}")
                print(f"Book Author:{self.books[key][1]}\n")
Branch=Library()
while True:
    print('''Enter 1 to add the book in library
Enter 2 to search the book in library
Enter 3 to display all the books in the Library
Enter 4 to quit''')
    ch=int(input())
    if ch==1:
        Branch.addbook()
    elif ch==2:
        Branch.searchbook()
    elif ch==3:
        Branch.displaybook()
    else:
        break
