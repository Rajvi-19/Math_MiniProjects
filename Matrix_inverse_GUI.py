from tkinter import *
#tab1
screen=Tk()
screen.title("MATRIX_INVERSE")
screen.geometry("370x180")
screen.minsize(368,180)
screen.configure(bg="#393943")
#tab1 button command
def matrix_inverse(order):
    screen.destroy()
    #tab2
    root=Tk()
    root.title("MATRIX_INVERSE")
    root.minsize(300,300)
    root.configure(bg="#393943")
    def rows(label,r):
        '''for entries and label'''
        Label(root,text=label,font="couriernew 20 bold",bg="#393943",fg="#E09F5A").grid(row=r,column=0,pady=5)
        var=StringVar()
        Entry(root,textvariable=var,font="couriernew 14 bold").grid(row=r,column=1,pady=5)
        return var
    #tab2 button command
    def matrix(*n):
        '''for finding inverse matrix [2x2][3x3]'''
        l=[]
        check=False
        for i in n:
            var=[int(j) for j in i.get().split(",")]
            l.append(var)
        #for 2x2
        if len(l[0])==2 and len(l[1])==2:
                if (det_m:=d_2(l))==0:
                    Label(root,text="Matrix Inverse is not possible.Because Determinat=0. ",font="couriernew 18 bold",bg="#393943",fg="#E09F5A").grid(row=4,columnspan=2)
                    check=True
                else:
                    l[0][0],l[1][1]=l[1][1],l[0][0]
                    l[0][1]=(-1)*l[0][1]
                    l[1][0]=(-1)*l[1][0]

                    mat=l
        #for 3x3
        elif len(l[0])==3 and len(l[1])==3:
            if (det_m:=d_3(l))==0:
                Label(root,text="Matrix Inverse is not possible.Because Determinat=0. ",font="couriernew 18 bold",bg="#393943",fg="#E09F5A").grid(row=5,columnspan=2)
                check=True
            else:
                #adj logic for 3x3
                l6=[]
                for i in l:
                    l2=l.copy()
                    b=l.index(i)
                    d=l2.pop(b)
                    done=get(l2,d)
                    l6.append(done)
                # for transpose of adj
                l5=[[0 for i in range(len(l))] for j in range(len(l))]
                    
                for i in range(len(l5)):
                    for j in range(len(l5[0])):
                        l5[j][i]=l6[i][j]
                #for -ve & +ve element    
                for i in range(1,len(l5)+1):
                    for j in range(1,len(l5[0])+1):
                        if (i+j)%2==0:
                            l5[i-1][j-1]=l5[i-1][j-1]*(1)
                        elif (i+j)%2!=0:
                            l5[i-1][j-1]=(l5[i-1][j-1]*(-1))

                mat=l5
        #invalid inputs
        else:
            Label(root,text="Enter 2 or 3 values in a row.",font="couriernew 18 bold",bg="#393943",fg="#E09F5A").grid(row=6,columnspan=2,pady=5)           
            check=True 
        #final o/p on tab3
        if  not check:
            #tab3
            top=Toplevel()
            top.geometry("500x200")
            top.minsize(500,200)
            top.configure(bg="#393943")
            Label(top,text="INVERSE MATRIX WILL BE:",font="courier 25 bold",bg="#393943",fg="#E09F5A").grid(row=0,columnspan=2)
            fact=f"1/{det_m}"
            Label(top,text=str(fact),font="TimesNewRoman 20 bold",bg="#393943",fg="#E09F5A").grid(row=1,rowspan=2,column=0)
            
            for i in range(1,len(mat)+1):
                Label(top,text=str(mat[i-1]),font="TimesNewRoman 20 bold",bg="#393943",fg="#E09F5A").grid(row=i,column=1)
            top.mainloop()
    #FUNCS FOR FINDING MATRIX
    def d3_2(a):
        '''determinat for 3x3 [2x2]'''
        return (a[0]*a[3])-(a[1]*a[2])
    def d_2(a):
        '''determinat 2x2'''
        return (a[0][0]*a[1][1])-(a[0][1]*a[1][0])
    def d_3(l):
            '''determinant for 3x3'''
            for i in range(0,len(l)):
                for j in range(0,len(l[i]),3):
                    s=l[0][0]*((l[1][1]*l[2][2])-(l[1][2]*l[2][1]))
                    d=l[0][1]*((l[1][0]*l[2][2])-(l[1][2]*l[2][0]))
                    e=l[0][2]*((l[1][0]*l[2][1])-(l[1][1]*l[2][0]))
            return s-d+e    
    def get(l1,c):
        '''getting adj for 3x3'''
        l4=[]
        for i in range(len(c)):
            l3=[]
            l5=[]
            for j,k in enumerate(l1[0]):
                if i==j:
                    continue
                else:
                    l3.append(k)
            for j,k in enumerate(l1[1]):
                if i==j:
                    continue
                else:
                    l3.append(k)
            l4.append(d3_2(l3))
        return l4
    
    if order==2:
        #label &button tab2 2x2
        Label(root,text="MATRIX INVERSE",font="courier 30 bold",bg="#E09F5A",border=1,relief=SUNKEN,padx=20).grid(columnspan=2,pady=10)
        r1=rows("ROW1: ",1)
        r2=rows("ROW2: ",2)
        Button(root,command=lambda :matrix(r1,r2),text="FIND",padx=40,bg="#E09F5A",font="courier 15 bold").grid(row=3,columnspan=2,pady=5)  
    else:
        #label &button tab2 3x3
        Label(root,text="MATRIX INVERSE",font="courier 30 bold",bg="#E09F5A",border=1,relief=SUNKEN,padx=20).grid(columnspan=2,pady=10)
        r1=rows("ROW1: ",1)
        r2=rows("ROW2: ",2)
        r3=rows("ROW3: ",3)
        Button(root,command=lambda:matrix(r1,r2,r3),text="FIND",padx=30,pady=5,font="comics 15 bold").grid(row=4,columnspan=2) 
     
    root.mainloop()
#label tab1
Label(screen,text="MATRIX INVERSE",font="TimesNewRoman 30 normal",border=0,bg="#E09F5A",relief=SUNKEN,padx=20).grid(columnspan=2,pady=10)
#Button tab1
Button(screen,command= lambda n=2 : matrix_inverse(n),text="2x2",font="TimesNewRoman 20 normal",padx=40,bg="#E09F5A",border=2).grid(row=1,column=0,padx="24",pady="10")
Button(screen,command= lambda n=3 : matrix_inverse(n),text="3x3",font="TimesNewRoman 20 normal",padx=40,bg="#E09F5A",border=2).grid(row=1,column=1,padx="24",pady="10")
screen.mainloop()
