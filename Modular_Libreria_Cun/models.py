# models.py
from dataclasses import dataclass, asdict
from abc import ABC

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
