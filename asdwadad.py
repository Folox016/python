import tkinter as tk
import math
import os
import sys

ventana_madre = tk.Tk()
ventana_madre.title("cult")
ventana_madre.geometry("1024x1024")
ventana_madre.resizable(False, False)

# Variables de vida y daño
vida = 20
daño = 2
personaje_muerto = False
juego_ganado = False

# Vida enemigo final
vida_bicho2 = 6

# Imagenes fondo
imagen_fondo = tk.PhotoImage(file="imatge1.png")
imagen_fondo2 = tk.PhotoImage(file="imatge2.png")
imagen_fondo3 = tk.PhotoImage(file="imatge3.png")
imagen_fondo4 = tk.PhotoImage(file="imatge4.png")

# Imagenes pj
imagen_personaje = tk.PhotoImage(file="personaje.png")
imagen_personaje2 = tk.PhotoImage(file="personaje2.png")
imagen_personaje3 = tk.PhotoImage(file="personaje3.png")
imagen_personaje4 = tk.PhotoImage(file="personaje4.png")
imagen_personaje5 = tk.PhotoImage(file="personaje5.png")
imagen_personaje6 = tk.PhotoImage(file="personaje6.png")
imagen_personaje7 = tk.PhotoImage(file="personaje7.png")
imagen_personaje8 = tk.PhotoImage(file="personaje8.png")

# Imagenes ataque
imagen_ataque = tk.PhotoImage(file="ataque.png")
imagen_ataque2 = tk.PhotoImage(file="ataque2.png")
imagen_ataque3 = tk.PhotoImage(file="ataque3.png")
imagen_ataque4 = tk.PhotoImage(file="ataque4.png")

# Imagen enemigo
imagen_bicho = tk.PhotoImage(file="bicho.png")
imagen_bicho2 = tk.PhotoImage(file="bicho2.png")

canvas = tk.Canvas(
    ventana_madre,
    width=1024,
    height=1024)
canvas.pack(fill="both", expand=True)

# Fondo
fondo = canvas.create_image(
    0, 0,
    image=imagen_fondo,
    anchor="nw")

# Personaje
personaje = canvas.create_image(
    600, 250,
    image=imagen_personaje)

animacion_activa = False
pantalla_actual = 1

# Direccion personaje
direccion = "abajo"

# Mostrar vida y daño
texto_vida = canvas.create_text(
    100, 40,
    text="Vida: " + str(vida),
    fill="white",
    font=("Arial", 20, "bold"))

# Limites mapa
limite_izquierda = 30
limite_derecha = 994
limite_arriba = 30
limite_abajo = 994

# Enemigos
enemigos = []
ataques = []
enemigos_generados = False
bucle_enemigos = None

# Enemigo final
bicho2 = None
fase_final = False

## Puertas

# Puerta primera a segunda pantalla
puerta_izquierda = 390
puerta_derecha = 660
puerta_arriba = 0
puerta_abajo = 100

# Puerta segunda a primera pantalla
puerta_izquierda2 = 390
puerta_derecha2 = 660
puerta_arriba2 = 924
puerta_abajo2 = 1024

# Puerta segunda a tercera pantalla
puerta_izquierda3 = 390
puerta_derecha3 = 660
puerta_arriba3 = 0
puerta_abajo3 = 100

# Puerta tercera a segunda pantalla
puerta_izquierda4 = 390
puerta_derecha4 = 660
puerta_arriba4 = 924
puerta_abajo4 = 1024

# Puerta tercera a cuarta pantalla
puerta_izquierda5 = 390
puerta_derecha5 = 660
puerta_arriba5 = 0
puerta_abajo5 = 100


# Comprobar colisiones entre dos objetos
def hay_colision(objeto1, objeto2):

    caja1 = canvas.bbox(objeto1)
    caja2 = canvas.bbox(objeto2)

    if caja1 is None or caja2 is None:
        return False

    return (
        caja1[0] < caja2[2] and
        caja1[2] > caja2[0] and
        caja1[1] < caja2[3] and
        caja1[3] > caja2[1])


# Actualizar vida
def actualizar_vida():
    canvas.itemconfig(
        texto_vida,
        text="Vida: " + str(vida))


