# Sistema de Gestión de Restaurante

## Datos del estudiante

**Nombre:** Ángel David Ayora Vaca  
**Asignatura:** Programación Orientada a Objetos  
**Tarea:** Semana 4 – Organización modular de un proyecto Python

## Descripción del proyecto

Este proyecto consiste en un sistema básico de gestión de restaurante desarrollado en Python mediante Programación Orientada a Objetos. Permite registrar productos (comidas y bebidas), registrar clientes y mostrar la información almacenada en la consola.

## Estructura del proyecto

- `restaurante_app/modelos/producto.py`: contiene la clase `Producto`, con nombre, precio y categoría.
- `restaurante_app/modelos/cliente.py`: contiene la clase `Cliente`, con nombre, identificación y teléfono.
- `restaurante_app/servicios/restaurante.py`: contiene la clase `Restaurante`, que administra las listas de productos y clientes.
- `restaurante_app/main.py`: importa las clases, crea objetos, registra la información y ejecuta el programa.
- `modelos/__init__.py` y `servicios/__init__.py`: permiten organizar las carpetas como paquetes de Python.

## Características utilizadas

- Clases y objetos.
- Constructores `__init__()`.
- Atributos y métodos.
- Método especial `__str__()`.
- Listas para almacenar información.
- Importación de módulos.
- Organización modular y separación de responsabilidades.

## Reflexión

La organización modular permite dividir un programa en archivos con responsabilidades específicas. Esto facilita comprender, mantener y modificar el código, ya que cada clase se encarga de una parte del sistema. También ayuda a mantener el proyecto ordenado y permite reutilizar sus componentes.

## Ejecución

1. Abre la carpeta `restaurante_app` en Visual Studio Code.
2. Abre el archivo `main.py`.
3. Ejecuta el archivo con Python (Run Python File in Terminal).

El programa mostrará los productos y clientes registrados en la consola.
