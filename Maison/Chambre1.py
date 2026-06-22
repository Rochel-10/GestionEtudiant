import sys
#les bibliotheque a importer
import subprocess
#call: faire appel a l'autre fenetre
from subprocess import call
from tkinter import ttk, Tk
from tkinter import *
from tkinter import messagebox

import mysql.connector

#Fonction connecter
def Seconnecter():
    surnom = txtnomUtilisateur.get()
    mdp = txtmdp.get()
    if surnom == "" or mdp == "":
        messagebox.showerror("Erreur", "il faut rentrer les données")
        return
        #txtmdp.delete("0", "end")
        #txtnomUtilisateur.delete("0", "end")
    try:
        connexion = mysql.connector.connect(host="localhost",user="root",passwd="",database="note_eleve")
        cursor = connexion.cursor()

        requete = "SELECT * FROM utilisateurs WHERE nomUtilisateur = %s AND motDePasse = %s"
        valeurs = (surnom, mdp)

        cursor.execute(requete, valeurs)
        resultat = cursor.fetchone()

        connexion.close()

        if resultat:
            messagebox.showinfo("Succès", "Bienvenue")
            root.destroy()
            subprocess.Popen([sys.executable, "Chambre2.py"])
        else:
            messagebox.showwarning("Erreur", "Nom ou mot de passe incorrect")
            txtmdp.delete(0, END)
            txtnomUtilisateur.delete("0", END)

    except mysql.connector.Error as err:
        messagebox.showerror("Erreur BD", f"Erreur {err}")

"""
    elif (surnom == "admin" and mdp == "admin"):
        messagebox.showinfo("", "Bienvenue")
        txtnomUtilisateur.delete("0", "end")
        txtmdp.delete("0", "end")
        root.destroy()
        call(["GestionEdutiant", "Chambre2.py"])
    else:
        messagebox.showwarning("", "Erreur de connexion")
        txtmdp.delete("0", "end")
        txtnomUtilisateur.delete("0", "end")
"""

#Ma fenetre
root = Tk()
root.title("Fenetre de Connexion")
root.geometry("400x300+450+200")
root.resizable(False, False)
root.configure(background="#091821")

#Ajouter le titre
lbltitre = Label(root, borderwidth = 3, relief = SUNKEN
                  , text = "Formulaire de connexion", font=("Sans serif", 25), bg="#091821", fg="white")
lbltitre.place(x=0, y=0, width=400)

lblnomUtilisateur = Label (root, text="Nom utilisateur :", font=("Arial", 14), bg="#091821", fg="white")
lblnomUtilisateur.place(x=5, y=100, width=150)
txtnomUtilisateur = Entry(root,bd=4 ,font=("Arial", 13))
txtnomUtilisateur.place(x=150, y=100, width=200, height=30)

lblmdp = Label(root, text="Mot De Passe : ", font=("Arial", 14), bg="#091821", fg="white")
lblmdp.place(x=5, y=150, width=150)
txtmdp = Entry(root,show="*", bd=4 ,font=("Arial", 13))
txtmdp.place(x=150, y=150, width=200, height=30)

#Boutton connecter
btnenregistrer = Button(root, text = "Connexion", font = ("Arial", 16), fg="white", bg="#FF4500", command=Seconnecter)
btnenregistrer.place(x=150, y=200, width=200)

#Execution
root.mainloop()