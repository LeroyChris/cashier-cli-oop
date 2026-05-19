from module.Tax import Tax


class TransaksiPOS(Tax):
    """Represent a restaurant point-of-sale transaction."""

    def __init__(self, customer_name, table_number):
        super().__init__(0)
        self.customer_name = customer_name
        self.table_number = table_number
        self.order_items = []

    def add_item(self, item_name, item_price, item_quantity):
        """Add a menu item to the current order and recalculate totals."""
        order_item = {
            "name": item_name,
            "price": item_price,
            "quantity": item_quantity,
        }

        self.order_items.append(order_item)
        self.subtotal += item_price * item_quantity
        self.tax_amount = self.subtotal * 0.1
        self.total_amount = self.subtotal + self.tax_amount

    def print_receipt(self):
        """Display a formatted payment receipt for the transaction."""
        print("\n" + "=" * 30)
        print(f"PAYMENT RECEIPT - TABLE {self.table_number}")
        print("=" * 30)
        print(f"Customer: {self.customer_name}")
        print("-" * 30)

        for item in self.order_items:
            line_total = item["price"] * item["quantity"]
            print(f"{item['name']}  x {item['quantity']}   Rp {line_total:,.0f}")

        print("-" * 30)
        print(f"Subtotal    : Rp {self.subtotal:,.0f}")
        print(f"VAT (10%)   : Rp {self.tax_amount:,.0f}")
        print(f"TOTAL AMOUNT: Rp {self.total_amount:,.0f}")
        print("=" * 30)

    def process_payment(self, amount_paid):
        """Validate payment and show change or a failure message."""
        if amount_paid >= self.total_amount:
            change = amount_paid - self.total_amount
            print(f"Payment successful. Change: Rp {change:,.0f}")
            return True

        print("Payment failed. Insufficient amount.")
        return False