# Pantalla de victoria
def pantalla_victoria():
    global juego_ganado

    if juego_ganado or personaje_muerto:
        return

    juego_ganado = True

    # Eliminar todo lo que aparece en el juego
    canvas.delete("all")

    # Fondo de victoria
    canvas.create_rectangle(
        0, 0, 1024, 1024,
        fill="#171014",
        outline="")

    # Texto de victoria
    canvas.create_text(
        512, 350,
        text="¡Felicidades, has ganado!",
        fill="white",
        font=("Arial", 35, "bold"))

    # Boton repetir
    boton_repetir = tk.Button(
        ventana_madre,
        text="Repetir",
        font=("Arial", 18, "bold"),
        width=15,
        command=repetir_juego)

    canvas.create_window(
        512, 480,
        window=boton_repetir)

    # Boton salir
    boton_salir = tk.Button(
        ventana_madre,
        text="Salir",
        font=("Arial", 18, "bold"),
        width=15,
        command=ventana_madre.destroy)

    canvas.create_window(
        512, 560,
        window=boton_salir)


# Repetir juego
def repetir_juego():
    ventana_madre.destroy()

    os.execl(
        sys.executable,
        sys.executable,
        *sys.argv)


# Eliminar personaje
def morir_personaje():
    global personaje_muerto

    if vida <= 0 and not personaje_muerto:
        personaje_muerto = True
        canvas.delete(personaje)


# Generar enemigos
def generar_enemigos():
    global enemigos_generados

    if enemigos_generados:
        return

    enemigos_generados = True

    posiciones = [
        (250, 80),
        (512, 80),
        (774, 80)]

    for x, y in posiciones:
        enemigo = canvas.create_image(
            x, y,
            image=imagen_bicho)

        enemigos.append(enemigo)

    mover_enemigos()


# Movimiento enemigos
def mover_enemigos():
    global bucle_enemigos, vida, bicho2
    global fase_final, vida_bicho2

    if pantalla_actual != 4 or personaje_muerto or juego_ganado:
        return

    px, py = canvas.coords(personaje)

    # Movimiento de los bichos
    for enemigo in enemigos[:]:

        ex, ey = canvas.coords(enemigo)

        dx = px - ex
        dy = py - ey

        distancia = math.sqrt(dx**2 + dy**2)

        if distancia > 0:
            velocidad = 2

            movimiento_x = (dx / distancia) * velocidad
            movimiento_y = (dy / distancia) * velocidad

            canvas.move(
                enemigo,
                movimiento_x,
                movimiento_y)

        # Comprobar si el enemigo toca al personaje
        if hay_colision(enemigo, personaje):
            vida -= 2
            actualizar_vida()

            canvas.delete(enemigo)
            enemigos.remove(enemigo)

            morir_personaje()

            if personaje_muerto:
                return

    # Comprobar ataques contra los bichos
    for ataque in ataques[:]:

        for enemigo in enemigos[:]:

            if hay_colision(ataque, enemigo):
                canvas.delete(enemigo)
                enemigos.remove(enemigo)
                break

    # Cuando mueren los bichos aparece bicho2
    if not enemigos and not fase_final:

        fase_final = True
        vida_bicho2 = 6

        bicho2 = canvas.create_image(
            512, 150,
            image=imagen_bicho2)

    # Movimiento del enemigo final
    if fase_final and bicho2 is not None:

        ex, ey = canvas.coords(bicho2)

        dx = px - ex
        dy = py - ey

        distancia = math.sqrt(dx**2 + dy**2)

        if distancia > 0:

            velocidad = 2

            movimiento_x = (dx / distancia) * velocidad
            movimiento_y = (dy / distancia) * velocidad

            canvas.move(
                bicho2,
                movimiento_x,
                movimiento_y)

        # Comprobar si bicho2 toca al personaje
        if hay_colision(bicho2, personaje):

            vida -= 2
            actualizar_vida()

            canvas.coords(bicho2, 512, 150)

            morir_personaje()

            if personaje_muerto:
                return

        # Comprobar ataques contra bicho2
        for ataque in ataques[:]:

            if bicho2 is not None and hay_colision(ataque, bicho2):
                vida_bicho2 -= daño

                canvas.delete(ataque)
                ataques.remove(ataque)

                if vida_bicho2 <= 0:

                    canvas.delete(bicho2)
                    bicho2 = None

                    pantalla_victoria()
                    return

                break

    if not personaje_muerto and not juego_ganado:

        bucle_enemigos = ventana_madre.after(
            30,
            mover_enemigos)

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

