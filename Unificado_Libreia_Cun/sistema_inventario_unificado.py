# sistema_inventario_unificado.py
from abc import ABC
from dataclasses import dataclass, asdict
import json

# --- Excepciones ---
class InventoryException(Exception):
    pass

class ProductNotFoundError(InventoryException):
    pass

class InvalidProductDataError(InventoryException):
    pass

# --- Modelos ---
@dataclass
class Product(ABC):
    id: int
    name: str
    price: float
    stock: int
    category: str

    def to_dict(self):
        return asdict(self)

@dataclass
class Book(Product):
    author: str = ""
    isbn: str = ""
    category: str = "book"

@dataclass
class Notebook(Product):
    size: str = ""
    pages: int = 0
    category: str = "notebook"

@dataclass
class Accessory(Product):
    description: str = ""
    category: str = "accessory"

# --- Inventario ---
class Inventory:
    def __init__(self):
        self.products = {}
        self._next_id = 1

    def _generate_id(self):
        pid = self._next_id
        self._next_id += 1
        return pid

    def add_product(self, data):
        if data.get("price", 0) <= 0 or data.get("stock", -1) < 0:
            raise InvalidProductDataError("Datos inválidos.")
        pid = self._generate_id()
        data["id"] = pid
        cat = data.get("category", "accessory")
        if cat == "book":
            p = Book(**data)
        elif cat == "notebook":
            p = Notebook(**data)
        else:
            p = Accessory(**data)
        self.products[pid] = p
        return p

    def get_product(self, pid):
        if pid not in self.products:
            raise ProductNotFoundError(f"Producto {pid} no encontrado")
        return self.products[pid]

    def update_product(self, pid, **kwargs):
        p = self.get_product(pid)
        for k, v in kwargs.items():
            if hasattr(p, k):
                setattr(p, k, v)
        return p

    def remove_product(self, pid):
        if pid not in self.products:
            raise ProductNotFoundError(f"Producto {pid} no encontrado")
        del self.products[pid]

    def list_products(self):
        return list(self.products.values())

    def save_to_file(self, path):
        data = [asdict(p) for p in self.products.values()]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_from_file(self, path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                arr = json.load(f)
        except FileNotFoundError:
            return
        for item in arr:
            cat = item.get("category", "accessory")
            if cat == "book":
                p = Book(**item)
            elif cat == "notebook":
                p = Notebook(**item)
            else:
                p = Accessory(**item)
            self.products[p.id] = p
        self._next_id = max(self.products.keys(), default=0) + 1

# --- CLI ---
def print_product(p):
    print(json.dumps(asdict(p), ensure_ascii=False, indent=2))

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
        except InventoryException as e:
            print("Error:", e)
        except ValueError:
            print("Entrada inválida. Verifica números.")
        except Exception as e:
            print("Error inesperado:", e)

if __name__ == "__main__":
    menu()
