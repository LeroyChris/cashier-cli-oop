class PriceComponent:
    """Base price component class that tracks subtotal and final total."""

    def __init__(self, subtotal):
        self.subtotal = subtotal
        self.total_amount = subtotal
