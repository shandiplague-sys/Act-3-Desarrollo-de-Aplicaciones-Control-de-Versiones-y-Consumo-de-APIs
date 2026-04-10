from tkinter import *
root = Tk()

x = IntVar()

x.set(value=1)

def actualiza(value):
    opcion_set = Label(root, text=value).pack()

titulo = Label(root, text="Seleccione la respuesta correcta.").pack()

opciones = [["Color rojo", "rojo"],
            ["Color azul", "azul"],
            ["Color verde", "verde"],
            ["Color amarillo", "amarillo"]]

colores = StringVar()
colores.set("rojo")

for opcion, valor in opciones:
    Radiobutton(root, text=opcion, value=valor, variable=colores).pack()

boton_envia = Button(root, text="Enviar",command=lambda:actualiza(colores.get())).pack()

root.mainloop()