import tkinter as tk
from Clases import Calculo_tabla_frecuencia_simple as tblfs, Calculo_tabla_frecuencia_sturges as tblsg

class Tabla_frecuencia(tk.Tk):

    def __init__(self, lista_datos, opcion=""):
        super().__init__()
        self.lista_datos = lista_datos

        if opcion == "sturges":
            self.calculos = tblsg.Tabla_sturges(lista_datos)
        else:
            self.calculos = tblfs.Tabla_frecuencia(lista_datos)

        self.config_window()
        self.labels_datos(opcion)

    def config_window(self):
        self.title("Tabla de frecuencia")
        self.geometry("1400x700")
        self.config(bg="white")

    def labels_datos(self, opcion=""):
        label = tk.Label(self, text=f"Todos los Datos: n = {self.calculos.datos_totales} /", font=("hack", 12), bg="white")
        label.place(x = 50, y = 20)
        x = 20
        y = 50
        num = 0
        for dato in self.lista_datos:
            label = tk.Label(self, text=str(dato), font=("hack", 6), bg="white", relief="raised")
            label.place(x = x, y = y, width=70, height=20)
            x += 70
            num += 1
            if num == 10:
                x = 20
                y += 30
                num = 0

        if opcion == "sturges":
            factor = 90

            # Labels de la columna de datos
            x = 40
            y = 280
            # titulo
            label = tk.Label(self, text="Datos", font=("hack", 8), bg="white")
            label.place(x = 60, y = 250)
            for dato in self.calculos.Variables_datos:
                label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
                label.place(x = x, y = y, width=90, height=30)
                y += 30

            # Labels de la columna de intervalos
            x = 130
            y = 280
            # titulo
            label = tk.Label(self, text="Intervalo", font=("hack", 8), bg="white")
            label.place(x = 140, y = 250)
            for dato in self.calculos.intervalo:
                label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
                label.place(x = x, y = y, width=90, height=30)
                y += 30
        else:
            factor = 0
            # Labels de la columna de datos
            x = 40
            y = 280
            # titulo
            label = tk.Label(self, text="Datos", font=("hack", 8), bg="white")
            label.place(x = 60, y = 250)
            for dato in self.calculos.Variables_datos:
                label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
                label.place(x = x, y = y, width=90, height=30)
                y += 30

        # Labels de la columna de Frecuencia absoluta
        x = 130 + factor
        y = 280
        # titulo
        label = tk.Label(self, text="(f), (fa)", font=("hack", 8), bg="white")
        label.place(x = 140 + factor, y = 250)
        for dato in self.calculos.frecuencia_absoluta:
            label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
            label.place(x = x, y = y, width=90, height=30)
            y += 30

        # total:
        label = tk.Label(self, text=sum(self.calculos.frecuencia_absoluta), font=("hack", 8), bg="white", relief="raised")
        label.place(x = x, y = y, width=90, height=30)

        # Labels de la columna de Frecuencia Acumulada
        x = 220 + factor
        y = 280
        # titulo
        label = tk.Label(self, text="(F) (Fa)", font=("hack", 8), bg="white")
        label.place(x = 230 + factor, y = 250)
        for dato in self.calculos.frecuencia_acumulada:
            label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
            label.place(x = x, y = y, width=90, height=30)
            y += 30

        # Labels de la columna de Fracciones
        x = 310 + factor
        y = 280
        # titulo
        label = tk.Label(self, text="Fraccion", font=("hack", 8), bg="white")
        label.place(x = 325 + factor, y = 250)
        for dato in self.calculos.fraciones:
            label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
            label.place(x = x, y = y, width=90, height=30)
            y += 30

        # Labels de la columna de Decimal
        x = 400 + factor
        y = 280
        # titulo
        label = tk.Label(self, text="Decimal", font=("hack", 8), bg="white")
        label.place(x = 415 + factor, y = 250)
        for dato in self.calculos.decimales:
            label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
            label.place(x = x, y = y, width=90, height=30)
            y += 30

         # total:
        label = tk.Label(self, text=round(sum(self.calculos.decimales)), font=("hack", 8), bg="white", relief="raised")
        label.place(x = x, y = y, width=90, height=30)

        # Labels de la columna de Porcientos
        x = 490 + factor
        y = 280
        # titulo
        label = tk.Label(self, text="Porciento", font=("hack", 8), bg="white")
        label.place(x = 500 + factor, y = 250)
        for dato in self.calculos.porcentajes:
            label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
            label.place(x = x, y = y, width=90, height=30)
            y += 30

        # Labels de la columna de Relativa acumulada
        x = 580 + factor
        y = 280
        # titulo
        label = tk.Label(self, text="Fr", font=("hack", 8), bg="white")
        label.place(x = 615 + factor, y = 250)
        for dato in self.calculos.relativa_acumulada:
            label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
            label.place(x = x, y = y, width=90, height=30)
            y += 30

        if opcion == "sturges":

            # Xf
            x = 670 + factor
            y = 280
            label = tk.Label(self, text="Xf", font=("hack", 8), bg="white")
            label.place(x = 705 + factor, y = 250)
            for dato in self.calculos.xf:
                label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
                label.place(x = x, y = y, width=90, height=30)
                y += 30

            # total:
            label = tk.Label(self, text=sum(self.calculos.xf), font=("hack", 8), bg="white", relief="raised")
            label.place(x = x, y = y, width=90, height=30)

            # Media
            label = tk.Label(self, text=f"Media: {self.calculos.media} /", font=("hack", 12), bg="white")
            label.place(x = 305, y = 20)

            # Media
            label = tk.Label(self, text=f"Mediana: {self.calculos.mediana} /", font=("hack", 12), bg="white")
            label.place(x = 450, y = 20)

            # Moda
            label = tk.Label(self, text=f"Moda: {self.calculos.moda}", font=("hack", 12), bg="white")
            label.place(x = 630, y = 20)

            # (x - "x")
            x = 760 + factor
            y = 280
            label = tk.Label(self, text="(x - x)", font=("hack", 8), bg="white")
            label.place(x = 780 + factor, y = 250)
            for dato in self.calculos.x_x:
                label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
                label.place(x = x, y = y, width=90, height=30)
                y += 30

            # (x - "x")^2
            x = 850 + factor
            y = 280
            label = tk.Label(self, text="(x - x)^2", font=("hack", 8), bg="white")
            label.place(x = 860 + factor, y = 250)
            for dato in self.calculos.x_x2:
                label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
                label.place(x = x, y = y, width=90, height=30)
                y += 30

            # (x - "x")^2f
            x = 940 + factor
            y = 280
            label = tk.Label(self, text="(x - x)^2f", font=("hack", 8), bg="white")
            label.place(x = 945 + factor, y = 250)
            for dato in self.calculos.x_x2f:
                label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
                label.place(x = x, y = y, width=90, height=30)
                y += 30

            # (|x - "x"|)
            x = 1030 + factor
            y = 280
            label = tk.Label(self, text="(|x - x|)", font=("hack", 8), bg="white")
            label.place(x = 1040 + factor, y = 250)
            for dato in self.calculos.abs_x_x:
                label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
                label.place(x = x, y = y, width=90, height=30)
                y += 30

            # (|x - "x"|f)
            x = 1120 + factor
            y = 280
            label = tk.Label(self, text="(|x - x|f)", font=("hack", 8), bg="white")
            label.place(x = 1127 + factor, y = 250)
            for dato in self.calculos.abs_x_xf:
                label = tk.Label(self, text=str(dato), font=("hack", 8), bg="white", relief="raised")
                label.place(x = x, y = y, width=90, height=30)
                y += 30