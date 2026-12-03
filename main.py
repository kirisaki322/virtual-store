"""Интерактивное меню виртуального магазина."""

from decimal import Decimal, InvalidOperation

from cart import Cart
from products import Catalog


STARTER_PRODUCTS = [
    ("Термос", "Туризм", "1790.00", "0.55", "Стальной термос объёмом 0,75 л"),
    ("Блокнот", "Канцелярия", "249.90", "0.18", "Блокнот A5 в клетку"),
    ("Наушники", "Электроника", "2490.00", "0.24", "Проводные наушники"),
    ("Палатка", "Туризм", "6390.00", "2.70", "Двухместная палатка"),
    ("Карандаш", "Канцелярия", "39.50", "0.01", "Графитовый карандаш HB"),
    ("Настольная лампа", "Дом", "1190.00", "0.74", "Светодиодная лампа"),
]


MENU = """
Виртуальный магазин
1. Показать каталог
2. Добавить товар в каталог
3. Редактировать товар
4. Удалить товар из каталога
5. Добавить товар в корзину
6. Убрать одну единицу из корзины
7. Показать корзину и итог
8. Отсортировать корзину
0. Выйти
"""


def create_catalog():
    catalog = Catalog()
    for name, category, price, weight, description in STARTER_PRODUCTS:
        catalog.add_product(name, category, Decimal(price), Decimal(weight), description)
    return catalog


def show_catalog(catalog):
    products = catalog.list_products()
    if not products:
        print("Каталог пуст.")
    for product in products:
        print(
            f"#{product.id} {product.name} | {product.category} | "
            f"{product.price:.2f} ₽ | {product.weight} кг | {product.description}"
        )


def show_cart(items, total):
    if not items:
        print("Корзина пуста.")
    for product, count in items:
        print(
            f"#{product.id} {product.name} | {product.category} | "
            f"{product.price:.2f} ₽/шт. | {product.weight} кг/шт. | "
            f"{count} шт. | {product.price * count:.2f} ₽"
        )
    print(f"Итого — {total:.2f} ₽")


def read_product(current=None):
    def field(label, default=""):
        suffix = f" [{default}]" if current is not None else ""
        return input(f"{label}{suffix} > ").strip() or default

    name = field("Название", current.name if current else "")
    category = field("Категория", current.category if current else "")
    price = field("Цена, ₽", str(current.price) if current else "")
    weight = field("Вес, кг", str(current.weight) if current else "")
    description = field("Описание", current.description if current else "")
    return (
        name,
        category,
        Decimal(price.replace(",", ".")),
        Decimal(weight.replace(",", ".")),
        description,
    )


def read_id():
    return int(input("Номер товара > "))


def choose(options):
    for number, (label, _) in enumerate(options, start=1):
        print(f"{number}. {label}")
    choice = int(input("Выбор > "))
    if not 1 <= choice <= len(options):
        raise ValueError("Выберите пункт из списка")
    return options[choice - 1][1]


def show_sorted_cart(cart):
    print("Алгоритм")
    algorithm = choose([
        ("Пузырьковая", "bubble"),
        ("Вставками", "insertion"),
        ("Быстрая", "quick"),
        ("Слиянием", "merge"),
    ])
    print("Критерий")
    criterion = choose([("Цена", "price"), ("Вес", "weight"), ("Категория", "category")])
    print("Порядок")
    descending = choose([("По возрастанию", False), ("По убыванию", True)])
    show_cart(cart.sorted_items(algorithm, criterion, descending), cart.total())


def main():
    catalog = create_catalog()
    cart = Cart(catalog)
    while True:
        print(MENU)
        try:
            match input("Действие > ").strip():
                case "0":
                    return
                case "1":
                    show_catalog(catalog)
                case "2":
                    product = catalog.add_product(*read_product())
                    print(f"Товар #{product.id} добавлен.")
                case "3":
                    product_id = read_id()
                    current = catalog.get_product(product_id)
                    catalog.edit_product(product_id, *read_product(current))
                    print("Товар обновлён.")
                case "4":
                    product_id = read_id()
                    if cart.quantity(product_id):
                        raise ValueError("Сначала уберите все единицы этого товара из корзины")
                    catalog.delete_product(product_id)
                    print("Товар удалён из каталога.")
                case "5":
                    cart.add(read_id())
                    print("Товар добавлен в корзину.")
                case "6":
                    cart.remove(read_id())
                    print("Одна единица товара убрана из корзины.")
                case "7":
                    show_cart(cart.items(), cart.total())
                case "8":
                    show_sorted_cart(cart)
                case _:
                    print("Выберите пункт меню от 0 до 8.")
        except KeyError:
            print("Товар с таким номером не найден.")
        except InvalidOperation:
            print("Введите корректные числовые значения цены и веса.")
        except ValueError as error:
            print(error)
        except (EOFError, KeyboardInterrupt):
            print()
            return


if __name__ == "__main__":
    main()
