import tkinter 

def cliquer(valeur):
    entree.insert(tkinter.END,valeur) 

def effacer():
    entree.delete(0,tkinter.END)   

def calculer():
    try:
        result= eval(entree.get())
        entree.delete(0,tkinter.END)
        entree.insert(tkinter.END,result)
    except:
        entree.delete(0,tkinter.END)    
        entree.insert(tkinter.END,"ERROR")


fenetre=tkinter.Tk()
fenetre.title("Mon app")
fenetre.geometry("300x400")
fenetre.resizable(False,False)
fenetre.configure(bg="white")


entree=tkinter.Entry(fenetre,font=("Arial,10"),justify="right",bg="#1a1a1a",fg='#00ff85')
entree.pack(fill="both",ipadx=8, ipady=15,padx=10,pady=10)


cadre=tkinter.Frame(fenetre)
cadre.pack()

boutons=["7","8","9","/",
         "4","5","6","*",
         "1","2","3","-"
         ,"0",".","=","+"]

ligne=0
colonne=0

for bouton in boutons:
    if bouton=="=":
          tkinter.Button(
        cadre,text=bouton,font=("Arial",10),width=5,height=2,bg="#4c4c4c",fg="white",command=calculer
    ).grid(row=ligne,column=colonne,padx=5,pady=5)
        
    else:
        action= lambda x= bouton:cliquer(x)
        tkinter.Button(
        cadre,text=bouton,font=("Arial",10),width=5,height=2,command=action
    ).grid(row=ligne,column=colonne,padx=5,pady=5)

    colonne+=1
    if colonne>3:
        colonne=0
        ligne+=1

tkinter.Button(
    fenetre,text="C", font=("Arial",18),bg="red",fg="white",command=effacer
).pack(fill="both",padx=10,pady=5)

fenetre.mainloop()

