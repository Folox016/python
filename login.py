import tkinter as tk
from tkinter import messagebox
from api_login import *

# 1. Creem la finestra principal (mare)
finestra_mare = tk.Tk()
finestra_mare.title("Cult of the lamb")
finestra_mare.geometry("400x300")  # Amplada x Alçada en píxels

def ferlogin():
    print("ferlogin")

    usuari = entradauser.get()
    passww = entradapassword.get()

    resultat = api_login("Cult", usuari, passww)

    print(resultat)

    if resultat == True:
        finestra_mare.destroy()

        import asdwadad

    else:
        messagebox.showinfo("Cult", "Error")

def ferregistre():
    print("ferregistre")
    usuari = entradauser.get()
    passww = entradapassword.get()
    resultat = api_register("Cult", usuari,passww)
    print (resultat) 
    if resultat == True:
        messagebox.showinfo("Cult", "Guardat")
    else:
        messagebox.showinfo("Cult", "Error")

# 2. Afegim un text (Label)
etiqueta = tk.Label(finestra_mare, text="Login", font=("Arial", 14))
etiqueta.pack(pady=20)  
# pack() col·loca el widget a la finestra
# pady és un paràmetre de posicionament que afegeix marge o espaiat #vertical (en l'eix Y, d'aquí la "y") al voltant d'un widget o element #gràfic. Existeix padx
etiqueta2 = tk.Label(finestra_mare, text="User", font=("Arial", 10))
etiqueta2.pack(pady=5) 

entradauser = tk.Entry(finestra_mare)
entradauser.pack(pady=5)

etiqueta3 = tk.Label(finestra_mare, text="Password", font=("Arial", 10))
etiqueta3.pack(pady=5) 

entradapassword = tk.Entry(finestra_mare)
entradapassword.pack(pady=5)

boto = tk.Button(finestra_mare, text="Login", command=ferlogin)
boto.pack(pady=3)

boto = tk.Button(finestra_mare, text="Registrarse", command=ferregistre)
boto.pack(pady=3)

# 3. Bucle principal per mantenir la finestra oberta
finestra_mare.mainloop()
