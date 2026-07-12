# Aplicación Estadística

Aplicación de escritorio en Python (Tkinter) que genera **tablas de frecuencia estadística** a partir de un conjunto de datos, calculando automáticamente frecuencia absoluta, frecuencia acumulada, fracciones, decimales, porcentajes y frecuencia relativa acumulada. Cuando se usa la regla de **Sturges** para agrupar los datos en intervalos, además calcula media, mediana, moda y las medidas de dispersión respecto a la media.

Es un proyecto de práctica orientado a reforzar conceptos de estadística descriptiva implementándolos desde cero, sin librerías externas de estadística.

## Características

- **Tabla de frecuencia simple**: cuenta la frecuencia de cada valor único en la lista de datos, sin agrupar.
- **Tabla de frecuencia agrupada (regla de Sturges)**: calcula el número de intervalos (`k`) y su amplitud, agrupa los datos y calcula:
  - Media, mediana y moda
  - Frecuencia absoluta y acumulada
  - Fracción, decimal y porcentaje por intervalo
  - Frecuencia relativa acumulada
  - `(x - x̄)`, `(x - x̄)²`, `(x - x̄)²f`, `|x - x̄|`, `|x - x̄|f`
- Interfaz gráfica construida con Tkinter, sin dependencias externas.

## Estructura del proyecto

```
Aplicacion-Estadistica/
├── App.py                                   # Punto de entrada: carga los datos y lanza la ventana
├── Clases/
│   ├── Calculo_tabla_frecuencia_simple.py    # Lógica de la tabla de frecuencia simple
│   └── Calculo_tabla_frecuencia_sturges.py   # Lógica de la tabla agrupada (regla de Sturges)
└── Formularios/
    └── Tabla_frecuencia.py                   # Ventana Tkinter que dibuja la tabla en pantalla
```

## Requisitos

- Python 3.x
- Tkinter (incluido en la instalación estándar de Python en Windows y macOS; en distribuciones Linux puede requerir instalarse aparte, por ejemplo `sudo apt install python3-tk` en Debian/Ubuntu)

No se requieren dependencias externas ni `pip install`.

## Uso

1. Clona el repositorio:
   ```bash
   git clone https://github.com/DanielAugusto456/Aplicacion-Estadistica.git
   cd Aplicacion-Estadistica
   ```
2. Ejecuta la aplicación:
   ```bash
   python App.py
   ```
3. Se abrirá una ventana con la tabla de frecuencia calculada a partir del conjunto de datos de ejemplo incluido en `App.py` (edades de una muestra de 50 personas, agrupadas con la regla de Sturges).

### Usar tus propios datos

Actualmente `App.py` corre con datos de ejemplo. Para analizar otro conjunto de datos, edita `App.py`:

```python
from Formularios import Tabla_frecuencia

mis_datos = [25, 34, 19, 42, 28, ...]  # tu lista de valores numéricos

# Tabla agrupada con la regla de Sturges
app = Tabla_frecuencia.Tabla_frecuencia(mis_datos, "sturges")

# o bien, tabla de frecuencia simple (sin agrupar)
# app = Tabla_frecuencia.Tabla_frecuencia(mis_datos)

app.mainloop()
```

> La tabla de frecuencia simple acepta tanto datos numéricos como categóricos (por ejemplo, una lista de marcas o etiquetas). La tabla agrupada por Sturges requiere una lista de valores numéricos.

## Cómo funciona

- **`Calculo_tabla_frecuencia_simple.py`** recibe la lista de datos, obtiene los valores únicos y cuenta cuántas veces aparece cada uno, derivando de ahí las frecuencias acumuladas, fracciones y porcentajes.
- **`Calculo_tabla_frecuencia_sturges.py`** calcula el número de intervalos con la fórmula de Sturges (`k = 1 + 3.322·log₁₀(n)`), agrupa los datos en esos intervalos y calcula las medidas de tendencia central y dispersión.
- **`Tabla_frecuencia.py`** toma los resultados de cualquiera de las dos clases de cálculo y los renderiza como una cuadrícula de etiquetas (`tk.Label`) dentro de una ventana Tkinter.

## Notas

- La interfaz usa la fuente `"hack"`; si no está instalada en el sistema, Tkinter recurrirá a una fuente por defecto sin afectar el funcionamiento.
- Al ser una aplicación de escritorio con Tkinter, necesita un entorno con soporte de interfaz gráfica (no funciona en un servidor sin entorno gráfico).

## Autor

**Daniel Augusto Martinez Zapata**
📧 MartinezZapata809@gmail.com
🌐 [mi portafolio](https://danielaugustoportafolio.surge.sh)
