# Tarea: Programación Tradicional vs. Programación Orientada a Objetos

## Datos del Estudiante
* **Nombre Completo:** Edinson Alex Zuñiga Murillo
* **Asignatura:** Programación Orientada a Objetos
* **Semana:** 3

---

## Descripción del Proyecto
Este repositorio contiene la solución a un sistema básico de gestión de mascotas desarrollado bajo dos enfoques de programación diferentes en el lenguaje Python:

1. **Enfoque Tradicional (`programacion_tradicional/`):** Un programa estructurado mediante variables y funciones independientes, donde los datos se solicitan de forma interactiva al usuario a través del teclado y se procesan secuencialmente.
2. **Enfoque Orientado a Objetos (`programacion_poo/`):** Una solución modular dividida en dos archivos; uno para la definición de la clase `Mascota` con sus respectivos atributos y métodos, y otro archivo ejecutable (`main.py`) encargado de la instanciación de los objetos correspondientes.

---

## Reflexión Académica: Diferencias entre la Programación Tradicional y POO

Al desarrollar el mismo problema bajo ambos paradigmas, se pueden identificar diferencias fundamentales en la estructura y organización del código:

* **Organización y Estructura:** En la programación tradicional, el código se enfoca en los procedimientos y las funciones que modifican los datos de forma directa. En cambio, la Programación Orientada a Objetos (POO) permite aplicar la **abstracción**, agrupando tanto los datos (atributos) como los comportamientos (métodos) en una sola entidad lógica llamada clase, lo que fragmenta el programa en módulos más limpios y ordenados.
* **Gestión de la Información:** Con el enfoque tradicional, si necesitamos registrar múltiples mascotas, tendríamos que replicar variables o usar estructuras complejas de listas. Con la POO, la reutilización de código se vuelve mucho más eficiente, ya que la clase funciona como una plantilla idéntica para crear (instanciar) múltiples objetos de forma independiente y segura.
* **Mantenimiento del Código:** El diseño modular de la POO (como separar la definición de la clase en un archivo `mascota.py` y la lógica de ejecución en `main.py`) facilita enormemente el mantenimiento y escalabilidad del software, reduciendo errores y permitiendo que el código sea mucho más legible para futuros desarrollos en comparación con el código secuencial de la programación tradicional.