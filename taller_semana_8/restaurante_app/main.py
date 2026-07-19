# Importación de clases
from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Menú principal
def mostrar_menu() -> None:
    print("\n" + "="*40)
    print("        SISTEMA DE RESTAURANTE")
    print("="*40)
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("-"*40)
    print("4. Listar productos")
    print("5. Listar clientes")
    print("-"*40)
    print("6. Salir")
    print("="*40)

def registrar_producto(restaurante: Restaurante) -> None:
    print("\n--- REGISTRAR PRODUCTO ---")
    try:
        codigo = input("Código del producto: ")
        nombre = input("Nombre: ")
        categoria = input("Categoría: ")
        precio = float(input("Precio: "))
        producto = Producto(codigo, nombre, categoria, precio)
        restaurante.registrar_producto(producto)
    except ValueError:
        print("\nError: Precio inválido.")

def registrar_bebida(restaurante: Restaurante) -> None:
    print("\n--- REGISTRAR BEBIDA ---")
    try:
        codigo = input("Código de la bebida: ")
        nombre = input("Nombre: ")
        categoria = input("Categoría: ")
        precio = float(input("Precio: "))
        tamano = input("Tamaño (Pequeño/Mediano/Grande): ")
        bebida = Bebida(codigo, nombre, categoria, precio, tamano)
        restaurante.registrar_producto(bebida)
    except ValueError:
        print("\nError: Precio inválido.")

def registrar_cliente(restaurante: Restaurante) -> None:
    print("\n--- REGISTRAR CLIENTE ---")
    id_cliente = input("ID del cliente: ")
    nombre = input("Nombre: ")
    correo = input("Correo: ")
    cliente = Cliente(id_cliente, nombre, correo)
    restaurante.registrar_cliente(cliente)        

def listar_productos(restaurante: Restaurante) -> None:
    print("\n--- LISTAR PRODUCTOS ---")
    restaurante.listar_productos()

def listar_clientes(restaurante: Restaurante) -> None:
    print("\n--- LISTAR CLIENTES ---")
    restaurante.listar_clientes()    

def main() -> None:
    restaurante = Restaurante()
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            registrar_producto(restaurante)
        elif opcion == "2":
            registrar_bebida(restaurante)
        elif opcion == "3":
            registrar_cliente(restaurante)
        elif opcion == "4":
            listar_productos(restaurante)
        elif opcion == "5":
            listar_clientes(restaurante)
        elif opcion == "6":
            print("\nSaliendo del sistema...")
            break
        else:
            print("\nOpción inválida. Intente nuevamente.")
        input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    main()

  