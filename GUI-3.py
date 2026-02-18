from tkinter import *
root=Tk()
root.geometry("655x333")
root.title="Buttons"
def hello():
    print("Hello Tkinter buttons")
frame=Frame(root,borderwidth=6,bg="grey",relief="sunken")
frame.pack(side="left",anchor="nw")
b1=Button(frame,fg="red",text="Print now",command=hello)
b1.pack(side="left",padx=23)
b2=Button(frame,fg="red",text="Print now")
b2.pack(side="left",padx=23)
b3=Button(frame,fg="red",text="Print now")
b3.pack(side="left",padx=23)
b4=Button(frame,fg="red",text="Print now")
b4.pack(side="left",padx=23)
root.mainloop()
