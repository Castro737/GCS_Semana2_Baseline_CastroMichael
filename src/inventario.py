# Sistema Básico de Inventario

productos = []


def registrar_producto(codigo, nombre, cantidad):
    producto = {
        "codigo": codigo,
        "nombre": nombre,
        "cantidad": cantidad
    }
    productos.append(producto)
    return producto


def listar_productos():
    return productos


def main():
    print("=== Sistema Básico de Inventario ===")

    registrar_producto("P001", "Teclado", 10)
    registrar_producto("P002", "Mouse", 15)

    for producto in listar_productos():
        print(producto)


if __name__ == "__main__":
    main()