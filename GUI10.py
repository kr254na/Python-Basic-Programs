from tkinter import *
root=Tk()
root.wm_iconbitmap("Krishna.jpg")
root.configure(background="grey")
height=root.winfo_screenheight()
print(height)
root.destroy()
root.mainloop()

class GUI(Tk):
    def __init__(self):
        super().__init__()
        self.title("Object Oriented Programming")
        self.geometry("744x377")
    def status(self):
        self.var=StringVar()
        self.var.set("Ready")
        self.statusbar=Label(self,textvar=self.var,relief=SUNKEN,anchor="w")
        self.statusbar.pack(side=BOTTOM,fill=X)

if __name__=='__main__':
    window=GUI()
    window.status()
    window.mainloop()
