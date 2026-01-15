from Clases import Calculo_tabla_frecuencia_simple
import math

# Clase que clacula tabla de frecuencia sturges
class Tabla_sturges():
    
    def __init__(self, lista_datos):

        self.lista_datos = lista_datos

        self.datos_totales = len(lista_datos)

        dato_menor = min(self.lista_datos)
        dato_mayor = max(self.lista_datos)

        self.rango = (dato_mayor - dato_menor)

        log = math.log10(self.datos_totales)
        self.k = (1 + (3.322 * log))

        self.amplitud = round(self.rango / self.k)

        self.intervalo = []

        # calculo de los intervalos
        for num in range(dato_menor, dato_mayor, self.amplitud):
            self.intervalo.append(f"{num}-{num + self.amplitud}")

        # Calculo de los datos
        self.Variables_datos = []
        for num in range(dato_menor, dato_mayor, self.amplitud):
            self.Variables_datos.append((num + (num + self.amplitud)) / 2)

        # (f) (fi)
        self.frecuencia_absoluta = []
        frecuencia = 0
        for intervalo in range(dato_menor, dato_mayor, self.amplitud):
            for x in range(intervalo, (intervalo + self.amplitud)):
                frecuencia += self.lista_datos.count(x)
            self.frecuencia_absoluta.append(frecuencia)
            frecuencia = 0
        
        # (F) (Fi)
        self.frecuencia_acumulada = []
        num = int()
        for x in self.frecuencia_absoluta:
            num += x
            self.frecuencia_acumulada.append(num)

        # Fraccion
        self.fraciones = []
        for x in self.frecuencia_absoluta:
            self.fraciones.append(f"{x}/{self.datos_totales}")

        # Decimal
        self.decimales = []
        for x in self.frecuencia_absoluta:
            self.decimales.append(round(x / self.datos_totales, 2))

        # Porcientos
        self.porcentajes = []
        for x in self.decimales:
            self.porcentajes.append(f"{round(x * 100)}%")

        # Relativa acumulada
        num = 0
        self.relativa_acumulada = []
        for x in self.decimales:
            num += round(x * 100)
            self.relativa_acumulada.append(num)

        # XF
        self.xf = []
        for x, f in zip(self.Variables_datos, self.frecuencia_absoluta):
            self.xf.append(x * f)

        # media
        self.media = (sum(self.xf) / self.datos_totales)

        # Mediana
        for x in self.Variables_datos:

            if (((self.datos_totales / 2) + 1) > x ):
                self.mediana_posicion = x
                indice_mediana = self.Variables_datos.index(x)

                # limite inferior de mediana
                li_mediana = int(0)
                num = str()
                for y in self.intervalo[indice_mediana]:
                    if y == "-":
                        break
                    num += y
                li_mediana = int(num)

                # frecuencia acumulada - 1 mediana
                fa_mediana = self.frecuencia_acumulada[indice_mediana - 1]

                # frecuencia absoluta mediana
                fi_mediana = self.frecuencia_absoluta[indice_mediana]

                # mediana
                self.mediana = (li_mediana + ((((self.datos_totales / 2) - fa_mediana) / fi_mediana) * self.amplitud))

        # Moda

        # frecuencia absoluta moda
        fi_moda = 0
        for x in self.frecuencia_absoluta:
            if x > fi_moda:
                fi_moda = x
        
        # frecuencia absoluta - 1 moda
        if self.frecuencia_absoluta.index(fi_moda) == 0:
            fi_moda_1 = 0
        else:
            fi_moda_1 = self.frecuencia_absoluta[self.frecuencia_absoluta.index(fi_moda) - 1]

        # frecuencia absoluta + 1 moda
        if self.frecuencia_absoluta.index(fi_moda) == len(self.frecuencia_absoluta):
            fi_moda_2 = 0
        else:
            fi_moda_2 = self.frecuencia_absoluta[self.frecuencia_absoluta.index(fi_moda) + 1]

        # limite inferior moda
        li_moda = int(0)
        num = str()
        for x in self.intervalo[self.frecuencia_absoluta.index(fi_moda)]:
            if x == "-":
                break
            num += x
        li_moda = int(num)

        # Moda
        self.moda = (li_moda + (((fi_moda - fi_moda_1) / ((fi_moda - fi_moda_1) + (fi_moda - fi_moda_2))) * self.amplitud))

        # (x - "x")
        self.x_x = []
        for x in self.Variables_datos:
            self.x_x.append(round((x - self.media), 2))

        # (x - "x")^2
        self.x_x2 = []
        for x in self.x_x:
            self.x_x2.append(round((x ** 2), 2))

        # (x - "x")^2f
        self.x_x2f = []
        for x, f in zip(self.x_x2, self.frecuencia_absoluta):
            self.x_x2f.append(round((x * f), 2))

        # (|x - "x"|)
        self.abs_x_x = []
        for x in self.x_x:
            self.abs_x_x.append(round(abs(x), 2))

        # (|x - "x"|f)
        self.abs_x_xf = []
        for x, f in zip(self.x_x, self.frecuencia_absoluta):
            self.abs_x_xf.append(round(abs(x * f), 2))