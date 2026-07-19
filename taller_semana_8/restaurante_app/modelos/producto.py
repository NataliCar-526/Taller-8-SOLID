# Clase base que representa un producto general del restaurante
class Producto:
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    # Muestra la información general del producto
    def mostrar_informacion(self) -> str:
        return f"Producto: {self.codigo} | {self.nombre} | {self.categoria} | ${self.precio:.2f}"      



