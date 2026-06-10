# Definición de la clase Mascota
class Mascota:
    # Constructor para inicializar los atributos de la mascota
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar la información de forma organizada
    def mostrar_informacion(self):
        print("\n======================================")
        print(f"            DATOS DE MASCOTA          ")
        print("======================================")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} años")
        print("======================================")

    # Método para simular el sonido que realiza el animal
    def hacer_sonido(self):
        tipo = self.especie.lower()
        if tipo == "perro":
            print(f"{self.nombre} dice: ¡Guau Guau!")
        elif tipo == "gato":
            print(f"{self.nombre} dice: ¡Miau Miau!")
        else:
            print(f"{self.nombre} realiza un sonido nativo de su especie.")