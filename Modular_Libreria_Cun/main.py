# main.py
from inventory import Inventory
from exceptions import InventoryException
from utils import print_product

def menu():
    inv = Inventory()
    inv.load_from_file("inventory.json")

    while True:
        print("\n--- Librería Universitaria CUN ---")
        print("1. Agregar producto")
        print("2. Consultar producto")
        print("3. Modificar producto")
        print("4. Eliminar producto")
        print("5. Listar productos")
        print("6. Guardar y salir")
        op = input("Opción: ")

        try:
            if op == "1":
                nombre = input("Nombre: ")
                precio = float(input("Precio: "))
                stock = int(input("Stock: "))
                cat = input("Categoría (book/notebook/accessory): ").lower()
                extra = {}

                if cat == "book":
                    extra["author"] = input("Autor: ")
                    extra["isbn"] = input("ISBN: ")
                elif cat == "notebook":
                    extra["size"] = input("Tamaño: ")
                    extra["pages"] = int(input("Páginas: "))
                else:
                    extra["description"] = input("Descripción: ")

                data = {"name": nombre, "price": precio, "stock": stock, "category": cat}
                data.update(extra)

                p = inv.add_product(data)
                print("Producto añadido:")
                print_product(p)

            elif op == "2":
                pid = int(input("ID: "))
                p = inv.get_product(pid)
                print_product(p)

            elif op == "3":
                pid = int(input("ID a modificar: "))
                campo = input("Campo a cambiar: ")
                val = input("Nuevo valor: ")
                if campo in ("price",): val = float(val)
                if campo in ("stock", "pages"): val = int(val)
                inv.update_product(pid, **{campo: val})
                print("Actualizado.")

            elif op == "4":
                pid = int(input("ID a eliminar: "))
                inv.remove_product(pid)
                print("Eliminado.")

            elif op == "5":
                for p in inv.list_products():
                    print_product(p)

            elif op == "6":
                inv.save_to_file("inventory.json")
                print("Guardado. Adiós")
                break

            else:
                print("Opción no válida")

        except InventoryException as e:
            print("Error:", e)
        except ValueError:
            print("Entrada inválida. Verifica números.")
        except Exception as e:
            print("Error inesperado:", e)

if __name__ == "__main__":
    menu()
4

