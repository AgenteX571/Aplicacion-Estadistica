# Clase que clacula tabla de frecuencia simpple
class Tabla_frecuencia:
    def __init__(self, lista_datos):
        self.datos_totales = len(lista_datos)

        # (X) o (Xi)
        self.Variables_datos = set(lista_datos)

        # (f) (fi)
        self.frecuencia_absoluta = []
        for x in self.Variables_datos:
            self.frecuencia_absoluta.append(lista_datos.count(x))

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
        num = int()
        self.relativa_acumulada = []
        for x in self.decimales:
            num += round(x * 100)
            self.relativa_acumulada.append(num)