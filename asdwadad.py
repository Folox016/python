
import tkinter as tk

## claudia

# felix

# aroa

# 1. Creamos la ventana principal
ventana_madre = tk.Tk()
ventana_madre.title("cult")
ventana_madre.geometry("1024x1024")
ventana_madre.resizable(False, False)

# 2. Cargamos las imágenes
imagen_fondo = tk.PhotoImage(file="imatge1.png")
imagen_fondo2 = tk.PhotoImage(file="imatge2.png")
imagen_fondo3 = tk.PhotoImage(file="imatge3.png")

imagen_personaje = tk.PhotoImage(file="personaje.png")
imagen_personaje2 = tk.PhotoImage(file="personaje2.png")
imagen_personaje3 = tk.PhotoImage(file="personaje3.png")
imagen_personaje4 = tk.PhotoImage(file="personaje4.png")
imagen_personaje5 = tk.PhotoImage(file="personaje5.png")
imagen_personaje6 = tk.PhotoImage(file="personaje6.png")
imagen_personaje7 = tk.PhotoImage(file="personaje7.png")
imagen_personaje8 = tk.PhotoImage(file="personaje8.png")

# 3. Creamos el Canvas
canvas = tk.Canvas(
    ventana_madre,
    width=1024,
    height=1024
)
canvas.pack(fill="both", expand=True)

# 4. Añadimos la imagen de fondo
fondo = canvas.create_image(
    0, 0,
    image=imagen_fondo,
    anchor="nw"
)

# 5. Añadimos el personaje
personaje = canvas.create_image(
    600, 250,
    image=imagen_personaje
)

# 6. Variables de animación
animacion_activa = False
pantalla_actual = 1

# 7. Límites del mapa
limite_izquierda = 30
limite_derecha = 994
limite_arriba = 30
limite_abajo = 994

# 8. Límites de las puertas

# Puerta de la primera pantalla (arriba, centro)
puerta_izquierda = 390
puerta_derecha = 660
puerta_arriba = 0
puerta_abajo = 100

# Puerta de la segunda pantalla (abajo, centro)
puerta_izquierda2 = 390
puerta_derecha2 = 660
puerta_arriba2 = 924
puerta_abajo2 = 1024

# Puerta de la segunda pantalla (arriba, centro)
puerta_izquierda3 = 390
puerta_derecha3 = 660
puerta_arriba3 = 0
puerta_abajo3 = 100

# 9. Comprobamos si el personaje entra en la puerta
def comprobar_puerta():

    global pantalla_actual

    x, y = canvas.coords(personaje)

    if (puerta_izquierda < x < puerta_derecha and
        puerta_arriba < y < puerta_abajo):

        cambiar_pantalla()


def comprobar_puerta2():

    global pantalla_actual

    x, y = canvas.coords(personaje)

    if (puerta_izquierda2 < x < puerta_derecha2 and
        puerta_arriba2 < y < puerta_abajo2):

        cambiar_pantalla2()

def comprobar_puerta3():

    global pantalla_actual

    x, y = canvas.coords(personaje)

    if (puerta_izquierda3 < x < puerta_derecha3 and
        puerta_arriba3 < y < puerta_abajo3):

        cambiar_pantalla3()

# 10. Cambiamos de pantalla
def cambiar_pantalla():

    global pantalla_actual

    if pantalla_actual == 1:

        pantalla_actual = 2

        # Cambiamos la imagen de fondo
        canvas.itemconfig(fondo, image=imagen_fondo2)

        # Posición del personaje
        canvas.coords(personaje, 512, 900)

        canvas.itemconfig(personaje, image=imagen_personaje)


def cambiar_pantalla2():

    global pantalla_actual

    if pantalla_actual == 2:

        pantalla_actual = 1

        # Cambiamos la imagen de fondo
        canvas.itemconfig(fondo, image=imagen_fondo)

        # Posición del personaje
        canvas.coords(personaje, 500, 120)

        canvas.itemconfig(personaje, image=imagen_personaje)

def cambiar_pantalla3():

    global pantalla_actual

    if pantalla_actual == 2:

        pantalla_actual = 3

        # Cambiamos la imagen de fondo
        canvas.itemconfig(fondo, image=imagen_fondo3)

        # Posición del personaje
        canvas.coords(personaje, 512, 900)

        canvas.itemconfig(personaje, image=imagen_personaje)


# 11. Funciones para mover el personaje

def mover_izquierda(event):

    global animacion_activa

    x, y = canvas.coords(personaje)

    if x > limite_izquierda:
        canvas.move(personaje, -10, 0)

    canvas.itemconfig(personaje, image=imagen_personaje8)

    comprobar_puerta()
    comprobar_puerta2()

    if not animacion_activa:
        animacion_activa = True
        ventana_madre.after(200, volver_izquierda)


def mover_derecha(event):

    global animacion_activa

    x, y = canvas.coords(personaje)

    if x < limite_derecha:
        canvas.move(personaje, 10, 0)

    canvas.itemconfig(personaje, image=imagen_personaje6)

    comprobar_puerta()
    comprobar_puerta2()

    if not animacion_activa:
        animacion_activa = True
        ventana_madre.after(200, volver_derecha)


def mover_arriba(event):

    global animacion_activa

    x, y = canvas.coords(personaje)

    if y > limite_arriba:
        canvas.move(personaje, 0, -10)

    canvas.itemconfig(personaje, image=imagen_personaje4)

    comprobar_puerta()
    comprobar_puerta2()

    if not animacion_activa:
        animacion_activa = True
        ventana_madre.after(200, volver_atras)


def mover_abajo(event):

    global animacion_activa

    x, y = canvas.coords(personaje)

    if y < limite_abajo:
        canvas.move(personaje, 0, 10)

    canvas.itemconfig(personaje, image=imagen_personaje2)

    comprobar_puerta()
    comprobar_puerta2()

    if not animacion_activa:
        animacion_activa = True
        ventana_madre.after(200, volver_normal)


# 12. Volvemos a las imágenes originales

def volver_normal():

    global animacion_activa

    canvas.itemconfig(personaje, image=imagen_personaje)
    animacion_activa = False


def volver_atras():

    global animacion_activa

    canvas.itemconfig(personaje, image=imagen_personaje3)
    animacion_activa = False


def volver_derecha():

    global animacion_activa

    canvas.itemconfig(personaje, image=imagen_personaje5)
    animacion_activa = False


def volver_izquierda():

    global animacion_activa

    canvas.itemconfig(personaje, image=imagen_personaje7)
    animacion_activa = False


# 13. Vinculamos las teclas
ventana_madre.bind("<a>", mover_izquierda)
ventana_madre.bind("<d>", mover_derecha)
ventana_madre.bind("<w>", mover_arriba)
ventana_madre.bind("<s>", mover_abajo)


# 14. Bucle principal
ventana_madre.mainloop()