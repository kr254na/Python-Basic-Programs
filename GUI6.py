from tkinter import *
root=Tk()
root.title("Events in Tkinter")
root.geometry("644x344")

def clicked(event):
    root.geometry("300x344")
    print(f"You clicked at {event.x},{event.y}")
widget=Button(root,text="Click me")
widget.pack()

widget.bind('<Button-1>',clicked)
root.mainloop()
