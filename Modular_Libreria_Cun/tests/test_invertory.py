# tests/test_inventory.py
import unittest
from inventory import Inventory
from exceptions import ProductNotFoundError, InvalidProductDataError

class TestInventory(unittest.TestCase):
    def setUp(self):
        self.inv = Inventory()

    def test_add_get_remove(self):
        p = self.inv.add_product({
            "name": "Libro A",
            "price": 10.0,
            "stock": 5,
            "category": "book",
            "author": "Autor",
            "isbn": "123"
        })
        pid = p.id
        retrieved = self.inv.get_product(pid)
        self.assertEqual(retrieved.name, "Libro A")
        self.inv.remove_product(pid)
        with self.assertRaises(ProductNotFoundError):
            self.inv.get_product(pid)

    def test_invalid_add(self):
        with self.assertRaises(InvalidProductDataError):
            self.inv.add_product({
                "name": "X",
                "price": -1,
                "stock": 1,
                "category": "accessory"
            })

if __name__ == "__main__":
    unittest.main()
