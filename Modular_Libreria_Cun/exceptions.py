# exceptions.py
class InventoryException(Exception):
    """Clase base para las excepciones del inventario."""
    pass

class ProductNotFoundError(InventoryException):
    """Error cuando un producto no existe."""
    pass

class InvalidProductDataError(InventoryException):
    """Error cuando los datos del producto son inválidos."""
    pass
