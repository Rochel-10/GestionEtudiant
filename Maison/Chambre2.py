#import tkinter
#from cProfile import label
from tkinter import ttk, Tk
from tkinter import *
#from subprocess import call
from tkinter import messagebox
import mysql.connector

#from Maison.Chambre1 import btnenregistrer

def afficher_donnees():
    #vider le tableau
    for item in table.get_children():
        table.delete(item)

    #se connecter a la base de donnée
    maBase = mysql.connector.connect(host="localhost", user="root", passwd="", database="note_eleve")
    meConnect = maBase.cursor()

    #refaire la requete
    meConnect.execute("select * from note")

    #reinserer les nouvelles données
    for row in meConnect:
        table.insert('', END, values = row)

    maBase.close()

    table.selection_remove(table.selection())

#quand on clique sur les boutons, les info se font dans le bd seulement
def Ajouter():
    matricule = txtNumero.get()
    nom = txtnom.get()
    prenom = txtprenom.get()
    sexe = valeurSexe.get()
    classe = comboClasse.get()
    matiere = txtmatiere.get()
    note = txtnote.get()

    maBase = mysql.connector.connect(host="localhost", user="root", password="", database="note_eleve")
    meConnect = maBase.cursor()

    try:
        sql = "INSERT INTO note (code, nom, prenom, sexe, classe, matiere, notes) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        val = (matricule, nom, prenom, sexe, classe, matiere, note)
        meConnect.execute(sql, val)
        maBase.commit()
        #derniereMatricule = meConnect.lastrowid
        messagebox.showinfo("Information", "Note ajouter")
        afficher_donnees()
        #maBase.close()
        #root.destroy()
        #call(["Maison", "Chambre2.py"])
        print("ajout OK")

    except Exception as e:
        #print(e)
        messagebox.showerror("Erreur", str(e))
        #retour
        #maBase.rollback()
    finally:
        maBase.close()

def Modifier():
    matricule = txtNumero.get()
    nom = txtnom.get()
    prenom = txtprenom.get()
    sexe = valeurSexe.get()
    classe = comboClasse.get()
    matiere = txtmatiere.get()
    note = txtnote.get()

    maBase = mysql.connector.connect(host="localhost", user="root", password="", database="note_eleve")
    meConnect = maBase.cursor()

    try:
        sql = """update note set nom=%s, prenom=%s, sexe=%s, classe=%s, matiere=%s, notes=%s where code=%s"""
        val = (nom, prenom, sexe, classe, matiere, note, matricule)
        meConnect.execute(sql, val)
        maBase.commit()
        #derniereMatricule = meConnect.lastrowid
        messagebox.showinfo("Information", "Note Modifier")
        afficher_donnees()
        comboRadio()
        #maBase.close()
        #root.destroy()
        #call(["Maison", "Chambre2.py"])

    except Exception as e:
        #print(e)
        messagebox.showerror("Erreur", str(e))
        #retour
        maBase.rollback()
    finally:
        maBase.close()


def Supprimer():
    matricule = txtNumero.get()

    maBase = mysql.connector.connect(host="localhost", user="root", password="", database="note_eleve")
    meConnect = maBase.cursor()

    try:
        sql = "delete from note where code=%s"
        val = (matricule,)
        meConnect.execute(sql, val)
        maBase.commit()
        derniereMatricule = meConnect.lastrowid
        messagebox.showinfo("Information", "Note Supprimer")
        afficher_donnees()
        comboRadio()
        #maBase.close()
        #root.destroy()
        #call(["Maison", "Chambre2.py"])

    except Exception as e:
        #print(e)
        messagebox.showerror("Erreur", str(e))
        #retour
        maBase.rollback()
    finally:
        maBase.close()

def vider_champs():
    txtNumero.delete(0, END)
    txtnom.delete(0, END)
    txtprenom.delete(0, END)
    valeurSexe.set("")
    comboClasse.set("")
    txtmatiere.delete(0, END)
    txtnote.delete(0, END)

#Ma fenetre
root = Tk()

root.title("MENUE PRINCIPALE")
root.geometry("1350x700+0+0")
root.resizable(False, False)
root.configure(background="#091821")

#ajouter le titre
lbltitre = Label(root, borderwidth=2, relief=SUNKEN
                 , text="GESTION DES NOTES DES ETUDIANTS", font=("Sans Seif", 25), background="#2F4F4F", foreground="#FFFAFA")
lbltitre.place(x = 0, y = 0, width = 1350, height = 100)

#detail des eleves

#Matricule
lblNumero = Label(root, text="MATRICULE", font=("Arial", 18), bg="#091821", foreground="white")
lblNumero.place(x = 70, y = 150, width = 150)
txtNumero = Entry(root, bd=4, font=("Arial", 14))
txtNumero.place(x = 250, y = 150, width = 150)

#Nom
lblnom = Label(root, text="NOM", font=("Arial", 18), bg="#091821", foreground="white")
lblnom.place(x = 70, y = 200, width = 150)
txtnom = Entry(root, bd=4, font=("Arial", 14))
txtnom.place(x = 250, y = 200, width = 300)

