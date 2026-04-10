from tkinter import *
from tkinter.messagebox import *

root = Tk()

root.title("Este es el título de la ventana principal")
root.iconbitmap

def muestra_ventana():
    showinfo(title="Aquí va el título de cuadro de diálogo", message="Este es el mensaje que se muestra al usuario en el cuadro de diálogo.")

boton1 = Button(root, text="Enviar", command=muestra_ventana,width=75).pack()
root.mainloop()