from Formularios import Tabla_frecuencia

lista_marcas = ["coke classic", "coke classic", "coke classic", "coke classic", "coke classic", "coke classic", "coke classic", "coke classic", "coke classic", "coke classic"
         , "coke classic", "coke classic", "coke classic", "coke classic", "coke classic", "coke classic", "coke classic", "coke classic", "coke classic", "Diet coke"
         , "Diet coke", "Diet coke", "Diet coke", "Diet coke", "Diet coke", "Diet coke", "Diet coke", "Pepsi", "Pepsi", "Pepsi", "Pepsi", "Pepsi", "Pepsi", "Pepsi",
         "Pepsi", "Pepsi", "Pepsi", "Pepsi", "Pepsi", "Pepsi", "Dr. Pepper", "Dr. Pepper", "Dr. Pepper", "Dr. Pepper", "Dr. Pepper", "Sprite", "Sprite", "Sprite", "Sprite"
         , "Sprite"]

lista_edades = [25, 34, 19, 42, 28, 31, 22, 45, 37, 29,
          18, 51, 33, 26, 39, 47, 24, 35, 41, 30,
          27, 38, 23, 49, 32, 20, 44, 36, 21, 48,
          40, 25, 34, 19, 42, 28, 31, 22, 45, 37,
          29, 18, 51, 33, 26, 39, 47, 24, 35, 41]

app = Tabla_frecuencia.Tabla_frecuencia(lista_edades, "sturges")

app.mainloop()