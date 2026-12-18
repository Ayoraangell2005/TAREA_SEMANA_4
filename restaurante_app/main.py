# Importación de las clases desde sus respectivos módulos.
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Creación del objeto restaurante.
    restaurante = Restaurante("El Buen Sabor")

    # Creación de productos.
    producto1 = Producto("Hamburguesa", 5.00, "Comida")
    producto2 = Producto("Pizza", 8.00, "Comida")
    producto3 = Producto("Jugo Natural", 2.00, "Bebida")

    # Creación de clientes.
    cliente1 = Cliente("Carlos Pérez", "1600123456", "0987654321")
    cliente2 = Cliente("María López", "1600654321", "0998765432")

    # Registro de productos y clientes.
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)

    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)

    # Presentación de la información registrada.
    print("================================")
    print(f"   RESTAURANTE {restaurante.nombre.upper()}")
    print("================================")

    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()


# Punto de inicio del programa.
if __name__ == "__main__":
    main()
