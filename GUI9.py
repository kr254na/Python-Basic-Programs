from tkinter import *
root=Tk()
root.geometry("900x500")
root.title("Scrollbar and Statusbar")

def upload():
    statusvar.set("Busy...")
    sbar.update()
    import time
    time.sleep(2)
    statusvar.set("Ready Now")

scrollbar=Scrollbar(root)
scrollbar.pack(side=RIGHT,fill=Y)

listbox=Listbox(root,yscrollcommand=scrollbar.set)
for i in range(344):
    listbox.insert(END,f"Item{i}")
listbox.pack(fill="both",padx=30)

scrollbar.config(command=listbox.yview)

statusvar=StringVar()
statusvar.set("Ready")

sbar=Label(root,textvariable=statusvar,relief=SUNKEN,anchor="w")
sbar.pack(side=BOTTOM,fill=X)
Button(root,text="Upload",command=upload).pack()
root.mainloop()
