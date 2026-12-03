"""Корзина с количеством, сортировкой и подсчётом стоимости."""

from decimal import Decimal

from sorting import sort_items


class Cart:
    def __init__(self, catalog):
        self._catalog = catalog
        self._quantities = {}

    def quantity(self, product_id):
        return self._quantities.get(product_id, 0)

    def add(self, product_id):
        self._catalog.get_product(product_id)
        self._quantities[product_id] = self.quantity(product_id) + 1

    def remove(self, product_id):
        count = self._quantities[product_id]
        if count == 1:
            del self._quantities[product_id]
        else:
            self._quantities[product_id] = count - 1

    def items(self):
        return [
            (self._catalog.get_product(product_id), count)
            for product_id, count in self._quantities.items()
        ]

    def sorted_items(self, algorithm, criterion, descending=False):
        keys = {
            "price": lambda line: line[0].price,
            "weight": lambda line: line[0].weight,
            "category": lambda line: line[0].category.casefold(),
        }
        return sort_items(self.items(), algorithm, keys[criterion], descending)

    def total(self):
        return sum((product.price * count for product, count in self.items()), Decimal("0.00"))
