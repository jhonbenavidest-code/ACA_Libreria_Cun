# inventory.py
import json
from dataclasses import asdict
from models import Book, Notebook, Accessory
from exceptions import ProductNotFoundError, InvalidProductDataError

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

