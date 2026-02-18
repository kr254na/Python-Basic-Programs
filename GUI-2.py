from tkinter import *
root=Tk()
root.geometry("655x333")
root.title="Frames"
f1=Frame(root,bg="grey",borderwidth=6,relief="sunken")
f1.pack(side="left",fill="y")
l1=Label(f1,text="PyCharm")
l1.pack(pady=142)
f2=Frame(root,borderwidth=8,bg="grey",relief="sunken")
f2.pack(side="top",fill="x")
l2=Label(f2,text="Welcome to Sublime text",font="Helvetica 16 bold",pady=22)
l2.pack()
root.mainloop()
