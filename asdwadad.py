
import tkinter as tk

ventana_madre = tk.Tk()
ventana_madre.title("cult")
ventana_madre.geometry("1024x1024")
ventana_madre.resizable(False, False)

#Imagenes fondo
imagen_fondo = tk.PhotoImage(file="imatge1.png")
imagen_fondo2 = tk.PhotoImage(file="imatge2.png")
imagen_fondo3 = tk.PhotoImage(file="imatge3.png")
imagen_fondo4 = tk.PhotoImage(file="imatge4.png")

#Imagenes pj
imagen_personaje = tk.PhotoImage(file="personaje.png")
imagen_personaje2 = tk.PhotoImage(file="personaje2.png")
imagen_personaje3 = tk.PhotoImage(file="personaje3.png")
imagen_personaje4 = tk.PhotoImage(file="personaje4.png")
imagen_personaje5 = tk.PhotoImage(file="personaje5.png")
imagen_personaje6 = tk.PhotoImage(file="personaje6.png")
imagen_personaje7 = tk.PhotoImage(file="personaje7.png")
imagen_personaje8 = tk.PhotoImage(file="personaje8.png")

canvas = tk.Canvas(
    ventana_madre,
    width=1024,
    height=1024
)
canvas.pack(fill="both", expand=True)

#Fondo
fondo = canvas.create_image(
    0, 0,
    image=imagen_fondo,
    anchor="nw"
)

#Personaje
personaje = canvas.create_image(
    600, 250,
    image=imagen_personaje
)

animacion_activa = False
pantalla_actual = 1

#Limites mapa
limite_izquierda = 30
limite_derecha = 994
limite_arriba = 30
limite_abajo = 994

## Puertas

#Puerta primera a segunda pantalla
puerta_izquierda = 390
puerta_derecha = 660
puerta_arriba = 0
puerta_abajo = 100

#Puerta segunda a primera pantalla
puerta_izquierda2 = 390
puerta_derecha2 = 660
puerta_arriba2 = 924
puerta_abajo2 = 1024

#Puerta segunda a tercera pantalla
puerta_izquierda3 = 390
puerta_derecha3 = 660
puerta_arriba3 = 0
puerta_abajo3 = 100

#Puerta tercera a segunda pantalla
puerta_izquierda4 = 390
puerta_derecha4 = 660
puerta_arriba4 = 924
puerta_abajo4 = 1024

#Puerta tercera a cuarta pantalla
puerta_izquierda5 = 390
puerta_derecha5 = 660
puerta_arriba5 = 0
puerta_abajo5 = 100

#Ver si el pj esta dentro de las puertas

def comprobar_puerta():

    global pantalla_actual

    x, y = canvas.coords(personaje)

    if pantalla_actual == 1:
        if (puerta_izquierda < x < puerta_derecha and
            puerta_arriba < y < puerta_abajo):

            cambiar_pantalla()


def comprobar_puerta2():

    global pantalla_actual

    x, y = canvas.coords(personaje)

    if pantalla_actual == 2:
        if (puerta_izquierda2 < x < puerta_derecha2 and
            puerta_arriba2 < y < puerta_abajo2):

            cambiar_pantalla2()


def comprobar_puerta3():

    global pantalla_actual

    x, y = canvas.coords(personaje)

    if pantalla_actual == 2:
        if (puerta_izquierda3 < x < puerta_derecha3 and
            puerta_arriba3 < y < puerta_abajo3):

            cambiar_pantalla3()

def comprobar_puerta4():

    global pantalla_actual

    x, y = canvas.coords(personaje)

    if pantalla_actual == 3:
        if (puerta_izquierda4 < x < puerta_derecha4 and
            puerta_arriba4 < y < puerta_abajo4):

            cambiar_pantalla4()

def comprobar_puerta5():

    global pantalla_actual

    x, y = canvas.coords(personaje)

    if pantalla_actual == 3:
        if (puerta_izquierda5 < x < puerta_derecha5 and
            puerta_arriba5 < y < puerta_abajo5):

            cambiar_pantalla5()

#Cambiar pantalla

def cambiar_pantalla():

    global pantalla_actual

    if pantalla_actual == 1:

        pantalla_actual = 2

        canvas.itemconfig(fondo, image=imagen_fondo2)

        #Posicion pj
        canvas.coords(personaje, 512, 900)

        canvas.itemconfig(personaje, image=imagen_personaje)


def cambiar_pantalla2():

    global pantalla_actual

    if pantalla_actual == 2:

        pantalla_actual = 1

        canvas.itemconfig(fondo, image=imagen_fondo)

        #Posicion pj
        canvas.coords(personaje, 512, 120)

        canvas.itemconfig(personaje, image=imagen_personaje)


def cambiar_pantalla3():

    global pantalla_actual

    if pantalla_actual == 2:

        pantalla_actual = 3

        canvas.itemconfig(fondo, image=imagen_fondo3)

        #Posicion pj
        canvas.coords(personaje, 512, 900)

        canvas.itemconfig(personaje, image=imagen_personaje)


def cambiar_pantalla4():

    global pantalla_actual

    if pantalla_actual == 3:

        pantalla_actual = 2

        canvas.itemconfig(fondo, image=imagen_fondo2)

        #Posicion pj
        canvas.coords(personaje, 512, 120)

        canvas.itemconfig(personaje, image=imagen_personaje)

def cambiar_pantalla5():

    global pantalla_actual

    if pantalla_actual == 3:

        pantalla_actual = 4

        canvas.itemconfig(fondo, image=imagen_fondo4)

        #Posicion pj
        canvas.coords(personaje, 512, 900)

        canvas.itemconfig(personaje, image=imagen_personaje)


#Mover personaje

def mover_izquierda(event):

    global animacion_activa

    x, y = canvas.coords(personaje)

    if x > limite_izquierda:
        canvas.move(personaje, -10, 0)

    canvas.itemconfig(personaje, image=imagen_personaje8)

    comprobar_puerta()
    comprobar_puerta2()
    comprobar_puerta3()
    comprobar_puerta4()
    comprobar_puerta5()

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
    comprobar_puerta3()
    comprobar_puerta4()
    comprobar_puerta5()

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
    comprobar_puerta3()
    comprobar_puerta4()
    comprobar_puerta5()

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
    comprobar_puerta3()
    comprobar_puerta4()
    comprobar_puerta5()

    if not animacion_activa:
        animacion_activa = True
        ventana_madre.after(200, volver_normal)


#Correr personaje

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


#Mover personaje

ventana_madre.bind("<a>", mover_izquierda)
ventana_madre.bind("<d>", mover_derecha)
ventana_madre.bind("<w>", mover_arriba)
ventana_madre.bind("<s>", mover_abajo)

ventana_madre.mainloop()