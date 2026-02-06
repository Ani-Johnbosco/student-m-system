import tkinter 
from tkinter import *
from tkinter import PhotoImage
from tkinter import messagebox
from PIL import Image, ImageTk
import pymysql

win=Tk()
win.geometry('900x600')
win.title("BOSCO")
icon=PhotoImage(file="writing.png")
win.iconphoto(False,icon)
win.resizable(False,False)
win.config(background='#0C0404' )



def clear():
    UsernameEntry.delete(0,END)
    EmailEntry.delete(0,END)
    passwordEntry.delete(0,END)
    confirmEntry.delete(0,END)
    check.set(0)
    
    

def login():
    win.destroy()
    import login

def hide():
    openeye.config(file='hide.png')
    openeye1.config(file='hide.png')
    passwordEntry.config(show='*')
    confirmEntry.config(show='*')
    eyebutton.config(command=show)
    eyebutton1.config(command=show)

def show():
    openeye.config(file='view.png')
    openeye1.config(file='view.png')
    passwordEntry.config(show='')
    confirmEntry.config(show='')
    eyebutton.config(command=hide)
    eyebutton1.config(command=hide)

# Position image

def Sub():
    if UsernameEntry.get()=="" or EmailEntry.get()=="" or passwordEntry.get()=="":
        messagebox.showinfo("Dear User ",'Fill in your Info')

    elif "@" not in EmailEntry.get():
        messagebox.showwarning("dear user","Invalid Email")
    elif passwordEntry.get() != confirmEntry.get():
        messagebox.showwarning("Dear User","Password Doesn't Match")
    elif check.get()==0:
        messagebox.showwarning("Dear User","Please Agree to the terms and Condition")


    else:
        try:
            con=pymysql.connect(host='localhost', user='root',password='house2121')
            mycursor=con.cursor()
        except:
            messagebox.showerror("Error","Database Connectiviy Issue, Please Try Again")
            
        try:
            # query='drop database if exists signup'
            # mycursor.execute(query)
            query='create database signup'
            mycursor.execute(query)
            query='use signup'
            mycursor.execute(query)
            query='create table data(id int auto_increment primary key not null, username varchar(150), email varchar(150),password varchar(150))'
            mycursor.execute(query)
        except:
            mycursor.execute('use signup')
            query='select * from data where username=%s'
            mycursor.execute(query,(UsernameEntry.get()))

        row=mycursor.fetchone()
        if row !=None:
            messagebox.showerror('Error','Username Already Exists !')


        else:
            query ='insert into data(username,email,password) values(%s,%s,%s)'
            mycursor.execute(query,(UsernameEntry.get(),EmailEntry.get(),passwordEntry.get()))
            con.commit()
            con.close()
            messagebox.showinfo("Alert","Registeration is Sucessfull")
            clear()

    
            win.destroy()
            import login
image1 = Image.open("body.jpg")
img=ImageTk.PhotoImage(image1)      
Bodyimage=Label(win,image=img).pack()
frame=Frame(win,width=500,height=560,bg='#c4c3be')
frame.place(relx=0.5, rely=0.5, anchor=CENTER)


Titlelab=Label(frame,text="Sign Up",font=("times new roman",25,'bold'),fg='black',bg='#c4c3be')
Titlelab.place(relx=0.5, rely=0.1, anchor=CENTER)

# lab1=Label(frame,text='First Name:',fg='black',font=('times new roman',13),bg='#c4c3be')
# lab1.place(relx=0.3, rely=0.2, anchor=CENTER)

# FirstnameEntry=Entry(frame,width=23,font=('times new roman',13),bg='#c4c3be',border=0)
# FirstnameEntry.place(relx=0.6, rely=0.2, anchor=CENTER)

# entframe1=Frame(frame,width=210,height=1,bg='black')
# entframe1.place(x=198,y=123)


lab2=Label(frame,text='Username:',fg='black',font=('times new roman',13),bg='#c4c3be')
lab2.place(relx=0.3, rely=0.2, anchor=CENTER)

UsernameEntry=Entry(frame,width=23 ,font=("times new roman ",13),border=0,bg='#c4c3be')
UsernameEntry.place(relx=0.6, rely=0.2, anchor=CENTER)

entframe2=Frame(frame,width=222,height=1,bg='black',border=0)
entframe2.place(x=196,y=121)

lab3=Label(frame,text='Email:',fg='black',font=('times new roman',13),bg='#c4c3be')
lab3.place(relx=0.3, rely=0.3, anchor=CENTER)

EmailEntry=Entry(frame,width=23 ,font=('times new roman',13),bg='#c4c3be',border=0)
EmailEntry.place(relx=0.6, rely=0.3, anchor=CENTER)

entframe3=Frame(frame,width=222,height=1,bg='black')
entframe3.place(x=192,y=178)

lab4=Label(frame,text='Password:',fg='black',font=('times new roman',13),bg='#c4c3be')
lab4.place(relx=0.3, rely=0.4, anchor=CENTER)

passwordEntry=Entry(frame,width=23 ,font=('times new roman',13),border=0,bg='#c4c3be')
passwordEntry.place(relx=0.6, rely=0.4, anchor=CENTER)

openeye=PhotoImage(file='view.png')
eyebutton=Button(frame,image=openeye,border=0,bg='#c4c3be',cursor='hand2',command=hide,activebackground='#c4c3be')
eyebutton.place(x=422,y=205)

entframe1=Frame(frame,width=222,height=1,bg='black')
entframe1.place(x=195,y=233)

lab5=Label(frame,text='Confirm Password:',fg='black',font=('times new roman',13),bg='#c4c3be')
lab5.place(relx=0.3, rely=0.5, anchor=CENTER)

confirmEntry=Entry(frame,width=19, font=('times new roman',13),border=0,bg='#c4c3be')
confirmEntry.place(x=229,y=269)

openeye1=PhotoImage(file='view.png')
eyebutton1=Button(frame,image=openeye,border=0,bg='#c4c3be',cursor='hand2',command=hide,activebackground='#c4c3be')
eyebutton1.place(x=422,y=260)

entframe1=Frame(frame,width=190,height=1,bg='black')
entframe1.place(x=231,y=289)
check=IntVar()
termsandcondition=Checkbutton(frame,text="Do you  Agree to the Terms and Condtions?",font=("times new roman",12),border=0,bg='#c4c3be',activebackground='#c4c3be',variable=check)
termsandcondition.place(x=100,y=305)

Submit=Button(frame,text='Sign Up',width=27,height=2,bg='#000000',fg='#c4c3be',font=('times new roman',14,'bold'),border=0,cursor='hand2',activebackground='#041E42',activeforeground='#c4c3be',command=Sub)
Submit.place(relx=0.5,y=378, anchor=CENTER)

Altlab=Label(frame,text="Already Have an Account?",font=('times new roman',10,'bold'),fg='purple',bg='#c4c3be')
Altlab.place(x=210,y=420)

log=Button(frame,text='Login',border=0,bg='#c4c3be',fg='purple',font=('times new roman',10,'underline'),command=login,cursor='hand2')
log.place(x=360,y=420)

copyrightlab=Label(frame, text='© BOSCO Foundation, 2026. All Rights Reserved',fg='black',bg='#c4c3be',font=('arial',10,'bold'))
copyrightlab.place(relx=0.5,y=540,anchor=CENTER)












































































win.mainloop()