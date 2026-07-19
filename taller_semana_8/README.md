# Taller Semana 8 - Aplicación de principios SOLID

**Estudiante:** NATALIA BELÉN CARVAJAL DÍAZ

---

## Descripción del sistema

Este proyecto implementa un sistema de gestión de restaurante aplicando los principios SOLID de responsabilidad única, abierto/cerrado y sustitución de Liskov.

---

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py       # Clase base Producto         
│   ├── bebida.py         # Clase hija Bebida (hereda de Producto)
│   └── cliente.py        # Clase Cliente
├── servicios/
│   ├── __init__.py
│   └── restaurante.py       
└── main.py                  
```

---

## Responsabilidad de cada clase

| Clase | Responsabilidad |
|-------|-----------------|
| Producto | Representa un producto general del restaurante |
| Bebida | Representa una bebida especializada (hereda de Producto) |
| Cliente | Representa la información de un cliente |
| Restaurante | Administra las listas y operaciones del sistema |
| main.py | Coordina la interacción por consola |

---

## Relación entre Producto y Bebida

`Bebida` hereda de `Producto` porque una bebida es un tipo de producto del restaurante. Esto permite almacenar ambos tipos en la misma lista y tratarlos de forma polimórfica.

---

## Principios SOLID aplicados

### S - Responsabilidad Única (SRP)
- Producto: representa productos
- Bebida: representa bebidas (extensión de Producto)
- Cliente: representa clientes
- Restaurante: administra colecciones
- main.py: interacción por consola

### O - Abierto/Cerrado (OCP)
La clase `Bebida` extiende el sistema mediante herencia sin modificar la lógica general del servicio. El método `registrar_producto()` acepta tanto `Producto` como `Bebida` gracias al polimorfismo.

### L - Sustitución de Liskov (LSP)
Un objeto `Bebida` puede utilizarse como un `Producto` sin generar errores ni alterar el comportamiento esperado. Esto se evidencia en el método `registrar_producto()` que recibe un `Producto` y puede recibir una `Bebida` sin problemas.

---

## Menú interactivo

El sistema presenta el siguiente menú en consola:

```
========================================
        SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Registrar bebida
3. Registrar cliente
----------------------------------------
4. Listar productos
5. Listar clientes
----------------------------------------
6. Salir
```

Cada opción solicita datos al usuario mediante `input()` y crea objetos a partir de esos datos, permitiendo una interacción diámica con el sistema.

---

## Validaciones implementadas

- No se permiten códigos duplicados en productos y bebidas.
- No se permiten identificaciones duplicadas en clientes.
- El precio debe ser un número válido.

---

## Polimorfismo en el listado de productos

Durante el listado, el método `mostrar_informacion()` se ejecuta sin distinguir si el objeto es `Producto` o `Bebida`. Cada objeto muestra su información según su propia implementación:

- `Producto.mostrar_informacion()` muestra: código, nombre, categoría, precio.
- `Bebida.mostrar_informacion()` muestra: código, nombre, categoría, precio y tamaño.

---

## Importancia de diseñar proyectos mantenibles

Aplicar principios SOLID permite que el código sea mas fácil de mantener, entender y extender. La separación de responsabilidades evita que una clase haga demasiadas cosas, y el uso de herencia y polimorfismo permite agregar nuevas funcionalidades sin reescribir el código existente.

En este proyecto, el principio de sustitución de Liskov se demuestra al poder utilizar `Bebida` como un `Producto` sin necesidad de modificar el servicio. Esto hace que el sistema sea más flexible y escalable ante futuros cambios.

---
