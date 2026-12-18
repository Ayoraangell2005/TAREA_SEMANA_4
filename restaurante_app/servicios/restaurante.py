# Clase encargada de administrar los productos y clientes.
class Restaurante:

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Registra un producto en la lista del restaurante.
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Registra un cliente en la lista del restaurante.
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Muestra todos los productos registrados.
    def mostrar_productos(self):
        print("\n--- PRODUCTOS DEL RESTAURANTE ---")
        for producto in self.productos:
            print(producto)

    # Muestra todos los clientes registrados.
    def mostrar_clientes(self):
        print("\n--- CLIENTES DEL RESTAURANTE ---")
        for cliente in self.clientes:
            print(cliente)
