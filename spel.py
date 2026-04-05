from tkinter import *
from tkinter import messagebox
import random

nuvarande_poang = 0
spelares_tur = 0
spelare_namn = []
spelare = []

#färger / styling
vald_spelare_bakgrund = "blue"
inte_vald_spelare_bakgrund = "grey"
fonster_bakgrund = "grey"
meny_bakgrund = "grey"

#funktioner för att välja spelare
def regel_popup():
    messagebox.showinfo("Regler","Spelare vars tur det är(markerad i blå) kan:\n1)kasta tärning\n    1-6 poäng läggs till i poängpoolen\n    om 1 slås blir det nästa spelares tur\n2)ta poäng\n    du får alla poäng i poängpoolen\n    det blir nästa spelares tur")

def ta_spelarnamn():
    global pregame_ruta
    global spelare_namn
    global namnrutor
    for i in namnrutor:
        spelare_namn.append(i.get())
    pregame_ruta.destroy() 

def flytta_knappar(antal_spelare):
    global oka
    global minska
    global knapp
    regler.grid(column=0, row=antal_spelare+3)
    knapp.grid(column=0, row=antal_spelare+2)
    minska.grid(column=0, row=antal_spelare+1)
    oka.grid(column=0, row=antal_spelare)
    

def minska_spelare():
    global namnrutor
    if len(namnrutor) > 2:
        namnrutor[len(namnrutor)-1].destroy()
        namnrutor.pop(len(namnrutor)-1)
        flytta_knappar(len(namnrutor))

def oka_spelare():
    global namnrutor
    flytta_knappar(len(namnrutor)+1)
    namnrutor.append(Entry(pregame_ruta, borderwidth=4))
    namnrutor[len(namnrutor)-1].grid(column=0, row=len(namnrutor)-1)

#funktioner för när spelet har börjat
def byt_tur():
    global spelares_tur
    global spelare

    forra_spelares_tur = spelares_tur
    if len(spelare)-1 == spelares_tur:
        spelares_tur = 0
    else:
        spelares_tur += 1
    
    spelare[forra_spelares_tur].configure(background=inte_vald_spelare_bakgrund)
    spelare[spelares_tur].configure(background=vald_spelare_bakgrund)

def tarning():
    global nuvarande_poang

    resultat = random.randint(1,6)
    tarning_text.configure(text=str(resultat))
    nuvarande_poang += resultat
    nuvarande_poang_text.configure(text="Nuvarande poäng: "+str(nuvarande_poang))

    if resultat == 1:
        byt_tur()

def ta_poang():
    global nuvarande_poang
    global poang
    
    poang[spelares_tur] += nuvarande_poang
    spelare[spelares_tur].configure(text=spelare_namn[spelares_tur]+":"+str(poang[spelares_tur]))
    nuvarande_poang = 0
    nuvarande_poang_text.configure(text="Nuvarande poäng: 0")

    if poang[spelares_tur] >= 50:
        vinstruta = Toplevel()
        width = window.winfo_screenwidth()
        height = window.winfo_screenheight()
        vinstruta.geometry(f"100x50+{int((width-100)/2)}+{int((height-50)/2)}")
        Label(vinstruta, text=(f"Grattis! \n{spelare_namn[spelares_tur]} har vunnit")).pack()

    byt_tur()

#fönster där man väljer spelare
pregame_ruta = Tk()
pregame_ruta.title("Välj spelare")
width = pregame_ruta.winfo_screenwidth()
height = pregame_ruta.winfo_screenheight()
pregame_ruta.geometry(f"350x700+{int((width-350)/2)}+0")

    #Label med samma bredd som fönstret för att centrera allt
width_spacer = Label(pregame_ruta, width=50).grid(column=0, row=0)

    #Börjar med två existerande namnrutor
namnrutor = []
namnrutor.append(Entry(pregame_ruta, borderwidth=4))
namnrutor.append(Entry(pregame_ruta, borderwidth=4))
namnrutor[0].grid(column=0, row=0)
namnrutor[1].grid(column=0, row=1)

    #Knappar
oka = Button(pregame_ruta, text="Lägg till spelare", command=oka_spelare)
minska = Button(pregame_ruta, text=("Ta bort spelare"), command=minska_spelare)
knapp = Button(pregame_ruta, text="Börja spel", command=ta_spelarnamn)
regler = Button(pregame_ruta, text="Regler", command=regel_popup)
oka.grid(column=0, row=2)
minska.grid(column=0, row=3)
knapp.grid(column=0, row=4)
regler.grid(column=0, row=5)

    #Koden stannar här tills fönstret förstörs (när man valt spelare)
pregame_ruta.mainloop()

#spelet börjar
window = Tk()
window.title("Först till 50 poäng vinner")
window.configure(background=fonster_bakgrund)
width = window.winfo_screenwidth()
height = window.winfo_screenheight()
if width > 500:
    window.geometry(f"500x{str(height)}+{int((width-500)/2)}+0")
else:
    window.geometry(f"{str(width)}x{str(height)}+{int((width-500)/2)}+0")

    #skapar lista med Labels för spelarna och lista med poäng
poang = []
for namn in spelare_namn:
        spelare.append(Label(window, text=namn+": 0"))
        poang.append(0)
for label in spelare:
    label.pack()
    label.configure(background=inte_vald_spelare_bakgrund)
spelare[0].configure(background=vald_spelare_bakgrund)

    #skapar meny-element
nuvarande_poang_text = Label(window, text="Nuvarande poäng: 0", background=meny_bakgrund)
nuvarande_poang_text.pack()

tarning_text = Label(window, text=" ", background=meny_bakgrund)
tarning_text.pack()

Button(window, text="Kasta tärningen", command=tarning, background=meny_bakgrund).pack()
Button(window, text="Ta poäng", command=ta_poang, background=meny_bakgrund).pack()

window.mainloop()