import tkinter 
from tkinter import *
from tkinter import PhotoImage
from tkinter import messagebox
from PIL import Image, ImageTk
import pymysql

win=Tk()
win.geometry('1067x600')
win.title("BOSCO")
icon=PhotoImage(file="writing.png")
win.iconphoto(False,icon)
win.resizable(False,False)

image1 = Image.open("body.jpg") 
def createacct():
    win.destroy()
    import  signup               
    
def forgotten():
    win=Toplevel()
    win.geometry('500x500')
    win.title("BOSCO")
    icon=PhotoImage(file="writing.png")
    win.iconphoto(False,icon)
    win.resizable(False,False)
    win.config(background='#0C0404' )
    # img=ImageTk.PhotoImage(image1)      
    # Bodyimage=Label(win,image=img).pack()
    frame=Frame(win,width=400,height=460,bg='#FCFBFC')
    frame.place(relx=0.5, rely=0.5, anchor=CENTER)
    title=Label(frame,text='Forgotten Password',fg='black',bg='#FCFBFC',font=('times new roman',16,'bold')).place(relx=0.5,rely=0.1,anchor=CENTER)
    useroremail=Label(frame) 
    


    win.mainloop()

def login_user():
    if UsernameEntry.get()==" " and PasswordEntry.get()== " ":
        messagebox.showerror("dear user ","Fill in Your Info")
    else:
        try:
            con=pymysql.connect(host='localhost',user='root',password='house2121')
            mycursor=con.cursor()
        except:
            messagebox.showerror("Error","Connection is not established try again !")
            return
        query='use signup'
        mycursor.execute(query)
        query="select * from data where username=%s and password=%s"
        mycursor.execute(query,(UsernameEntry.get(),PasswordEntry.get()))
        row=mycursor.fetchone()
        if row==None:
            messagebox.showerror('Error','Invalid Credentials')
        else:
            messagebox.showinfo('Welcome','Login successfull ')
            win.destroy()
            import main
            main.run_dashboard()


def hide():
    openeye.config(file='hide.png')
    PasswordEntry.config(show='*')


    eyebutton.config(command=show)


def show():
    openeye.config(file='view.png')
    eyebutton.config(command=hide)
    PasswordEntry.config(show='')


def user_enter(event):
    if UsernameEntry.get()=="Username":
        UsernameEntry.delete(0,END)


def password_enter(event):
    if PasswordEntry.get()=="Password":
        PasswordEntry.delete(0,END)


img=ImageTk.PhotoImage(image1)      
Bodyimage=Label(win,image=img).pack()
frame=Frame(win,width=600,height=500,bg='#c4c3be')
frame.place(relx=0.5, rely=0.5, anchor=CENTER)


Titlelab=Label(frame,text="Sign In",font=("times new roman",25,'bold'),fg='black',bg='#c4c3be')
Titlelab.place(relx=0.5, rely=0.1, anchor=CENTER)

UsernameEntry=Entry(frame,width=20,font=('times new roman',13),bg='#c4c3be',border=0)
UsernameEntry.place(relx=0.4, rely=0.3, anchor=CENTER)
UsernameEntry.insert(0,"Username")
UsernameEntry.bind('<FocusIn>',user_enter)




entframe1=Frame(frame,width=320,height=1,bg='black')
entframe1.place(x=152,y=174)


PasswordEntry=Entry(frame,width=20,font=('times new roman',13),bg='#c4c3be',border=0)
PasswordEntry.place(relx=0.4, rely=0.4, anchor=CENTER)
PasswordEntry.insert(0,"Password")
PasswordEntry.bind('<FocusIn>',password_enter)

openeye=PhotoImage(file='view.png')
eyebutton=Button(frame,image=openeye,border=0,bg='#c4c3be',cursor='hand2',command=hide,activebackground='#c4c3be')
eyebutton.place(x=422,y=205)


entframe2=Frame(frame,width=320,height=1,bg='black')
entframe2.place(x=155,y=220)

forgetbutton=Button(frame,text='Forgotten Password?',font=('times new roman',11,'underline'),bg='#c4c3be',cursor='hand2',activebackground='#c4c3be',activeforeground='black',border=0,fg='purple',command=forgotten)
forgetbutton.place(x=305,y=240)
SignButton=Button(frame,text='LOGIN',height=2,width=29,font=('times new roman',14),bg='#000000',border=0,fg='#c4c3be',cursor='hand2',command=login_user)
SignButton.place(relx=0.5,y=330,anchor=CENTER)

orlabel=Label(frame,text='----------------- OR -----------------',font=('times new roman',16),fg='black',bg='#c4c3be').place(x=163,y=360)

Donthaveacct=Label(frame,text="Dont have an Account?",font=('times new roman',12),fg='purple',bg='#c4c3be').place(x=230, y=385)
signup=Button(frame,text='Sign Up',fg='black',bg='#c4c3be',font=('times new roman',11,'underline'),activebackground='#c4c3be',activeforeground='purple',cursor='hand2',bd=0,command=createacct)
signup.place(x=380,y=385)









copyrightlab=Label(frame, text='© BOSCO Foundation, 2026. All Rights Reserved',fg='black',bg='#c4c3be',font=('arial',10,'bold'))
copyrightlab.place(relx=0.5,y=540,anchor=CENTER)


win.mainloop()