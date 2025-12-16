from math import *
import tkinter as tk
import customtkinter as ctk
def calculater():
    
    def button_click(value):
        if (Entry.get("1.0","end")).strip()=="Error":
            Entry.delete("1.0","end")
            current=''
            new_value=current+value
            Entry.insert("1.0", new_value)
        else:
            current = Entry.get("1.0","end-1c")
            Entry.delete("1.0", "end")
            new_value=current+value
            Entry.insert("1.0", new_value)


    def clear():
       Entry.delete("1.0","end")
       filler.set("")

    def backspace():
        current = Entry.get("1.0","end-1c")
        Entry.delete("1.0","end")
        new_value=int(current[:-1])
        Entry.insert("1.0",new_value)

    def calculate():
        filler.set(Entry.get("1.0","end-1c"))
        try:
            result = str(round(eval(Entry.get("1.0","end-1c")),4))
            Entry.delete("1.0","end")
            Entry.insert("1.0", result)
        except Exception:
            Entry.delete("1.0","end")
            Entry.insert("1.0", "Error")

    
    def together():
        def order2():
            import numpy as np
            def roots():
                if int(e1.get())==0:
                    try:
                        a=(int(e1.get()))
                        b=(int(e2.get()))
                        c=(int(e3.get()))
                        import numpy as np
                        coeff=[a,b,c]
                        ans=np.roots(coeff)
                        k1=[r1var,r2var]
                        z1=0
                        for i in k1:
                            i.set(ans[z1])
                            z1+=1
                    except IndexError:
                        print("a VALUE WOUDN'T BE ZERO")
                else:
                    try:
                        a=(int(e1.get()))
                        b=(int(e2.get()))
                        c=(int(e3.get()))
                        import numpy as np
                        coeff=[a,b,c]
                        ans=np.roots(coeff)
                        k1=[r1var,r2var]
                        z1=0
                        for i in k1:
                            i.set(ans[z1])
                            z1+=1
                    except ValueError:
                        k1=[r1var,r2var]
                        z1=0
                        for i in k1:
                            i.set("Check Your Values")
                            z1+=1
            def backtocalci():
                root.destroy()
                root1.deiconify()
            



            root1.withdraw()    
            root=tk.Toplevel()
            root.geometry("575x444")
            root.title(" Quadratic Equation Solver ")
            root.config(bg="#f6ff00")
            l1=tk.Label(root,text="Compare your equation with this equation ax^2+bx+c=0\n fill the a,b and c value. ",font="arial 14 bold",bg="#fffb00",width=50,pady=20,padx=25).grid(row=0,column=3)
            l2=tk.Label(root,text="Enter the value of a:",font="arial 10 bold",bg="#f6ff00").grid(row=1,column=1)
            l3=tk.Label(root,text="Enter the value of b:",font="arial 10 bold",bg="#f6ff00").grid(row=2,column=1)
            l4=tk.Label(root,text="Enter the value of c:",font="arial 10 bold",bg="#f6ff00").grid(row=3,column=1)
            l5=tk.Label(root,text="FIRST ROOT",font="arial 10 bold",bg="#f6ff00").grid(row=5,column=1)
            l6=tk.Label(root,text="SECOND ROOT",font="arial 10 bold",bg="#f6ff00").grid(row=6,column=1)
            b1=tk.Button(root,text="Submit",font="arial 10 bold",command=roots).grid(row=4,column=2)
            b2=tk.Button(root,text="Back To Claculater",font="arial 18",fg="white",bg="#ff0000",command=backtocalci).grid(row=7,column=3)
            e1=tk.Entry(root)
            e2=tk.Entry(root)
            e3=tk.Entry(root)

            r1var=tk.StringVar()
            r2var=tk.StringVar()
            
            er1=tk.Entry(root,textvariable=r1var,width=35).grid(row=5,column=2)
            er2=tk.Entry(root,textvariable=r2var,width=35).grid(row=6,column=2)
            



            e1.grid(row=1,column=2)
            e2.grid(row=2,column=2)
            e3.grid(row=3,column=2)
            root.mainloop()

        def order3():
            def backtocalci():
                root3.destroy()
                root1.deiconify()
            def roots():
                import numpy as np
                p=int(e1.get())
                q=int(e2.get())
                r=int(e3.get())
                s=int(e4.get())
                coeff = [p,q, r, s] 
                ans = np.roots(coeff)
                k=[r1var,r2var,r3var]
                z=0
                for i in k:
                    i.set(ans[z])
                    z+=1

            root3=tk.Toplevel()
            root1.withdraw()    
            root3.geometry("575x444")
            root3.title("CUBIC EQATION SOLVER")
            root3.config(bg="#f6ff00")
            l1=tk.Label(root3,text="Compare your equation with this equation ax^2+bx+c=0\n fill the a,b and c value. ",font="arial 14 bold",bg="#fffb00",width=50,pady=20,padx=25).grid(row=0,column=3)
            l2=tk.Label(root3,text="Enter the value of a:",font="arial 10 bold",bg="#f6ff00").grid(row=1,column=1)
            l3=tk.Label(root3,text="Enter the value of b:",font="arial 10 bold",bg="#f6ff00").grid(row=2,column=1)
            l4=tk.Label(root3,text="Enter the value of c:",font="arial 10 bold",bg="#f6ff00").grid(row=3,column=1)
            l5=tk.Label(root3,text="Enter the value of d:",font="arial 10 bold",bg="#f6ff00").grid(row=4,column=1)
            l6=tk.Label(root3,text="FIRST ROOT",font="arial 10 bold",bg="#f6ff00").grid(row=6,column=1)
            l7=tk.Label(root3,text="SECOND ROOT",font="arial 10 bold",bg="#f6ff00").grid(row=7,column=1)
            l7=tk.Label(root3,text="THIRD ROOT",font="arial 10 bold",bg="#f6ff00").grid(row=8,column=1)
            b1=tk.Button(root3,text="Submit",font="arial 10 bold",command=roots).grid(row=5,column=2)
            b2=tk.Button(root3,text="Back To Claculater",font="arial 18",fg="white",bg="#ff0000",command=backtocalci).grid(row=7,column=3)
            e1=tk.Entry(root3)
            e2=tk.Entry(root3)
            e3=tk.Entry(root3)
            e4=tk.Entry(root3)

            e1.grid(row=1,column=2)
            e2.grid(row=2,column=2)
            e3.grid(row=3,column=2)
            e4.grid(row=4,column=2)

            r1var=tk.StringVar()
            r2var=tk.StringVar()
            r3var=tk.StringVar()
            
            er1=tk.Entry(root3,textvariable=r1var,width=45).grid(row=6,column=2)
            er2=tk.Entry(root3,textvariable=r2var,width=45).grid(row=7,column=2)
            er3=tk.Entry(root3,textvariable=r3var,width=45).grid(row=8,column=2)
        q=tk.Toplevel()
        q.title("QUADRATIC OR CUBIC")
        q.geometry("433x222")
        # q.resizable(width=False,height=False)
        l1=tk.Label(q,text="Choose The Equation Type",bg="#00ffea",font="arial 14 bold")
        l1.pack(pady=10)
        b1=ctk.CTkButton(q,text="Quadratic Equation",font=("arial",10),fg_color="#00ffea",text_color="black",hover_color="#0999A0",command=order2).pack(pady=15)
        b2=ctk.CTkButton(q,text="Cubic Equation",font=("arial",10),fg_color="#00ffea",text_color="black",hover_color="#0999A0",command=order3).pack(pady=15)
        q.config(bg="#99fff6")


        
    def choicet():

    
        root2=tk.Toplevel()
        
        root2.config(bg="#00ffea")
        def degree():
            
            def btc():
                t.destroy()
                root2.destroy()
                

            def sinf():
                try:    
                    a=float(esine.get()) 
                    if a>360:                        
                        a1=a%360
                        a1=sin(radians(a))
                        esinansvar.set(round(a1,4))
                    else:
                        a1=sin(radians(a))
                        esinansvar.set(round(a1,4))
                except ValueError:
                    esinansvar.set("invalid input")    
            def cosf():
                try:
                    b=radians(float(ecos.get()))
                    b1=cos(b)
                    ecosansvar.set(round(b1,4))
                except ValueError:
                    ecosansvar.set("invalid input")
            def tanf():
                try:
                    c=float(etan.get())
                    if c>360:
                        c1=c%360
                        if c1 % 90==0 or c1 %270==0:
                            etanansvar.set("infinity")
                        else:
                            c2=(tan(radians(c1)))
                            etanansvar.set(round(c2,4))
                    elif c==360:
                        etanansvar.set(0)
                        
                    else:
                        if c == 90 or c==270:
                            etanansvar.set("infinity")
                        else:
                            c2=(tan(radians(c)))
                            etanansvar.set(round(c2,4))
                except ValueError:
                    etanansvar.set("invalid input")
            def cosecf():
                try:
                    d=float(ecosec.get())
                    if d>=360:    
                        if d%180==0:
                            ecosecansvar.set("infinity")
                        else:
                            d1=d%360
                            d2=(1/sin(radians(d1)))
                            ecosecansvar.set(round(d2,4))
                    else:
                        if d==0 or d==180:
                            ecosecansvar.set("infinity")
                        else:
                            d1=(1/sin(radians(d)))
                            ecosecansvar.set(round(d1,4))
                except ValueError:
                    ecosecansvar.set("invalid input")
            def secf():
                try:
                    e=float(esec.get())
                    if e>360:
                        if e%360==90 or e%360==270:
                            esecansvar.set("infinity")
                        else:
                            e1=e%360
                            e2=(1/cos(radians(e1)))
                            esecansvar.set(round(round(e2,4)))
                    else:
                        if e==90 or e==270:
                            esecansvar.set("infinity")
                        else:
                            e2=(1/cos(radians(e)))
                            esecansvar.set(round(round(e2,4)))  
                except ValueError:
                    esecansvar.set("invalid input")
            def cotf():
                try:
                    f=float(ecot.get())
                    if f>=360:
                        if f%360==0 or f%360==180:
                            ecotansvar.set("infinity")
                        else:
                            f1=f%360
                            f2=(1/tan(radians(f1)))
                            ecotansvar.set(f2)
                    else:
                        if f==0 or f==180:
                            ecotansvar.set("infinity")
                        else:
                            f1=(1/tan(radians(f)))
                            ecotansvar.set(round(f1,4))
                except ValueError:
                    ecotansvar.set("invalid input")

            
            t=tk.Toplevel()
            t.geometry("1200x344")
            t.config(bg="#fffb00")
            t.resizable(width=True,height=False)
            t.title(" tr ")

            l1=tk.Label(t,text="Welcome to trigonometric world ! ",font="arial 14 bold",bg="lightgreen",width=50,pady=20,padx=100)
            l1.grid(row=0,column=2,columnspan=3, sticky="we", padx=10, pady=10)
            lsine=tk.Label(t,text="sin(x)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=2,column=1)
            lcos=tk.Label(t,text="cos(x)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=3,column=1)
            ltan=tk.Label(t,text="tan(x)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=4,column=1)
            lcosec=tk.Label(t,text="cosec(x)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=5,column=1)
            lsec=tk.Label(t,text="sec(x)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=6,column=1)
            lcot=tk.Label(t,text="cot(x)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=7,column=1) 
            


            tsin=tk.Label(t,text="enter the value of x :",font="arial 14 bold",bg="#fffb00").grid(row=2,column=2)
            tcos=tk.Label(t,text="enter the value of x :",font="arial 14 bold",bg="#fffb00").grid(row=3,column=2)
            ttan=tk.Label(t,text="enter the value of x :",font="arial 14 bold",bg="#fffb00").grid(row=4,column=2)
            tcosec=tk.Label(t,text="enter the value of x :",font="arial 14 bold",bg="#fffb00").grid(row=5,column=2)
            tsec=tk.Label(t,text="enter the value of x :",font="arial 14 bold",bg="#fffb00").grid(row=6,column=2)
            tcot=tk.Label(t,text="enter the value of x :",font="arial 14 bold",bg="#fffb00").grid(row=7,column=2)
            





            bt1=tk.Button(t,text="submit",command=sinf).grid(row=2,column=4)
            bt2=tk.Button(t,text="submit",command=cosf).grid(row=3,column=4)
            bt3=tk.Button(t,text="submit",command=tanf).grid(row=4,column=4)
            bt4=tk.Button(t,text="submit",command=cosecf).grid(row=5,column=4)
            bt5=tk.Button(t,text="submit",command=secf).grid(row=6,column=4)
            bt6=tk.Button(t,text="submit",command=cotf).grid(row=7,column=4)


            bt7=tk.Button(t,text="back to calculater",font="arial 12 bold",bg="red",command=btc).grid(row=15,column=4)

            esinevar=tk.StringVar()
            ecosvar=tk.StringVar()
            etanvar=tk.StringVar()
            ecosecvar=tk.StringVar()
            esecvar=tk.StringVar()
            ecotvar=tk.StringVar()



            esine=tk.Entry(t,textvariable=esinevar,font="arial 10",width=6)
            esine.grid(row=2,column=3)
            ecos=tk.Entry(t,textvariable=ecosvar,font="arial 10",width=6)
            ecos.grid(row=3,column=3)
            etan=tk.Entry(t,textvariable=etanvar,font="arial 10",width=6)
            etan.grid(row=4,column=3)
            ecosec=tk.Entry(t,textvariable=ecosecvar,font="arial 10",width=6)
            ecosec.grid(row=5,column=3)
            esec=tk.Entry(t,textvariable=esecvar,font="arial 10",width=6)
            esec.grid(row=6,column=3)
            ecot=tk.Entry(t,textvariable=ecotvar,font="arial 10",width=6)
            ecot.grid(row=7,column=3)


            
            lsinans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=2,column=5)
            lcosans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=3,column=5)
            ltanans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=4,column=5)
            lcosecans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=5,column=5)
            lsecans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=6,column=5)
            lcotans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=7,column=5)



            esinansvar=tk.StringVar()
            ecosansvar=tk.StringVar()
            etanansvar=tk.StringVar()
            ecosecansvar=tk.StringVar()
            esecansvar=tk.StringVar()
            ecotansvar=tk.StringVar()



            esinans=tk.Entry(t,textvariable=esinansvar)
            esinans.grid(row=2,column=6)
            ecosans=tk.Entry(t,textvariable=ecosansvar)
            ecosans.grid(row=3,column=6)
            etanans=tk.Entry(t,textvariable=etanansvar)
            etanans.grid(row=4,column=6)
            ecosecans=tk.Entry(t,textvariable=ecosecansvar)
            ecosecans.grid(row=5,column=6)
            esecans=tk.Entry(t,textvariable=esecansvar)
            esecans.grid(row=6,column=6)
            ecotans=tk.Entry(t,textvariable=ecotansvar)
            ecotans.grid(row=7,column=6)


            t.mainloop()
            degree()

        def radian():
            
            def btc():
                t.destroy()
                root2.destroy()
                
            

            def sinf():
                try:
                    a = float(esine.get())
                    result = sin(a)
                    esinansvar.set(round(result, 4))
                except ValueError:
                    esinansvar.set("invalid input")
            def cosf():
                try:
                    b = float(ecos.get())
                    result = cos(b)
                    ecosansvar.set(round(result, 4))
                except ValueError:
                    ecosansvar.set("invalid input")
            def tanf():
                try:
                    c = float(etan.get())
                    if cos(c) == 0:
                        etanansvar.set("infinity")
                    else:
                        result = tan(c)
                        etanansvar.set(round(result, 4))
                except ValueError:
                    etanansvar.set("invalid input")

            def cosecf():
                try:
                    d = float(ecosec.get())
                    if sin(d) == 0:
                        ecosecansvar.set("infinity")
                    else:
                        result = 1 / sin(d)
                        ecosecansvar.set(round(result, 4))
                except ValueError:
                    ecosecansvar.set("invalid input")

            def secf():
                try:
                    e = float(esec.get())
                    if cos(e) == 0:
                        esecansvar.set("infinity")
                    else:
                        result = 1 / cos(e)
                        esecansvar.set(round(result, 4))
                except ValueError:
                    esecansvar.set("invalid input")

            def cotf():
                try:
                    f = float(ecot.get())
                    if sin(f) == 0:
                        ecotansvar.set("infinity")
                    else:
                        result = 1 / tan(f)
                        ecotansvar.set(round(result, 4))
                except ValueError:
                    ecotansvar.set("invalid input")

        
            t=tk.Toplevel()
            t.geometry("1200x344")
            t.config(bg="#fffb00")
            t.resizable(width=True,height=False)
            t.title(" tr ")

            l1=tk.Label(t,text="Welcome to trigonometric world ! ",font="arial 14 bold",bg="lightgreen",width=50,pady=20,padx=100)
            l1.grid(row=0,column=2,columnspan=3, sticky="we", padx=10, pady=10)
            lsine=tk.Label(t,text="sin(x)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=2,column=1)
            lcos=tk.Label(t,text="cos(x)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=3,column=1)
            ltan=tk.Label(t,text="tan(x)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=4,column=1)
            lcosec=tk.Label(t,text="cosec(x)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=5,column=1)
            lsec=tk.Label(t,text="sec(x)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=6,column=1)
            lcot=tk.Label(t,text="cot(x)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=7,column=1) 
            

            tsin=tk.Label(t,text="enter the value of x :",font="arial 14 bold",bg="#fffb00").grid(row=2,column=2)
            tcos=tk.Label(t,text="enter the value of x :",font="arial 14 bold",bg="#fffb00").grid(row=3,column=2)
            ttan=tk.Label(t,text="enter the value of x :",font="arial 14 bold",bg="#fffb00").grid(row=4,column=2)
            tcosec=tk.Label(t,text="enter the value of x :",font="arial 14 bold",bg="#fffb00").grid(row=5,column=2)
            tsec=tk.Label(t,text="enter the value of x :",font="arial 14 bold",bg="#fffb00").grid(row=6,column=2)
            tcot=tk.Label(t,text="enter the value of x :",font="arial 14 bold",bg="#fffb00").grid(row=7,column=2)
            


            bt1=tk.Button(t,text="submit",command=sinf).grid(row=2,column=4)
            bt2=tk.Button(t,text="submit",command=cosf).grid(row=3,column=4)
            bt3=tk.Button(t,text="submit",command=tanf).grid(row=4,column=4)
            bt4=tk.Button(t,text="submit",command=cosecf).grid(row=5,column=4)
            bt5=tk.Button(t,text="submit",command=secf).grid(row=6,column=4)
            bt6=tk.Button(t,text="submit",command=cotf).grid(row=7,column=4)


            bt7=tk.Button(t,text="back to calculater",font="arial 12 bold",bg="red",command=btc).grid(row=15,column=4)

            esinevar=tk.StringVar()
            ecosvar=tk.StringVar()
            etanvar=tk.StringVar()
            ecosecvar=tk.StringVar()
            esecvar=tk.StringVar()
            ecotvar=tk.StringVar()


            esine=tk.Entry(t,textvariable=esinevar,font="arial 10",width=6)
            esine.grid(row=2,column=3)
            ecos=tk.Entry(t,textvariable=ecosvar,font="arial 10",width=6)
            ecos.grid(row=3,column=3)
            etan=tk.Entry(t,textvariable=etanvar,font="arial 10",width=6)
            etan.grid(row=4,column=3)
            ecosec=tk.Entry(t,textvariable=ecosecvar,font="arial 10",width=6)
            ecosec.grid(row=5,column=3)
            esec=tk.Entry(t,textvariable=esecvar,font="arial 10",width=6)
            esec.grid(row=6,column=3)
            ecot=tk.Entry(t,textvariable=ecotvar,font="arial 10",width=6)
            ecot.grid(row=7,column=3)


            
            lsinans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=2,column=5)
            lcosans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=3,column=5)
            ltanans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=4,column=5)
            lcosecans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=5,column=5)
            lsecans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=6,column=5)
            lcotans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=7,column=5)

        

            esinansvar=tk.StringVar()
            ecosansvar=tk.StringVar()
            etanansvar=tk.StringVar()
            ecosecansvar=tk.StringVar()
            esecansvar=tk.StringVar()
            ecotansvar=tk.StringVar()


            esinans=tk.Entry(t,textvariable=esinansvar)
            esinans.grid(row=2,column=6)
            ecosans=tk.Entry(t,textvariable=ecosansvar)
            ecosans.grid(row=3,column=6)
            etanans=tk.Entry(t,textvariable=etanansvar)
            etanans.grid(row=4,column=6)
            ecosecans=tk.Entry(t,textvariable=ecosecansvar)
            ecosecans.grid(row=5,column=6)
            esecans=tk.Entry(t,textvariable=esecansvar)
            esecans.grid(row=6,column=6)
            ecotans=tk.Entry(t,textvariable=ecotansvar)
            ecotans.grid(row=7,column=6)
        def arct():
            def btc():
                t.destroy()
                root2.destroy()
                
            def asinf():
                try:
                    A = float(easine.get())
                    if -1 <= A <= 1:
                        aa = asin(A)
                        easinansvar.set(round(degrees(aa), 4))
                        easinansvarrad.set(round(aa, 4))
                    else:
                        easinansvar.set("domain error")
                        easinansvarrad.set("domain error")
                except ValueError:
                    easinansvar.set("invalid input")
                    easinansvarrad.set("invalid input")

            def acosf():
                try:
                    B = float(eacos.get())
                    if -1 <= B <= 1:
                        ab = acos(B)
                        eacosansvar.set(round(degrees(ab), 4))
                        eacosansvarrad.set(round(ab, 4))
                    else:
                        eacosansvar.set("domain error")
                        eacosansvarrad.set("domain error")
                except ValueError:
                    eacosansvar.set("invalid input")
                    eacosansvarrad.set("invalid input")

            def atanf():
                try:
                    C = float(eatan.get())
                    ac = atan(C)
                    eatanansvar.set(round(degrees(ac), 4))
                    eatanansvarrad.set(round(ac, 4))
                except ValueError:
                    eatanansvar.set("invalid input")
                    eatanansvarrad.set("invalid input")
            def acosecf():
                try:
                    D = float(eacosec.get())
                    if abs(D) >= 1:
                        ad = asin(1/D)
                        eacosecansvar.set(round(degrees(ad), 4))
                        eacosecansvarrad.set(round(ad, 4))
                    else:
                        eacosecansvar.set("domain error")
                        eacosecansvarrad.set("domain error")
                except ValueError:
                    eacosecansvar.set("invalid input")
                    eacosecansvarrad.set("invalid input")
            

            def asecf():
                try:
                    E = float(easec.get())
                    if abs(E) >= 1:
                        ae = acos(1/E)
                        easecansvar.set(round(degrees(ae), 4))
                        easecansvarrad.set(round(ae, 4))
                    else:
                        easecansvar.set("domain error")
                        easecansvarrad.set("domain error")
                except ValueError:
                    easecansvar.set("invalid input")
                    easecansvarrad.set("invalid input")

            def acotf():
                try:
                    F = float(eacot.get())
                    if F != 0:
                        af = atan(1/F)
                        eacotansvar.set(round(degrees(af), 4))
                        eacotansvarrad.set(round(af, 4))
                    else:
                        eacotansvar.set("undefined")
                        eacotansvarrad.set("undefined")
                except ValueError:
                    eacotansvar.set("invalid input")
                    eacotansvarrad.set("invalid input")
            
            t=tk.Toplevel()
            t.geometry("1000x344")
            t.config(bg="#fffb00")
            t.resizable(width=True,height=False)
            t.title(" Trigonometry ")

            l1=tk.Label(t,text="Welcome to trigonometric world ! ",font="arial 14 bold",bg="lightgreen",width=25,pady=20,padx=50)
            l1.grid(row=0,column=2,columnspan=3, sticky="we", padx=10, pady=10)

            ladegree=tk.Label(t,text="ANSWER IN DEGREES",font="arial 8 bold",bg="#ffae00").grid(row=0,column=6)
            laRADIAN=tk.Label(t,text="ANSWER IN RADIANS",font="arial 8 bold",bg="#ffae00").grid(row=0,column=7)
            lasine=tk.Label(t,text="sin⁻¹(y)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=9,column=1)
            lacos=tk.Label(t,text="cos⁻¹(y)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=10,column=1)
            latan=tk.Label(t,text="tan⁻¹(y)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=11,column=1)
            lacosec=tk.Label(t,text="cosec⁻¹(y)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=12,column=1)
            lasec=tk.Label(t,text="sec⁻¹(y)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=13,column=1)
            lacot=tk.Label(t,text="cot⁻¹(y)",font="arial 14 bold",fg="blue",bg="#fffb00").grid(row=14,column=1) 


        
            tasin=tk.Label(t,text="enter the value of y :",font="arial 14 bold",bg="#fffb00").grid(row=9,column=2)
            tacos=tk.Label(t,text="enter the value of y :",font="arial 14 bold",bg="#fffb00").grid(row=10,column=2)
            tatan=tk.Label(t,text="enter the value of y :",font="arial 14 bold",bg="#fffb00").grid(row=11,column=2)
            tacosec=tk.Label(t,text="enter the value of y :",font="arial 14 bold",bg="#fffb00").grid(row=12,column=2)
            tasec=tk.Label(t,text="enter the value of y :",font="arial 14 bold",bg="#fffb00").grid(row=13,column=2)
            tacot=tk.Label(t,text="enter the value of y :",font="arial 14 bold",bg="#fffb00").grid(row=14,column=2)

            
            twarning2=tk.Label(t,text="y must be in integer",font="arial 14 bold",fg="black",bg="red").grid(row=15,column=1)



            bat1=tk.Button(t,text="submit",command=asinf).grid(row=9,column=4)
            bat2=tk.Button(t,text="submit",command=acosf).grid(row=10,column=4)
            bat3=tk.Button(t,text="submit",command=atanf).grid(row=11,column=4)
            bat4=tk.Button(t,text="submit",command=acosecf).grid(row=12,column=4)
            bat5=tk.Button(t,text="submit",command=asecf).grid(row=13,column=4)
            bat6=tk.Button(t,text="submit",command=acotf).grid(row=14,column=4)
            bt7=tk.Button(t,text="back to calculater",font="arial 12 bold",bg="red",command=btc).grid(row=15,column=4)


            easinevar=tk.StringVar()
            eacosvar=tk.StringVar()
            eatanvar=tk.StringVar()
            eacosecvar=tk.StringVar()
            easecvar=tk.StringVar()
            eacotvar=tk.StringVar()

            easinevarrad=tk.StringVar()
            eacosvarrad=tk.StringVar()
            eatanvarrad=tk.StringVar()
            eacosecvarrad=tk.StringVar()
            easecvarrad=tk.StringVar()
            eacotvarrad=tk.StringVar()


            easine=tk.Entry(t,textvariable=easinevar,font="arial 10",width=6)
            easine.grid(row=9,column=3)
            eacos=tk.Entry(t,textvariable=eacosvar,font="arial 10",width=6)
            eacos.grid(row=10,column=3)
            eatan=tk.Entry(t,textvariable=eatanvar,font="arial 10",width=6)
            eatan.grid(row=11,column=3)
            eacosec=tk.Entry(t,textvariable=eacosecvar,font="arial 10",width=6)
            eacosec.grid(row=12,column=3)
            easec=tk.Entry(t,textvariable=easecvar,font="arial 10",width=6)
            easec.grid(row=13,column=3)
            eacot=tk.Entry(t,textvariable=eacotvar,font="arial 10",width=6)
            eacot.grid(row=14,column=3)




            lasinans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=9,column=5)
            lacosans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=10,column=5)
            latanans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=11,column=5)
            lacosecans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=12,column=5)
            lasecans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=13,column=5)
            lacotans=tk.Label(t,text="ANSWER",font="arial 10 bold",bg="#fffb00").grid(row=14,column=5)


            easinansvar=tk.StringVar()
            eacosansvar=tk.StringVar()
            eatanansvar=tk.StringVar()
            eacosecansvar=tk.StringVar()
            easecansvar=tk.StringVar()
            eacotansvar=tk.StringVar()

            easinansvarrad=tk.StringVar()
            eacosansvarrad=tk.StringVar()
            eatanansvarrad=tk.StringVar()
            eacosecansvarrad=tk.StringVar()
            easecansvarrad=tk.StringVar()
            eacotansvarrad=tk.StringVar()



            easinans=tk.Entry(t,textvariable=easinansvar)
            easinans.grid(row=9,column=6)
            eacosans=tk.Entry(t,textvariable=eacosansvar)
            eacosans.grid(row=10,column=6)
            eatanans=tk.Entry(t,textvariable=eatanansvar)
            eatanans.grid(row=11,column=6)
            eacosecans=tk.Entry(t,textvariable=eacosecansvar)
            eacosecans.grid(row=12,column=6)
            easecans=tk.Entry(t,textvariable=easecansvar)
            easecans.grid(row=13,column=6)
            eacotans=tk.Entry(t,textvariable=eacotansvar)
            eacotans.grid(row=14,column=6)

            easinans=tk.Entry(t,textvariable=easinansvarrad)
            easinans.grid(row=9,column=7)
            eacosans=tk.Entry(t,textvariable=eacosansvarrad)
            eacosans.grid(row=10,column=7)
            eatanans=tk.Entry(t,textvariable=eatanansvarrad)
            eatanans.grid(row=11,column=7)
            eacosecans=tk.Entry(t,textvariable=eacosecansvarrad)
            eacosecans.grid(row=12,column=7)
            easecans=tk.Entry(t,textvariable=easecansvarrad)
            easecans.grid(row=13,column=7)
            eacotans=tk.Entry(t,textvariable=eacotansvarrad)
            eacotans.grid(row=14,column=7)
            
            t.mainloop()
                
                
            arct()

        root2.geometry("433x222")
        root2.resizable(width=False,height=False)
        root2.title("Degree OR Radian")
        lab1=tk.Label(root2,text="Which type of value you want to enter.",font="arial 12 bold",bg="#00ffea",pady=10,padx=20)
        lab1.grid(row=0,column=20)
        lab2=tk.Label(root2,text="If you want go for inverse trigonometric function \n try this.",font="arial 12 bold",bg="#00ffea",pady=10,padx=20)
        lab2.grid(row=7,column=20)
        rbt1=tk.Button(root2,text="degree",font="arial 8",bg="#00ffea",command=degree)
        rbt1.grid(row=2,column=20)

        rbt2=tk.Button(root2,text="radian",font="arial 10",bg="#00ffea",command=radian,pady=5)
        rbt2.grid(row=3,column=20)
        rbt3=tk.Button(root2,text="Inverse\n trigonometry\n functions",font="arial 8",bg="#00ffea",command=arct)
        rbt3.grid(row=9,column=20)

        root1.mainloop()

    
    def log10o():
        try:
            ans=log10(int(logvar.get()))
            logvarans.set(round(ans,4))
        except ValueError:
            logvarans.set("invalid input")
            
    def logeo():
        from math import log
        try:
            ans=(int(logevar.get()))
            ans1=log(ans)
            logevarans.set(round(ans1,4))
        except ValueError:
            logevarans.set("invalid input")

    def expo():
        try:
            eans=round(exp(int(expvar.get())),4)
            expvarans.set(eans)
        except ValueError:
            expvarans.set("invalid input")
    # def sqrt1():
    #     Entry.insert("sqrt()","tk.END")
    
    root1 = tk.Tk()
    root1.title("Simple Calculator")
    root1.geometry("1220x620")
    # root1.resizable(False, False)
    root1.configure(bg="#1E1E1E")

    filler=tk.StringVar()
    entry=tk.Entry(root1,textvariable=filler,font=("Arial Rounded MT Bold", 24), width=20, borderwidth=8,relief="flat", bg="#3a3a5a", fg="white", insertbackground="white")
    entry.grid(row=0,column=0,columnspan=4, ipadx=8, ipady=8, pady=10, padx=10)
    
    Entry = tk.Text(root1, font=("Arial Rounded MT Bold", 24), height=1.5, width=20, borderwidth=8,relief="flat", bg="#3a3a5a", fg="white", insertbackground="white")
    Entry.grid(row=1, column=0, columnspan=4, ipadx=8, ipady=8, pady=10, padx=10)

    expvar=tk.StringVar()
    logvar=tk.StringVar()
    expvarans=tk.StringVar()
    logvarans=tk.StringVar()

    eexpans=tk.Entry(root1,textvariable=expvarans,width=12).grid(row=2, column=9, padx=5, pady=5)
    logans=tk.Entry(root1,textvariable=logvarans,width=12).grid(row=3, column=9, padx=5, pady=5)
    eexp=tk.Entry(root1,textvariable=expvar,width=5)
    log=tk.Entry(root1,textvariable=logvar,width=5)
    log.grid(row=3, column=7, padx=5, pady=5)
    eexp.grid(row=2, column=7, padx=5, pady=5)

    logevar=tk.StringVar()
    logevarans=tk.StringVar()

    loge1=tk.Entry(root1,textvariable=logevar,width=5)
    loge1.grid(row=4, column=7, padx=5, pady=5)
    loge2=tk.Entry(root1,textvariable=logevarans,width=12)
    loge2.grid(row=4, column=9, padx=5, pady=5)

    
    def s():
        root1.config(bg="#ffffff")
        
        for w in root1.winfo_children():

            if isinstance(w,tk.Text):
                w.config(bg="white",fg="black",relief="solid",borderwidth=5)

            if isinstance(w, ctk.CTkButton):
                w.configure(fg_color="#f1ebeb",hover_color="#d9d2d2",text_color="black",border_color="black",border_width=4,corner_radius=6)


            if isinstance(w,tk.Label):
                w.config(bg="lightgrey",fg="black",relief="groove",borderwidth=4)

            if isinstance(w,tk.Entry):
                w.config(bg="white",fg="black",relief="groove",borderwidth=4)

    def g():
        root1.config(bg="#bbf09b")
        
        for w in root1.winfo_children():

            if isinstance(w,tk.Text):
                w.config(bg="#c5e5b1",fg="black",relief="solid",borderwidth=5)

            if isinstance(w, ctk.CTkButton):
                w.configure(fg_color="#90e65b",hover_color="#7bc24e",text_color="black",border_color="black",border_width=4,corner_radius=6)

            if isinstance(w,tk.Label):
                w.config(bg="#99ff5a",fg="black",relief="groove",borderwidth=4)

            if isinstance(w,tk.Entry):
                w.config(bg="#c5e5b1",fg="black",relief="groove",borderwidth=4)
    def r():
        root1.config(bg="#ef0808")
        
        for w in root1.winfo_children():

            if isinstance(w,tk.Text):
                w.config(bg="#f34949",fg="black",relief="solid",borderwidth=5)

            if isinstance(w, ctk.CTkButton):
                w.configure(fg_color="#f33a3a",hover_color="#d62f2f",text_color="black",border_color="black",border_width=4,corner_radius=6)

            if isinstance(w,tk.Label):
                w.config(bg="#ff5a5a",fg="black",relief="groove",borderwidth=4)

            if isinstance(w,tk.Entry):
                w.config(bg="#f34949",fg="black",relief="groove",borderwidth=4)



                

    mainmenu=tk.Menu(root1)
    m1=tk.Menu(mainmenu,tearoff=0)
    m1.add_command(label="BRIGHT",command=s)
    m1.add_separator()
    m1.add_command(label="GREEN",command=g)
    m1.add_separator()
    m1.add_command(label="RED",command=r)
    root1.config(menu=mainmenu)
    mainmenu.add_cascade(label="THEME",menu=m1)



    le1=tk.Label(root1,text="e",width=3,height=1, font=("Arial", 18),bg="#252546", fg="white").grid(row=2,column=6)
    le2=tk.Label(root1,text="ANSWER",width=7,height=1, font=("Roboto", 10),bg="#393992", fg="white").grid(row=1,column=9)
    llog3=tk.Label(root1,text="log base 10",width=9,height=1, font=("Arial", 10),bg="#252546", fg="white").grid(row=3,column=6)
    llog3=tk.Label(root1,text="log base e",width=9,height=1, font=("Arial", 10),bg="#252546", fg="white").grid(row=4,column=6)

    b1=ctk.CTkButton(root1, text="1", width=90, height=70, font=("Arial", 22),text_color="white", fg_color="#2d2d44",hover_color="#3a3a55", command=lambda t="1": button_click(t)).grid(row=4, column=0, padx=5, pady=5)
    b2=ctk.CTkButton(root1, text="2", width=90, height=70, font=("Arial", 22),text_color="white", fg_color="#2d2d44",hover_color="#3a3a55", command=lambda t="2": button_click(t)).grid(row=4, column=1, padx=5, pady=5)
    b3=ctk.CTkButton(root1, text="3", width=90, height=70, font=("Arial", 22),text_color="white", fg_color="#2d2d44",hover_color="#3a3a55", command=lambda t="3": button_click(t)).grid(row=4, column=2, padx=5, pady=5)
    b4=ctk.CTkButton(root1, text="4", width=90, height=70, font=("Arial", 22),text_color="white", fg_color="#2d2d44",hover_color="#3a3a55", command=lambda t="4": button_click(t)).grid(row=3, column=0, padx=5, pady=5)
    b5=ctk.CTkButton(root1, text="5", width=90, height=70, font=("Arial", 22),text_color="white", fg_color="#2d2d44",hover_color="#3a3a55", command=lambda t="5": button_click(t)).grid(row=3, column=1, padx=5, pady=5)
    b6=ctk.CTkButton(root1, text="6", width=90, height=70, font=("Arial", 22),text_color="white", fg_color="#2d2d44",hover_color="#3a3a55", command=lambda t="6": button_click(t)).grid(row=3, column=2, padx=5, pady=5)
    b7=ctk.CTkButton(root1, text="7", width=90, height=70, font=("Arial", 22),text_color="white", fg_color="#2d2d44",hover_color="#3a3a55", command=lambda t="7": button_click(t)).grid(row=2, column=0, padx=5, pady=5)
    b8=ctk.CTkButton(root1, text="8", width=90, height=70, font=("Arial", 22),text_color="white", fg_color="#2d2d44",hover_color="#3a3a55", command=lambda t="8": button_click(t)).grid(row=2, column=1, padx=5, pady=5)
    b9=ctk.CTkButton(root1, text="9", width=90, height=70, font=("Arial", 22),text_color="white", fg_color="#2d2d44",hover_color="#3a3a55", command=lambda t="9": button_click(t)).grid(row=2, column=2, padx=5, pady=5)
    b10=ctk.CTkButton(root1, text="+", width=90, height=70, font=("Arial", 22),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=lambda t="+": button_click(t)).grid(row=2, column=3, padx=5, pady=5)
    b11=ctk.CTkButton(root1, text="-", width=90, height=70, font=("Arial", 22),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=lambda t="-": button_click(t)).grid(row=3, column=3, padx=5, pady=5)
    b12=ctk.CTkButton(root1, text="÷", width=90, height=70, font=("Arial", 22),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=lambda t="/": button_click(t)).grid(row=5, column=3, padx=5, pady=5)
    b13=ctk.CTkButton(root1, text=".", width=90, height=70, font=("Arial", 22),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=lambda t=".": button_click(t)).grid(row=5, column=1, padx=5, pady=5)
    b14=ctk.CTkButton(root1, text="X", width=90, height=70, font=("Arial", 22),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=lambda t="*": button_click(t)).grid(row=4, column=3, padx=5, pady=5)
    b15=ctk.CTkButton(root1, text="=", width=90, height=70, font=("Arial", 22),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=calculate).grid(row=5, column=2, padx=5, pady=5)
    b16=ctk.CTkButton(root1, text="0", width=90, height=70, font=("Arial", 22),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=lambda t="0": button_click(t)).grid(row=5, column=0, padx=5, pady=5)
    b17=ctk.CTkButton(root1, text="C", width=90, height=70, font=("Arial", 22),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=clear).grid(row=2, column=4, columnspan=2, padx=5, pady=5)
    b18=ctk.CTkButton(root1, text="⌫", width=90, height=70, font=("Arial", 22),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=backspace).grid(row=3, column=4, columnspan=2, padx=5, pady=5)
    b19=ctk.CTkButton(root1, text="EQUATIONS\nSOLVING", width=120, height=70, font=("Arial", 22),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=together).grid(row=4, column=4, columnspan=2, padx=5, pady=5)
    b20=ctk.CTkButton(root1,text="TRIGONOMETRIC\nFUNCTIONS", width=120, height=70, font=("Arial", 22),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=choicet).grid(row=5, column=4, columnspan=2, padx=5, pady=5)
    b21=ctk.CTkButton(root1, text="(", width=90, height=70, font=("Arial", 22),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=lambda t="(": button_click(t)).grid(row=6, column=0, padx=5, pady=5)
    b22=ctk.CTkButton(root1, text=")", width=90, height=70, font=("Arial", 22),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=lambda t=")": button_click(t)).grid(row=6, column=1, padx=5, pady=5)
    b23=ctk.CTkButton(root1, text="Submit", width=90, height=40, font=("Arial", 14),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=expo).grid(row=2, column=8, padx=5, pady=5)
    b24=ctk.CTkButton(root1, text="Submit", width=90, height=40, font=("Arial", 14),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=log10o).grid(row=3, column=8, padx=5, pady=5)
    b25=ctk.CTkButton(root1, text="Submit", width=90, height=40, font=("Arial", 14),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=logeo).grid(row=4, column=8, padx=5, pady=5)
    b26=ctk.CTkButton(root1, text="√", width=90, height=70, font=("Arial", 17),text_color="black", fg_color="#0CE5E9",hover_color="#0999A0", command=lambda t="sqrt()": button_click(t)).grid(row=6, column=2, padx=5, pady=5)
    root1.mainloop()

calculater()
