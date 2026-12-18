# Clase que representa a un cliente del restaurante.
class Cliente:

    def __init__(self, nombre, identificacion, telefono):
        self.nombre = nombre
        self.identificacion = identificacion
        self.telefono = telefono

    # Devuelve los datos del cliente en formato de texto.
    def __str__(self):
        return (
            f"Cliente: {self.nombre} | "
            f"Identificación: {self.identificacion} | "
            f"Teléfono: {self.telefono}"
        )
