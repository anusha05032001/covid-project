from sys import maxsize
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from turtle import color
from PIL import Image,ImageTk
import sqlite3 as lite
from lib.db import *
from Controllers.AuthController import AuthController

class AuthView:

    def load(self):
        self.window = Tk()
        self.window.title("COVID-19 Application")
        self.window.geometry("1550x800+0+0")

        self.login()

        self.window.mainloop()

    def register(self):
        self.root=self.window
        self.root.title("Register")
        self.root.geometry("1550x800")

        self.img_reg=ImageTk.PhotoImage(file="images/reg.jpg")
        self.reg_img=Label(self.root,image=self.img_reg).place(x=0,y=0,relwidth=1,relheight=1)

        frame=Frame(self.root,bg="black")
        frame.place(x=480,y=100,width=700,height=550)

        info_label=Label(frame,text='REGISTER HERE',font=("times new roman",20,"bold"),justify="center",bg="black",fg="#d77337")
        info_label.place(x=50,y=30)

        # Name label and entry
        nl = Label(frame, text="NAME *  :",font=("times new roman",16),justify="left",bg="black",fg="white")
        nl.place(x=50,y=100)

        ne = Entry(frame, width=20,font=("times new roman",14),bg="lightgray",borderwidth=5)
        ne.place(x=50,y=130)

        # username label and entry
        ul = Label(frame, text="USERNAME *  :",font=("times new roman",16),bg="black",fg="white")
        ul.place(x=370,y=100)

        ue = Entry(frame, width=20,font=("times new roman",14),bg="lightgray",borderwidth=5)
        ue.place(x=370,y=130)

        #  password name and entry
        pl = Label(frame, text="PASSWORD * :",font=("times new roman",16),bg="black",fg="white")
        pl.place(x=50,y=170)

        pe = Entry(frame, show="*", width=20,font=("times new roman",14),bg="lightgray",borderwidth=5)
        pe.place(x=50,y=200)

        #re_enter the password and entry
        rpl = Label(frame, text="RE-ENTER PASSWORD * :",font=("times new roman",16),bg="black",fg="white")
        rpl.place(x=370,y=170)

        rpe = Entry(frame, show="*", width=20,font=("times new roman",14),bg="lightgray",borderwidth=5)
        rpe.place(x=370,y=200)

        #gender name and entry
        gl=Label(frame,text="GENDER *  :",font=("times new roman",16),bg="black",fg="white")
        gl.place(x=50,y=240)
        
        ge = ttk.Combobox(frame,font=("times new roman",14),justify=CENTER)
        ge.place(x=50,y=270)
        ge['values']=("Select","Male","Female","Others")
        ge.current(0)
        
        # email label and entry
        el = Label(frame, text="EMAIL-ID * :",font=("times new roman",16),bg="black",fg="white")
        el.place(x=370,y=240)

        ee = Entry(frame, width=20,font=("times new roman",14),bg="lightgray",borderwidth=5)
        ee.place(x=370,y=270)

        # security question label and entry
        reg_question=Label(frame,text="SECURITY QUESTION * :",font=("times new roman",16),bg="black",fg="white")
        reg_question.place(x=50,y=310)
        reg_cmb_quest=ttk.Combobox(frame,font=("times new roman",14),state='readonly',justify=CENTER)
        reg_cmb_quest['values']=("Select","Your First Pet Name","Your Birth Place","Your Best Friend Name")
        reg_cmb_quest.place(x=50,y=340)
        reg_cmb_quest.current(0)
        
        #answer label and entry
        reg_answer=Label(frame,text="ANSWER * :",font=("times new roman",16),bg="black",fg="white")
        reg_answer.place(x=370,y=310)
        self.txt_ans=Entry(frame,font=("times new roman",14),bg="lightgray",borderwidth=5)
        self.txt_ans.place(x=370,y=340)

        # Phone label and entry
        phl = Label(frame, text="MOBILE NO * :",font=("times new roman",16),bg="black",fg="white")
        phl.place(x=50,y=380)

        phe = Entry(frame, width=20,font=("times new roman",14),bg="lightgray",borderwidth=5)
        phe.place(x=50,y=410)

        #button for register
        self.btn_img1=ImageTk.PhotoImage(file="images/registerpic.png")

        b1 = Button(frame, image=self.btn_img1,command = lambda: self.registerControl(ne.get(),
                                                                              ue.get(),pe.get(),rpe.get(),ge.get(),
                                                                              ee.get(),reg_cmb_quest.get(),self.txt_ans.get(),phe.get()
                                                                              ),cursor="hand2",borderwidth=0)
        b1.place(x=50,y=480)

        #button for login
        self.btn_img2=ImageTk.PhotoImage(file="images/log2.png")
        
        b2 = Button(frame,image=self.btn_img,command=self.login,cursor="hand2",borderwidth=0)
        b2.place(x=370,y=480)


    def forgetPassword_window(self):

        if self.email.get()=="":
            messagebox.showerror("Error","Please enter email address to reset your password",parent=self.login())

        else:
            self.root2=self.window
            self.root2.title("Forget Password")
            self.root2.geometry("1199x600+100+50")

            self.bg=ImageTk.PhotoImage(file="images/forget.jpg")
            self.bg_image=Label(self.root2,image=self.bg).place(x=0,y=0,relwidth=1,relheight=1)

            Frame_forget=Frame(self.root2,bg="black")
            Frame_forget.place(x=150,y=140,height=400,width=400)
            self.root2.focus_force()
            self.root2.grab_set()

            t=Label(Frame_forget,text="Forget Password",font=("times new roman",20,"bold"),bg="black",fg="orange").place(x=0,y=10,relwidth=1)

            #security question label and entry
            question=Label(Frame_forget,text="SECURITY QUESTION  :",font=("times new roman",16),bg="black",fg="white").place(x=50,y=100)

            self.cmb_quest=ttk.Combobox(Frame_forget,font=("times new roman",14),state='readonly',justify=CENTER)
            self.cmb_quest['values']=("Select","Your First Pet Name","Your Birth Place","Your Best Friend Name")
            self.cmb_quest.place(x=50,y=130,width=250)
            self.cmb_quest.current(0)
            
            #answer label and entry
            answer=Label(Frame_forget,text="ANSWER  :",font=("times new roman",16),bg="black",fg="white")
            answer.place(x=50,y=180)
            self.txt_answer=Entry(Frame_forget,font=("times new roman",14),bg="lightgray",borderwidth=5)
            self.txt_answer.place(x=50,y=210,width=250)

            #new password label and entry
            new_password=Label(Frame_forget,text="NEW PASSSWORD  :",font=("times new roman",16),bg="black",fg="white")
            new_password.place(x=50,y=260)
            self.txt_new_pass=Entry(Frame_forget,show="*",font=("times new roman",14),bg="lightgray",borderwidth=5)
            self.txt_new_pass.place(x=50,y=290,width=250)

            #button for reset password
            btn_change_password=Button(Frame_forget,text="Reset Password",command=lambda: self.forgetControl(self.email.get(),self.cmb_quest.get() ,self.txt_answer.get(),self.txt_new_pass.get()),bg="green",fg="white",font=("times new roman",16,"bold")).place(x=50,y=340)
            #button for login
            b3 = Button(Frame_forget,text="Login",command=self.login,cursor="hand2",bg="green",fg="white",font=("times new roman",16,"bold")).place(x=240,y=340,width=130)

    '''def casesdetails_window(self):

        self.root2=self.window
        
        self.root2.title("Register")
        self.root2.geometry("1550x800")

        self.bg=ImageTk.PhotoImage(file="images/forget.jpg")
        self.bg_image=Label(self.root2,image=self.bg).place(x=0,y=0,relwidth=1,relheight=1)

        Frame_forget=Frame(self.root2,bg="black")
        Frame_forget.place(x=150,y=140,height=400,width=400)

        c=Label(Frame_forget,text="COVID-19 CASES DETAILS",font=("times new roman",20,"bold"),justify="center",bg="black",fg="orange").place(x=0,y=10,relwidth=1)
        casesdetails1=Button(Frame_forget,text="cases details",command=self.casesdetailsControl,font=("times new roman",14),cursor="hand2",fg="#6162FF",bg="black",borderwidth=0)
        casesdetails1.place(x=150,y=300)'''

    def login(self):
        self.root1=self.window

        self.root1.title("Login")
        self.root1.geometry("1550x800+100+100")

        self.img=ImageTk.PhotoImage(file="images/loginbg.jpg")
        self.img_image=Label(self.root1,image=self.img).place(x=0,y=0,relwidth=1,relheight=1)

        frame1=Frame(self.root1,bg="black")
        frame1.place(x=610,y=170,width=400,height=450)

        img=Image.open(r"C:\Users\Admin\Desktop\mini\mini project\Project\images\login.jpg")
        img=img.resize((120,100),Image.ANTIALIAS)
        self.photoimage=ImageTk.PhotoImage(img)
        lblimg=Label(image=self.photoimage,bg="black",borderwidth=0)
        lblimg.place(x=750,y=170,width=120,height=100)

        info_label1=Label(frame1,text='LOG-IN',font=("times new roman",20,"bold"),fg="#d77337",bg="black")
        info_label1.place(x=140,y=100)

        #email label and entry
        email = Label(frame1,text="EMAIL ADDRESS * :",font=("times new roman",16),fg="white",bg="black")
        email.place(x=70,y=155)

        self.email = Entry(frame1,width=20,font=("times new roman",14),bg="lightgray",borderwidth=5)
        self.email.place(x=40,y=180,width=270)

        #password label and entry
        pl = Label(frame1, text="PASSWORD * :",font=("times new roman",16),fg="white",bg="black")
        pl.place(x=70,y=225)

        pe = Entry(frame1, show="*", width=20,font=("times new roman",14),bg="lightgray",borderwidth=5)
        pe.place(x=40,y=250,width=270)

        img1=Image.open(r"C:\Users\Admin\Desktop\mini\mini project\Project\images\emg.png")
        img1=img1.resize((30,25),Image.ANTIALIAS)
        self.photoimage1=ImageTk.PhotoImage(img1)
        lblimg1=Label(image=self.photoimage1,bg="black",borderwidth=0)
        lblimg1.place(x=650,y=323,width=30,height=25)

        img2=Image.open(r"C:\Users\Admin\Desktop\mini\mini project\Project\images\pass.png")
        img2=img2.resize((30,25),Image.ANTIALIAS)
        self.photoimage2=ImageTk.PhotoImage(img2)
        lblimg2=Label(image=self.photoimage2,bg="black",borderwidth=0)
        lblimg2.place(x=650,y=393,width=30,height=25)

        #button for forget password
        forget=Button(frame1,text="forget password?",command=self.forgetPassword_window,font=("times new roman",14),cursor="hand2",fg="#6162FF",bg="black",borderwidth=0)
        forget.place(x=30,y=300)

        #button for covid cases details
        casesdetails=Button(frame1,text="CORONA\nCASES\nDETAILS",command=lambda: self.casesdetailsControl("india"),font=("times new roman",14),cursor="hand2",fg="#FF0000",bg="black",borderwidth=0)
        casesdetails.place(x=280,y=50)

        #button for create new account
        register_btn=Button(frame1,text="create new account?",command=self.register,font=("times new roman",14),cursor="hand2",fg="#6162FF",bg="black",borderwidth=0)
        register_btn.place(x=200,y=300)

        #button for login
        self.btn_img=ImageTk.PhotoImage(file="images/log2.png")    
        b1 = Button(frame1,image=self.btn_img,command=lambda: self.loginControl( self.email.get() ,pe.get()),cursor="hand2",borderwidth=0)
        b1.place(x=95,y=360)
        
    def loginControl(self,email,password):
        ac = AuthController()
        message = ac.login(email,password)
        if message == 1:
            self.window.destroy()
            self.transfer_control()
        else:
            messagebox.showwarning('Message',message)

    def registerControl(self,name,username,password,password1,gender,email,question,answer,phone):

        ac = AuthController()
        message = ac.register(name,username,password,password1,gender,email,question,answer,phone)
        messagebox.showwarning('Message', message)

    def forgetControl(self,email,question,answer,re_pass):

        ac=AuthController()
        message=ac.forgetPassword_window(email,question,answer,re_pass)
        messagebox.showwarning('Message',message)
    
    def casesdetailsControl(self,country_name):

        ac=AuthController()
        message=ac.casesdetails_window(country_name)
        messagebox.showinfo('Message',message)

def __init__(name,window):
    av = AuthView()


