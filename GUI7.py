from tkinter import *
import tkinter.messagebox as tmsg
root=Tk()
root.geometry("733x556")
root.title("Menus,Submenus and Message Box")

def myfunc():
    print("Saved")

def help():
    print("I will help you")
    a=tmsg.showinfo("Help","Krishna will help you")

def rate():
    value=tmsg.askquestion("Was your experience good?","Was your experience good with this GUI?")
    print(value)

def vaibhavi():
    tmsg.askretrycancel("Vaibhavi se dosti karlo","Aukaat ke bahar hai")
'''mymenu=Menu(root)
mymenu.add_command(label="File",command=myfunc)
mymenu.add_command(label="Exit",command=quit)
root.config(menu=mymenu)'''

filemenu=Menu(root)

m1=Menu(filemenu,tearoff=0)
m1.add_command(label="New Project",command=myfunc)
m1.add_separator()
m1.add_command(label="Save",command=myfunc)
m1.add_command(label="Save As",command=myfunc)
m1.add_separator()
m1.add_command(label="Print",command=myfunc)

filemenu.add_cascade(label="File",menu=m1)

m2=Menu(filemenu,tearoff=0)
m2.add_command(label="Cut",command=myfunc)
m2.add_command(label="Copy",command=myfunc)
m2.add_command(label="Paste",command=myfunc)
m2.add_separator()
m2.add_command(label="Find",command=myfunc)

filemenu.add_cascade(label="Edit",menu=m2)

m3=Menu(filemenu,tearoff=0)
m3.add_command(label="Help",command=help)
m3.add_command(label="Rate us",command=rate)
m3.add_command(label="Make Friend",command=vaibhavi)

filemenu.add_cascade(label="Help",menu=m3)

root.config(menu=filemenu)
root.mainloop()
