from tkinter import *
import tkinter.messagebox as tmsg
root=Tk()
root.geometry("600x600")
root.title=('Slider, ListBox and Radio Button')

def order():
    tmsg.showinfo("Order Received",f" Order received for {var.get()}")
    lbx.insert(ACTIVE,var.get())
    
myslider=Scale(root,from_=0,to=450,orient=HORIZONTAL,tickinterval=150)
myslider.set(34)

myslider.pack()

lbx=Listbox(root)
lbx.pack()

var=StringVar()
var.set("Radio")

Label(root,text="Kya khaoge?",justify=LEFT,padx=14).pack()
radio=Radiobutton(root,text="Dosa",padx=14,variable=var,value="Dosa").pack()
radio=Radiobutton(root,text="Bhatura",padx=14,variable=var,value="Bhatura").pack()
radio=Radiobutton(root,text="Samosa",padx=14,variable=var,value="Samosa").pack()
Button(text="Order now",command=order).pack()
root.mainloop()
