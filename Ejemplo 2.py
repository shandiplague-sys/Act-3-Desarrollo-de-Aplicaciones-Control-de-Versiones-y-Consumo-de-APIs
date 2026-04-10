from tkinter import *
root = Tk()

marco_principal = Frame()
texto = Label(root, text="Capítulo 3 del curso de Tkinter")

marco_principal.pack()
texto.pack()

marco_principal.config(width="400", height="400")
marco_principal.config(bg="red")

root.mainloop()