#Prenom
lblprenom = Label(root, text="PRENOM", font=("Arial", 18), bg="#091821", foreground="white")
lblprenom.place(x = 70, y = 250, width = 150)
txtprenom = Entry(root, bd=4, font=("Arial", 14))
txtprenom.place(x = 250, y = 250, width = 300)

#sexe
valeurSexe = StringVar()

lblSexeMasculin = Radiobutton(root, text="MASCULIN", value="M", variable=valeurSexe, indicatoron=0, font=("Arial", 14), background="#091821", foreground="#696969")
lblSexeMasculin.place(x = 250, y = 300, width = 130)
txtSexeFeminin = Radiobutton(root, text="FEMININ", value="F", variable=valeurSexe, indicatoron=0, font=("Arial", 14), bg="#091821", foreground="#696969")
txtSexeFeminin.place(x = 420, y = 300, width = 130)

#classe
lblClasse = Label(root, text="CLASSE", font=("Arial", 18), bg="#091821", foreground="white")
lblClasse.place(x = 70, y = 350, width = 130)

comboClasse = ttk.Combobox(root, font=("Arial", 14))
comboClasse['values'] = ["CP", "CE1", "CE2", "CM1", "CM2", "6e", "5e", "4e", "3e"]
comboClasse.place(x = 250, y = 350, width = 130)

#Matiere
lblmatiere = Label(root, text="MATIERE", font=("Arial", 18), bg="#091821", foreground="white")
lblmatiere.place(x = 70, y = 400, width = 150)
txtmatiere = Entry(root, bd=4, font=("Arial", 14))
txtmatiere.place(x = 250, y = 400, width = 300)

#note
lblnote = Label(root, text="NOTE", font=("Arial", 18), bg="#091821", foreground="white")
lblnote.place(x = 70, y = 450, width = 150)
txtnote = Entry(root, bd=4, font=("Arial", 14))
txtnote.place(x = 250, y = 450, width = 200)

#Enregistrer
btnenregistrer = Button(root, text="Enregistrer", font=("Arial", 16), bg="#02691E", fg="white", command=Ajouter)
btnenregistrer.place(x = 250, y = 500, width = 200)

#modifier
btnmodifier = Button(root, text="Modifier", font=("Arial", 16), bg="#02691E", fg="white", command=Modifier)
btnmodifier.place(x = 250, y = 550, width = 200)

#supprimer
btnSupprimer = Button(root, text="Supprimer", font=("Arial", 16), bg="#02691E", fg="white", command=Supprimer)
btnSupprimer.place(x = 250, y = 600, width = 200)

table = ttk.Treeview(root, columns=(1, 2, 3, 4, 5, 6, 7), height=5, show="headings")
table.place(x = 560, y = 150, height=500, width = 775)

#event: Tkinter envoie automatiquement une information a la fonction
#cette information s'appelle "event"
def selectionner_ligne(event):
    selected = table.focus()

    if selected == "":
        return

    valeurs = table.item(selected)["values"]

    if not valeurs:
        return

    txtNumero.delete(0, "end")
    txtNumero.insert(0, valeurs[0])

    txtnom.delete(0, "end")
    txtnom.insert(0, valeurs[1])

    txtprenom.delete(0, "end")
    txtprenom.insert(0, valeurs[2])

    txtmatiere.delete(0, "end")
    txtmatiere.insert(0, valeurs[5])

    txtnote.delete(0, "end")
    txtnote.insert(0, valeurs[6])

    #valeurSexe.set(table.item(table.focus())["values"][3])
    valeurSexe.set(valeurs[3])

    comboClasse.set(valeurs[4])

    #comboClasse.set(table.item(table.focus())["values"][4])

#mettre apres la definition de la fonction si apres erreur,
#python ne va pas le reconnaitre
#selectionner_ligne sans() pour l'utiliser la fonction plustard
#<<TreeviewSelect>>": l'evenement declencher lorsque une ligne est selectionner
table.bind("<<TreeviewSelect>>", selectionner_ligne)

#reinitialiser combo et radio
def comboRadio():
    valeurSexe.set("")
    comboClasse.set("")

#Entete
table.heading(1, text = "MAT")
table.heading(2, text = "NOM")
table.heading(3, text = "PROJET")
table.heading(4, text = "SEXE")
table.heading(5, text = "CLASSE")
table.heading(6, text = "MATIERE")
table.heading(7, text = "NOTE")

#definier les dimensions des colonnes
table.column(1,width = "50")
table.column(2,width = "150")
table.column(3,width = "150")
table.column(4,width = "100")
table.column(5,width = "50")
table.column(6,width = "100")
table.column(7,width = "50")

btnReinitialiser = Button(root, text="Reinitialiser", font=("Arial", 16), bg="#02691E", fg="white", command=vider_champs)
btnReinitialiser.place(x = 250, y = 650, width = 200)

afficher_donnees()

#executuion
root.mainloop()