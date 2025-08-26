import csv
from datetime import datetime


class Order:
    discount_rate = 0.0
    products_file = "products.csv"
    log_file = "log.txt"

    def __init__(self):
        self.items = []

    @classmethod
    def _write_log(cls, message):
        with open(cls.log_file, "a") as f:
            f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {message}\n")

    @staticmethod
    def log_action(func):
        def wrapper(self, *args, **kwargs):
            Order._write_log(f"Executed {func.__name__}")
            return func(self, *args, **kwargs)
        return wrapper

    @log_action
    def add_item_by_id(self, product_id, quantity):
        with open(self.products_file, newline="") as f:
            reader = list(csv.reader(f))
            reader.pop(0)

            for row in reader:
                pid, name, price = row
                if int(pid) == product_id:
                    total = int(price) * quantity
                    self.items.append((name, quantity, total))
                    self._write_log(f"Added item: {name} (x{quantity}) - Total: {total}")
                    return
        self._write_log(f"Invalid product ID attempt: {product_id}")

    @log_action
    def calculate_total(self):
        subtotal = sum(item[2] for item in self.items)
        discount_amount = subtotal * self.discount_rate
        final_total = subtotal - discount_amount
        self._write_log(f"Calculated total with discount: {final_total}")
        return final_total

    @classmethod
    @log_action
    def set_discount(cls, discount_rate):
        cls.discount_rate = discount_rate
        cls._write_log(f"Discount set to {int(discount_rate * 100)}%")

    @staticmethod
    def is_valid_product_id(product_id):
        with open(Order.products_file, newline="") as f:
            reader = list(csv.reader(f))
            reader.pop(0)
            for row in reader:
                if int(row[0]) == product_id:
                    return True
        Order._write_log(f"Invalid product ID attempt: {product_id}")
        return False

if __name__ == "__main__":

    order = Order()
    order.add_item_by_id(1, 2)

    Order.set_discount(0.10)

    total = order.calculate_total()
    print(f"Final Total: {total}")

    print("Check log.txt for detailed logs")
