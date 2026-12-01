
import tkinter as tk
from tkinter import messagebox

ventana = tk.Tk()
ventana.title("CARFA - Calculadora")
ventana.geometry("350x450")
ventana.configure(bg="#202020")
ventana.resizable(False, False)

# Pantalla de la calculadora
pantalla = tk.Entry(
    ventana,
    font=("Arial", 24),
    justify="right",
    bd=10
)
pantalla.pack(padx=15, pady=20, fill="x")

# Función para agregar valores
def agregar(valor):
    pantalla.insert(tk.END, valor)

# Función para limpiar
def limpiar():
    pantalla.delete(0, tk.END)

# Función para calcular
def calcular():
    try:
        resultado = eval(pantalla.get())

        pantalla.delete(0, tk.END)
        pantalla.insert(0, str(resultado))

    except ZeroDivisionError:
        messagebox.showerror(
            "Error",
            "No se puede dividir entre cero"
        )

    except Exception:
        messagebox.showerror(
            "Error",
            "Operación no válida"
        )

# Creamos un contenedor para los botones
marco_botones = tk.Frame(ventana, bg="#202020")
marco_botones.pack()

# Lista de botones
botones = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "C", "+"]
]

# Creamos los botones
for fila, elementos in enumerate(botones):
    for columna, valor in enumerate(elementos):

        if valor == "C":
            comando = limpiar
        else:
            comando = lambda v=valor: agregar(v)

        boton = tk.Button(
            marco_botones,
            text=valor,
            font=("Arial", 16, "bold"),
            width=5,
            height=2,
            command=comando
        )

        boton.grid(
            row=fila,
            column=columna,
            padx=5,
            pady=5
        )

# Botón igual
boton_igual = tk.Button(
    marco_botones,
    text="=",
    font=("Arial", 18, "bold"),
    bg="#00CC88",
    command=calcular
)

boton_igual.grid(
    row=4,
    column=0,
    columnspan=4,
    sticky="nsew",
    padx=5,
    pady=10
)

ventana.mainloop()
