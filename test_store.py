import unittest
from decimal import Decimal
from random import Random

from cart import Cart
from main import create_catalog
from sorting import ALGORITHMS, sort_items


class StoreTests(unittest.TestCase):
    def test_cart_quantities_total_and_catalog_edits(self):
        catalog = create_catalog()
        cart = Cart(catalog)
        cart.add(2)
        cart.add(2)
        cart.add(5)
        self.assertEqual(cart.total(), Decimal("539.30"))

        updated = catalog.edit_product(
            2, "Блокнот B5", "Канцелярия", Decimal("200.00"), Decimal("0.2"), "Блокнот"
        )
        self.assertEqual(cart.items()[0], (updated, 2))
        cart.remove(2)
        self.assertEqual(cart.total(), Decimal("239.50"))
        cart.remove(2)
        self.assertEqual(cart.quantity(2), 0)
        catalog.delete_product(2)
        self.assertEqual(cart.items(), [(catalog.get_product(5), 1)])
        with self.assertRaises(KeyError):
            cart.add(2)
        with self.assertRaises(KeyError):
            cart.remove(2)

    def test_catalog_addition_and_invalid_edit(self):
        catalog = create_catalog()
        product = catalog.add_product(
            "Кружка", "Дом", Decimal("159.70"), Decimal("0.3"), "Керамика"
        )
        with self.assertRaises(ValueError):
            catalog.edit_product(
                product.id, product.name, product.category, Decimal("-1"), product.weight, ""
            )
        self.assertEqual(catalog.get_product(product.id), product)

    def test_cart_sorting_all_options(self):
        cart = Cart(create_catalog())
        for product_id in (2, 4, 3, 5, 1, 6, 2):
            cart.add(product_id)

        original = cart.items()
        keys = {
            "price": lambda line: line[0].price,
            "weight": lambda line: line[0].weight,
            "category": lambda line: line[0].category.casefold(),
        }
        for algorithm in ALGORITHMS:
            for criterion, key in keys.items():
                for descending in (False, True):
                    with self.subTest(algorithm=algorithm, criterion=criterion, descending=descending):
                        result = cart.sorted_items(algorithm, criterion, descending)
                        self.assertEqual(
                            list(map(key, result)),
                            sorted(map(key, original), reverse=descending),
                        )
                        self.assertCountEqual(result, original)
        self.assertEqual(cart.items(), original)

    def test_sorting_on_varied_inputs(self):
        random = Random(42)
        inputs = [[], [3], [3] * 30, list(range(30)), list(range(30, 0, -1))]
        inputs.extend([random.choices(range(-5, 6), k=size) for size in range(50)])
        for algorithm in ALGORITHMS:
            for values in inputs:
                for descending in (False, True):
                    self.assertEqual(
                        sort_items(values, algorithm, lambda number: number, descending),
                        sorted(values, reverse=descending),
                    )


if __name__ == "__main__":
    unittest.main()
