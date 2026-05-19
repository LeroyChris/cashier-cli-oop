from module.PriceComponent import PriceComponent


class Tax(PriceComponent):
    """Add a 10% VAT component to the base subtotal."""

    def __init__(self, subtotal):
        super().__init__(subtotal)
        self.tax_amount = self.subtotal * 0.1
        self.total_amount += self.tax_amount
