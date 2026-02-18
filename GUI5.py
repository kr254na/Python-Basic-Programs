from tkinter import *
root=Tk()
canvas_width=800
canvas_height=400

root.title("Canvas")
root.geometry(f"{canvas_width}x{canvas_height}")

can_widget=Canvas(root,width=canvas_width,height=canvas_height)

can_widget.pack()

can_widget.create_line(0,200,800,0,fill="red")

can_widget.create_rectangle(3,5,700,300,fill="blue")

can_widget.create_text(200,200,text="Python")

can_widget.create_oval(3,5,700,300,fill="red")
root.mainloop()
