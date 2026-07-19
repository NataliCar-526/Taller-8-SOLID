# Importar la clase padre
from modelos.producto import Producto

# Clase hija que representa una bebida
class Bebida(Producto):
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, tamaño: str):
        
        # Reutilizar los atributos de Producto
        super().__init__(codigo, nombre, categoria, precio)
        self.tamaño = tamaño      # Atributo específico de Bebida

    # Sobrescribir el método de la clase padre
    def mostrar_informacion(self) -> str:
        return f"Bebida: {self.codigo} | {self.nombre} | {self.categoria} | ${self.precio:.2f} | Tamaño: {self.tamaño}"