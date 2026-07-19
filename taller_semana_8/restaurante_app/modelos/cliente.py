# Clase que representa a un cliente del restaurante
class Cliente:
    def __init__(self, id_cliente: str, nombre: str, correo: str):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.correo = correo

    # Muestra la información del cliente
    def mostrar_informacion(self) -> str:
        return f"Cliente: {self.id_cliente} | {self.nombre} | {self.correo}"