from tkinter import *
from PIL import Image,ImageTk
root=Tk()
root.geometry("644x234")
root.minsize(500,100)
root.maxsize(1200,966)
root.title("GUI Basics")
'''Important label attributes
text
bd
fg
font
padx
pady
relief - border styling - SUNKEN, RAISED, GROOVE, RIDGE '''

image=Image.open("Krishna.jpg")
photo=ImageTk.PhotoImage(image)
image_label=Label(image=photo)
#image_label.pack()

first_name=Label(text="Krishna",bg=image_label.pack(),fg="blue",padx=100,pady=100,font="comicsansms 9 bold") #adds the text
#font=("comicsansms",9,"bold")
last_name=Label(text="Agarwal",borderwidth=5,relief="groove")
Button(text="Submit",anchor="n")
#photo=PhotoImage(file="Krishna.png")
#photo_label=Label(image=photo)
#photo_label.pack()
''' Important pack operations
anchor
side
fill
padx
pady+'''
first_name.pack()
last_name.pack(side="bottom", anchor="sw",fill=X,padx=5)
root.mainloop()
