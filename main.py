import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from connect import dbFun
class student():
    def __init__(self,root):
        self.root=root
        self.root.title("Students Record")

        #made width and height as global variables
        self.width=self.root.winfo_screenwidth()
        self.height=self.root.winfo_screenheight()
        self.root.geometry(f"{self.width}x{self.height}+0+0")

        title=tk.Label(self.root,text="Student Management Record System",bd=4,relief="raised",bg="light blue",font=("Elephant",40))
        title.pack(side="top",fill="x")
        
        #option frame
        opframe=tk.Frame(self.root,bd=5,relief="ridge",bg=self.color(250,150,230))
        opframe.place(width=self.width/3,height=self.height/2+200,x=50,y=100)

        #options
        addBtn=tk.Button(opframe,text="Add Student",command=self.addFrameFun,bd=3,relief="raised",bg="light blue",font=("Arial",20),width=20)
        addBtn.grid(row=0,column=0,padx=80,pady=30)

        SearchBtn=tk.Button(opframe,text="Search Student",command=self.searchFrameFun,bd=3,relief="raised",bg="light blue",font=("Arial",20),width=20)
        SearchBtn.grid(row=1,column=0,padx=80,pady=30)

        UpdateBtn=tk.Button(opframe,text="Update Student",command=self.updateFrameFun,bd=3,relief="raised",bg="light blue",font=("Arial",20),width=20)
        UpdateBtn.grid(row=2,column=0,padx=80,pady=30)

        showBtn=tk.Button(opframe,text="Show All",command=self.showAllFun,bd=3,relief="raised",bg="light blue",font=("Arial",20),width=20)
        showBtn.grid(row=3,column=0,padx=80,pady=30)

        dltBtn=tk.Button(opframe,text="Delete Record",command=self.delFrameFun,bd=3,relief="raised",bg="light blue",font=("Arial",20),width=20)
        dltBtn.grid(row=4,column=0,padx=80,pady=30)

        #detail frame
        self.detframe=tk.Frame(self.root,bd=5,relief="ridge",bg=self.color(50,250,50))
        self.detframe.place(width=self.width/2+50,height=self.height/2+200,x=self.width/3+100,y=100)
        lbl=tk.Label(self.detframe,text="Records",font=("Elephant",30),bg=self.color(50,250,50))
        lbl.pack(side="top",fill="x")
        self.tabFun()
    
    #interface--output 
    def tabFun(self):
        tabFrame=tk.Frame(self.detframe,bd=5,relief="sunken",bg="light gray")
        tabFrame.place(width=self.width/2,height=self.height/2+50,x=23,y=100)

        x_scroll=tk.Scrollbar(tabFrame,orient="horizontal")
        x_scroll.pack(side="bottom",fill="x")

        y_scroll=tk.Scrollbar(tabFrame,orient="vertical")
        y_scroll.pack(side="right",fill="y")

        self.table=ttk.Treeview(tabFrame,xscrollcommand=x_scroll.set,yscrollcommand=y_scroll.set,columns=("rollno","s_name","dept","sem","email","cgpa"))
        self.table.pack(fill="both",expand=1)
        x_scroll.config(command=self.table.xview)
        y_scroll.config(command=self.table.yview)

        self.table.heading("rollno",text="Roll No")
        self.table.heading("s_name",text="s_name")
        self.table.heading("dept",text="Department")
        self.table.heading("sem",text="Semester")
        self.table.heading("email",text="Email")
        self.table.heading("cgpa",text="CGPA")

        self.table["show"]="headings"

    def color(self,r,g,b):
        return f"#{r:02x}{g:02x}{b:02x}"
    def desFun(self):
        self.addFrame.destroy()


    # Insert Form GUI
    def addFrameFun(self):
        self.addFrame=tk.Frame(self.root,bd=5,relief="ridge",bg="light blue")
        self.addFrame.place(width=self.width/3,height=self.height/2+150,x=self.width/3,y=150)

        rnlbl=tk.Label(self.addFrame,text="Roll No",bg="light blue",font=("Times New Roman",18))
        rnlbl.grid(row=0,column=0,padx=18,pady=20)

        self.rollno=tk.Entry(self.addFrame,width=18,font=("Times New Roman",18))
        self.rollno.grid(row=0,column=1,padx=18,pady=20)

        namelbl=tk.Label(self.addFrame,text="Student Name",bg="light blue",font=("Times New Roman",18))
        namelbl.grid(row=1,column=0,padx=18,pady=20)

        self.name=tk.Entry(self.addFrame,width=18,font=("Times New Roman",18))
        self.name.grid(row=1,column=1,padx=18,pady=20)

        deptlbl=tk.Label(self.addFrame,text="Department",bg="light blue",font=("Times New Roman",18))
        deptlbl.grid(row=2,column=0,padx=18,pady=20)

        self.dept=tk.Entry(self.addFrame,width=18,font=("Times New Roman",18))
        self.dept.grid(row=2,column=1,padx=18,pady=20)

        semlbl=tk.Label(self.addFrame,text="Semester",bg="light blue",font=("Times New Roman",18))
        semlbl.grid(row=3,column=0,padx=18,pady=20)

        self.sem=tk.Entry(self.addFrame,width=18,font=("Times New Roman",18))
        self.sem.grid(row=3,column=1,padx=18,pady=20)

        emlbl=tk.Label(self.addFrame,text="Email Id",bg="light blue",font=("Times New Roman",18))
        emlbl.grid(row=4,column=0,padx=18,pady=20)

        self.email=tk.Entry(self.addFrame,width=18,font=("Times New Roman",18))
        self.email.grid(row=4,column=1,padx=18,pady=20)

        cgpalbl=tk.Label(self.addFrame,text="CGPA",bg="light blue",font=("Times New Roman",18))
        cgpalbl.grid(row=5,column=0,padx=18,pady=20)

        self.cgpa=tk.Entry(self.addFrame,width=18,font=("Times New Roman",18))
        self.cgpa.grid(row=5,column=1,padx=18,pady=20)

        insertBtn=tk.Button(self.addFrame,text="Insert",command=self.addFun,bd=3,relief="raised",bg=self.color(250,150,230),font=("Arial",20),width=10)
        insertBtn.grid(row=6,column=0,columnspan=2,pady=30)
    
    #Database Insert Logic
    def addFun(self):
        rno=self.rollno.get()
        name=self.name.get()
        dept=self.dept.get()
        sem=self.sem.get()
        email=self.email.get()
        cgpa=self.cgpa.get()
        if rno and name and dept and sem and email and cgpa:
            rno=int(rno)
            sem=int(sem)
            cgpa=float(cgpa)
            try:
                #do db connection
                con,cur=dbFun()
                query="INSERT INTO student values(%s,%s,%s,%s,%s,%s)"
                cur.execute(query,(rno,name,dept,sem,email,cgpa))
                con.commit()
                tk.messagebox.showinfo("Succes!","Record Inserted Successfully")
                self.desFun()
                cur.execute("select * from student where rollno=%s",(rno,))
                row=cur.fetchone()
                self.table.delete(*self.table.get_children())
                self.table.insert('',tk.END,values=row)
                con.close()
            except Exception as e:
                tk.messagebox.showerror("Error", f"Error: {e}")
                self.desFun()
        else:
            tk.messagebox.showerror("Error!", "Please fill all input fields")
    
    #Database Show all existing records logic
    def showAllFun(self):
        try:
            con,cur=dbFun()
            cur.execute("SELECT * FROM student")
            rows=cur.fetchall()
            self.table.delete(*self.table.get_children())
            for row in rows:
                self.table.insert('',tk.END,values=row)
            con.close()
        except Exception as e:
            messagebox.showerror("Error",f"Error:{e}")
    
    # Delete Form GUI        
    def delFrameFun(self):
        self.delFrame=tk.Frame(self.root,bd=5,relief="ridge",bg="light blue")
        self.delFrame.place(width=self.width/3,height=self.height/3,x=self.width/3,y=150)

        rnlbl=tk.Label(self.delFrame,text="Roll No",bg="light blue",font=("Times New Roman",18))
        rnlbl.grid(row=0,column=0,padx=18,pady=20)

        self.rollno=tk.Entry(self.delFrame,width=18,font=("Times New Roman",18))
        self.rollno.grid(row=0,column=1,padx=18,pady=20)

        removeBtn=tk.Button(self.delFrame,text="Remove",command=self.delFun,bd=3,relief="raised",bg=self.color(250,150,230),font=("Arial",20),width=10)
        removeBtn.grid(row=1,column=0,columnspan=2,pady=30)
    #Database Delete Record Logic
    def delFun(self):
        rno=self.rollno.get()
        rno=int(rno)
        try:
            con,cur=dbFun()
            cur.execute("select * from student where rollno=%s",(rno,))
            row=cur.fetchone()
            if row:
                cur.execute("DELETE FROM student where rollno=%s",(rno,))
                con.commit()
                tk.messagebox.showinfo("Succes!","Record Deleted Successfully")
                self.delFrame.destroy()
                con.close()
            else:
                messagebox.showerror("Record not found!","Record doesn't exist")
        except Exception as e:
            messagebox.showerror("Error",f"Error:{e}")
            self.delFrame.destroy()
    #Search Form GUI
    def searchFrameFun(self):
        self.addFrame=tk.Frame(self.root,bd=5,relief="ridge",bg="light blue")
        self.addFrame.place(width=self.width/4,height=self.height/2,x=self.width/3,y=150)

        oplbl=tk.Label(self.addFrame,text="Select",bg="light blue",font=("Times New Roman",18))
        oplbl.grid(row=0,column=0,padx=18,pady=20)

        self.option=ttk.Combobox(self.addFrame,width=17,values=("rollno","s_name","dept"),font=("Times New Roman",15))
        self.option.set("Select Option")
        self.option.grid(row=0,column=1,padx=10,pady=25)

        valbl=tk.Label(self.addFrame,text="Value",bg="light blue",font=("Times New Roman",18))
        valbl.grid(row=1,column=0,padx=18,pady=25)

        self.value=tk.Entry(self.addFrame,width=18,font=("Times New Roman",15))
        self.value.grid(row=1,column=1,padx=10,pady=30)

        searchBtn=tk.Button(self.addFrame,text="Search",command=self.searchFun,bd=3,relief="raised",bg=self.color(250,150,230),font=("Arial",20),width=10)
        searchBtn.grid(row=5,column=0,columnspan=2,pady=30)
    #Database Search Form Logic
    def searchFun(self):
        opt=self.option.get()
        val=self.value.get()

        if opt=="rollno":
            rn=int(val)
            try:
                con,cur=dbFun()
                cur.execute("SELECT * FROM student where rollno=%s",(rn,))
                row=cur.fetchone()
                self.table.delete(*self.table.get_children())
                if row:
                    self.table.insert('',tk.END,values=row)
                else:
                    tk.messagebox.showinfo("Not Found","No Record Exist")
                self.addFrame.destroy()
                con.close()
            except Exception as e:
                tk.messagebox.showerror("Error",f"Error: {e}") 
        else:
            try:
                con,cur=dbFun()
                query=f"SELECT * FROM student where {opt}=%s "
                cur.execute(query,(val,))
                rows=cur.fetchall()
                self.table.delete(*self.table.get_children())
                if rows:
                    for row in rows:
                        self.table.insert('',tk.END,values=row)
                else:
                    tk.messagebox.showinfo("Not Found","No record exist")
                self.addFrame.destroy()
                con.close()
            except Exception as e:
                tk.messagebox.showerror("Error",f"Error: {e}")
    #Update Record Form GUI
    def updateFrameFun(self):
        self.addFrame=tk.Frame(self.root,bd=5,relief="ridge",bg="light blue")
        self.addFrame.place(width=self.width/4,height=self.height/2,x=self.width/3,y=150)

        oplbl=tk.Label(self.addFrame,text="Select",bg="light blue",font=("Times New Roman",18))
        oplbl.grid(row=0,column=0,padx=18,pady=20)

        self.option=ttk.Combobox(self.addFrame,width=17,values=("name","dept","sem","email","cgpa"),font=("Times New Roman",15))
        self.option.set("Select Option")
        self.option.grid(row=0,column=1,padx=10,pady=25)

        valbl=tk.Label(self.addFrame,text="New Value",bg="light blue",font=("Times New Roman",18))
        valbl.grid(row=1,column=0,padx=18,pady=25)

        self.value=tk.Entry(self.addFrame,width=18,font=("Times New Roman",15))
        self.value.grid(row=1,column=1,padx=10,pady=30)

        rnlbl=tk.Label(self.addFrame,text="Roll No",bg="light blue",font=("Times New Roman",18))
        rnlbl.grid(row=2,column=0,padx=18,pady=20)
        self.roll=tk.Entry(self.addFrame,width=18,font=("Times New Roman",15))
        self.roll.grid(row=2,column=1,padx=10,pady=30)

        searchBtn=tk.Button(self.addFrame,text="Update",command=self.updateFun,bd=3,relief="raised",bg=self.color(250,150,230),font=("Arial",20),width=10)
        searchBtn.grid(row=5,column=0,columnspan=2,pady=30)
    #Database Update Record Logic
    def updateFun(self):
        op=self.option.get()
        newval=self.value.get()
        rno=self.roll.get()
        rno=int(rno)
        
        try:
            con,cur=dbFun()
            query=f"UPDATE student set {op}=%s where rollno=%s"
            cur.execute(query,(newval,rno))
            con.commit()
            tk.messagebox.showinfo("Succes","Record Updated !")
            self.addFrame.destroy()
            cur.execute("select * from student where rollno=%s",(rno,))
            row=cur.fetchone()
            self.table.delete(*self.table.get_children())
            self.table.insert('',tk.END,values=row)
            con.close()
        except Exception as e:
            tk.messagebox.showerror("Error",f"Error:{e}")
root=tk.Tk()
obj=student(root)
root.mainloop()