# Cambiar pantalla
def cambiar_pantalla():
    global pantalla_actual

    if pantalla_actual == 1:
        pantalla_actual = 2

        canvas.itemconfig(fondo, image=imagen_fondo2)
        canvas.coords(personaje, 512, 900)
        canvas.itemconfig(personaje, image=imagen_personaje)

def cambiar_pantalla2():
    global pantalla_actual

    if pantalla_actual == 2:
        pantalla_actual = 1

        canvas.itemconfig(fondo, image=imagen_fondo)
        canvas.coords(personaje, 512, 120)
        canvas.itemconfig(personaje, image=imagen_personaje)

def cambiar_pantalla3():
    global pantalla_actual

    if pantalla_actual == 2:
        pantalla_actual = 3

        canvas.itemconfig(fondo, image=imagen_fondo3)
        canvas.coords(personaje, 512, 900)
        canvas.itemconfig(personaje, image=imagen_personaje)

def cambiar_pantalla4():
    global pantalla_actual

    if pantalla_actual == 3:
        pantalla_actual = 2

        canvas.itemconfig(fondo, image=imagen_fondo2)
        canvas.coords(personaje, 512, 120)
        canvas.itemconfig(personaje, image=imagen_personaje)

def cambiar_pantalla5():
    global pantalla_actual

    if pantalla_actual == 3:
        pantalla_actual = 4

        canvas.itemconfig(fondo, image=imagen_fondo4)
        canvas.coords(personaje, 512, 900)
        canvas.itemconfig(personaje, image=imagen_personaje)

        generar_enemigos()

# Ataque del personaje
def atacar(event):
    if personaje_muerto or juego_ganado:
        return

    x, y = canvas.coords(personaje)

    if direccion == "derecha":

        ataque = canvas.create_image(
            x + 110, y,
            image=imagen_ataque)

    elif direccion == "izquierda":

        ataque = canvas.create_image(
            x - 110, y,
            image=imagen_ataque2)

    elif direccion == "arriba":
        ataque = canvas.create_image(
            x, y - 110,
            image=imagen_ataque3)

    else:
        ataque = canvas.create_image(
            x, y + 110,
            image=imagen_ataque4)

    ataques.append(ataque)

    def eliminar_ataque():
        if ataque in ataques:
            canvas.delete(ataque)
            ataques.remove(ataque)

    ventana_madre.after(
        200,
        eliminar_ataque)

# Mover personaje
def mover_izquierda(event):
    global animacion_activa, direccion

    if personaje_muerto or juego_ganado:
        return

    direccion = "izquierda"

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
    global animacion_activa, direccion

    if personaje_muerto or juego_ganado:
        return

    direccion = "derecha"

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
    global animacion_activa, direccion

    if personaje_muerto or juego_ganado:
        return

    direccion = "arriba"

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
    global animacion_activa, direccion

    if personaje_muerto or juego_ganado:
        return

    direccion = "abajo"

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

# Correr personaje
def volver_normal():
    global animacion_activa

    if personaje_muerto or juego_ganado:
        return

    canvas.itemconfig(personaje, image=imagen_personaje)
    animacion_activa = False

def volver_atras():
    global animacion_activa

    if personaje_muerto or juego_ganado:
        return

    canvas.itemconfig(personaje, image=imagen_personaje3)
    animacion_activa = False

def volver_derecha():
    global animacion_activa

    if personaje_muerto or juego_ganado:
        return

    canvas.itemconfig(personaje, image=imagen_personaje5)
    animacion_activa = False

def volver_izquierda():
    global animacion_activa

    if personaje_muerto or juego_ganado:
        return

    canvas.itemconfig(personaje, image=imagen_personaje7)
    animacion_activa = False

# Controles
ventana_madre.bind("<a>", mover_izquierda)
ventana_madre.bind("<d>", mover_derecha)
ventana_madre.bind("<w>", mover_arriba)
ventana_madre.bind("<s>", mover_abajo)
ventana_madre.bind("<space>", atacar)

ventana_madre.mainloop()