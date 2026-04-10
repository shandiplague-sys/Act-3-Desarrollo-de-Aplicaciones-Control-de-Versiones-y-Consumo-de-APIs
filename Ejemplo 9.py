from tkinter import *
root = Tk()

titulo1 = Label(root, text="Este es el primer texto.").pack(anchor=NW)
titulo2 = Label(root, text="Segundo.").pack(anchor=NW)
titulo3 = Label(root, text="Tercer texto.").pack(anchor=NW)
titulo4 = Label(root, text="Este es el cuarto, último texto y el máslargo de todos.").pack(anchor=NW)

root.mainloop()