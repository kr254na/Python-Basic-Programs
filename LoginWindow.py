from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image
root=Tk()
root.wm_iconbitmap('untitled2.png')
root.geometry('400x200')
root.title('NPGC')
root.configure(background='#0069DC')

users={'krishnaagarwal0193@gmail.com':'1234'}

def validate_user():
    email=email_input.get()
    password=password_input.get()
    for key,value in users.items():
        if key==email and value==password:
            messagebox.showinfo('Yaay',f'Logged in as {key}')
            return
    messagebox.showerror('Oops','Incorrect Username or Password')

bg_image=Image.open('bg.jpg')
bg_image=bg_image.resize((1400,720))
bg_img=ImageTk.PhotoImage(bg_image)
bg_img_label=Label(root,image=bg_img)
bg_img_label.pack(padx=(0,0),pady=(0,0))

image=Image.open('untitled2.png')
resized_img=image.resize((200,200))
img=ImageTk.PhotoImage(resized_img)
img_label=Label(bg_img_label,image=img)
img_label.pack(padx=580,pady=10)

head=Label(bg_img_label,text='Welcome to NPGC',fg='#000',bg='#0189B3',relief='raised')
head.pack()
head.config(font=('Times New Roman',40,"bold"))

f1=Frame(bg_img_label,bg='#0189B3',padx=10,pady=20,borderwidth=10,relief=GROOVE)
f1.pack(pady=(10,90))

email=Label(f1,text='Email',fg='#000',bg='#0189B3')
email_input=Entry(f1,width=40)
email.pack(pady=(0,5))
email.config(font=50)
email_input.pack(ipady=5,pady=10)
email_input.config(font=20)

password=Label(f1,text='Password',fg='#000',bg='#0189B3')
password_input=Entry(f1,width=40)
password.pack(pady=(0,5))
password.config(font=10)
password_input.pack(ipady=5,pady=(10,30))
password_input.config(font=20)

f2=Frame(f1,bg='#0189B3',padx=10,pady=20)
f2.pack()
signup=Button(f2,text='Sign Up',bg='#fff',fg='#000',width=10,height=2)
signup.pack(side=LEFT,padx=10)
login=Button(f2,text='Login',bg='#fff',fg='#000',width=10,height=2,command=validate_user)
login.pack(side=RIGHT,padx=10)
root.mainloop()
