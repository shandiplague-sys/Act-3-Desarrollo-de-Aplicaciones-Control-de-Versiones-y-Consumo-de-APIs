from tkinter import *

root = Tk()
etiqueta = Label(root, text="Bienvenidos a Programación")
etiqueta.pack()
marco_principal1 = Frame()
marco_principal1.pack()

marco_principal2 = Frame()
marco_principal2.pack()

marco_principal1.config(width="400", height="400")
marco_principal1.config(bg="red")

marco_principal2.config(width="400", height="400")
marco_principal2.config(bg="blue")

root.mainloop()

