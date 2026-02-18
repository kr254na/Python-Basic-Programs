from tkinter import *
root=Tk()
root.geometry("655x333")
root.title="Grid and Entry Widget"
''' Variable classes in tkinter
BooleanVar
DoubleVar
IntVar
StringVar'''
def getvals():
    print("Username:",uservalue.get())
    print(f"The value of password is {passvalue.get()}")
user=Label(root,text="Username")
password=Label(root,text="Password")
user.grid()
password.grid(row=1)
uservalue=StringVar()
passvalue=StringVar()
userentry=Entry(root,textvariable=uservalue)
passentry=Entry(root,textvariable=passvalue)
userentry.grid(row=0,column=1)
passentry.grid(row=1,column=1)
Button(text="Submit",command=getvals).grid()
root.mainloop()
