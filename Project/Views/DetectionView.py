from msilib.schema import ComboBox
from sys import maxsize
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image,ImageTk
from Controllers.AuthController import AuthController

class DetectionView:

    transfer_control = None

    def load(self):
        self.window = Tk()
        self.window.title("COVID-19 Application")
        self.window.geometry("1000x600+10+10")
        self.details()
        self.window.mainloop()

    def details(self):
        self.root = self.window

        self.root.geometry("1199x600+100+50")
        self.root.resizable(False,False)

        self.bg=ImageTk.PhotoImage(file="images/bg1.jpg")
        self.bg_image=Label(self.root,image=self.bg).place(x=0,y=0,relwidth=1,relheight=1)

        Frame_login=Frame(self.root,bg="black")
        Frame_login.place(x=40,y=40,height=500,width=600)

        info_label=Label(Frame_login,text='ENTER DETAILS',font=("times new roman",20,"bold"),fg="#d77337",bg="black")
        info_label.place(x=130,y=40)
       
        #Name label and entry
        nl = Label(Frame_login,text="NAME :",font=("times new roman",16),bg="black",fg="white")
        nl.place(x=50,y=100)

        ne = Entry(Frame_login,width=20,font=("times new roman",14),borderwidth=5,bg="lightgray")
        ne.place(x=50,y=130,width=250)

        #Diagnosis label and entry
        dl = Label(Frame_login, text="DIAGNOSIS :",font=("times new roman",16),bg="black",fg="white")
        dl.place(x=50,y=170)

        de = ttk.Combobox(Frame_login,font=("times new roman",14),justify=CENTER)
        de.place(x=50,y=200,width=250)
        de['values']=("select","COVID-19_Positive","COVID-19_Negative")
        de.current(0)

        #Symptoms label and entry
        sl = Label(Frame_login, text="SYMPTOMS :",font=("times new roman",16),bg="black",fg="white")
        sl.place(x=50,y=240)

        se = ttk.Combobox(Frame_login,font=("times new roman",14),justify=CENTER)
        se.place(x=50,y=270,width=250)
        se['values']=("select","Common Symptoms","No Symptoms","Serious Symptoms")
        se.current(0)

        #Vaccination history label and entry
        vl = Label(Frame_login, text="VACCINATION HISTORY :",font=("times new roman",16),bg="black",fg="white")
        vl.place(x=50,y=310)

        ve = ttk.Combobox(Frame_login,font=("times new roman",14),justify=CENTER)
        ve.place(x=50,y=340,width=250)
        ve['values']=("select","Fully Vaccinated","Started Vaccination","Not Vaccinated")
        ve.current(0)

        """#Medical history
        vl = Label(Frame_login, text="MEDICAL HISTORY :",font=("times new roman",16),bg="black",fg="white")
        vl.place(x=350,y=100)
        c1=IntVar()
        c2=IntVar()
        c3=IntVar()
        Checkbutton(Frame_login, text="BLOOD PRESSURE", variable=c1,font=("times new roman",14)).place(x=350,y=150)
        Checkbutton(Frame_login, text="DIABETES", variable=c2,font=("times new roman",14)).place(x=350,y=200)
        Checkbutton(Frame_login, text="LUNG DISEASES",variable=c3,font=("times new roman",14)).place(x=350,y=250)"""

        #Submit button  
        self.btn_img2=ImageTk.PhotoImage(file="images/submit.png")
        b1 = Button(self.root,image=self.btn_img2,command=lambda: self.detailsControl( ne.get() ,de.get() ,se.get() ,ve.get()),cursor="hand2",borderwidth=0)
        b1.place(x=220,y=450)

    def detailsControl(self,name,diagnosis,symptoms,vaccination_history):

        ac = AuthController()
        message = ac.details(name,diagnosis,symptoms,vaccination_history)
        messagebox.showinfo('Message', message)


if __name__ == '__main__':
    av = DetectionView()

