from typing import List

class Cashier:

    def __init__(self, n: int, discount: int,
                 products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.customer_count = 0
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.customer_count += 1

        # Calculate the subtotal
        bill = sum(
            self.price_map[p] * a
            for p, a in zip(product, amount)
        )

        # Apply discount to every nth customer
        if self.customer_count % self.n == 0:
            bill *= (100 - self.discount) / 100

        return float(bill)