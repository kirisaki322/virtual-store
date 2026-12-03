"""Товар и операции с каталогом."""

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Product:
    id: int
    name: str
    category: str
    price: Decimal
    weight: Decimal
    description: str

    def __post_init__(self):
        if not self.name.strip() or not self.category.strip():
            raise ValueError("Введите название и категорию")
        if not self.price.is_finite() or self.price < 0:
            raise ValueError("Цена должна быть неотрицательным числом")
        if self.price != self.price.quantize(Decimal("0.01")):
            raise ValueError("Укажите цену с точностью до копеек")
        if not self.weight.is_finite() or self.weight < 0:
            raise ValueError("Вес должен быть неотрицательным числом")


class Catalog:
    def __init__(self):
        self._products = {}
        self._next_id = 1

    def add_product(self, name, category, price, weight, description):
        product = Product(self._next_id, name, category, price, weight, description)
        self._products[product.id] = product
        self._next_id += 1
        return product

    def edit_product(self, product_id, name, category, price, weight, description):
        self.get_product(product_id)
        product = Product(product_id, name, category, price, weight, description)
        self._products[product_id] = product
        return product

    def delete_product(self, product_id):
        return self._products.pop(product_id)

    def get_product(self, product_id):
        return self._products[product_id]

    def list_products(self):
        return list(self._products.values())
