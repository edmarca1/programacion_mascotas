# Importamos la clase Mascota desde el archivo mascota.py
from mascota import Mascota

# Función para iniciar la ejecución del programa
def iniciar_programa():
    print("--- REGISTRO DE MASCOTAS CON POO ---")
    
    # Instanciamos el primer objeto Mascota
    mascota1 = Mascota("Candy", "Perro", 10)
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    
    # Instanciamos el segundo objeto Mascota
    mascota2 = Mascota("Michi", "Gato", 3)
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()

# Punto de entrada de la aplicación
if __name__ == "__main__":
    iniciar_programa()