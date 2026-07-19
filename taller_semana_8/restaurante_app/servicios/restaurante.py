# Importación de clases
from modelos.producto import Producto
from modelos.cliente import Cliente

# Clase que administra el restaurante
class Restaurante:
    # Constructor
    def __init__(self):
        self.productos = []
        self.clientes = []

    # Registra un producto si su código no está repetido
    def registrar_producto(self, producto: Producto) -> bool:
        for p in self.productos:
            if p.codigo == producto.codigo:
                print(f"\nError: Ya existe un producto con el código {producto.codigo}.")
                return False
        self.productos.append(producto)
        print(f"\nProducto '{producto.nombre}' registrado exitosamente.")
        return True    

    # Registra un cliente si su identificación no está repetida
    def registrar_cliente(self, cliente: Cliente) -> bool:
        for c in self.clientes:
            if c.id_cliente == cliente.id_cliente:
                print(f"\nError: Ya existe un cliente con el ID {cliente.id_cliente}.")
                return False
        self.clientes.append(cliente)
        print(f"\nCliente '{cliente.nombre}' registrado exitosamente.")
        return True

    # Muestra todos los productos registrados
    def listar_productos(self) -> None:
        if not self.productos:
            print("\nNo hay productos registrados.")
            return
        print("\n" + "-"*50)
        for producto in self.productos:
            print(producto.mostrar_informacion())
        print("-"*50)

    # Muestra todos los clientes registrados
    def listar_clientes(self) -> None:
        if not self.clientes:
            print("\nNo hay clientes registrados.")
            return
        print("\n" + "-"*50)
        for cliente in self.clientes:
            print(cliente.mostrar_informacion())
        print("-"*50)