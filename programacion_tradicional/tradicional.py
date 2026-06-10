# Función para registrar los datos de la mascota por teclado
def registrar_mascota():
    print("--- INGRESO DE DATOS DE LA MASCOTA ---")
    nombre = input("Nombre de la mascota: ")
    especie = input("Especie de la mascota: ")
    edad = int(input("Edad de la mascota (en años): "))
    return nombre, especie, edad

# Función para mostrar el reporte con los datos organizados
def mostrar_mascota(nombre, especie, edad):
    print("\n======================================")
    print("         REPORTE DE LA MASCOTA        ")
    print("======================================")
    print(f"Nombre del animal : {nombre}")
    print(f"Especie           : {especie}")
    print(f"Edad del animal   : {edad} años")
    print("======================================")

# Función principal que controla el flujo del programa
def main():
    nom, esp, ed = registrar_mascota()
    mostrar_mascota(nom, esp, ed)

# Ejecución del programa tradicional
if __name__ == "__main__":
    main()