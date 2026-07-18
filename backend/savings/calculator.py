class SavingsCalculator:
    """Calculate estimated savings for a brand-vs-generic medicine recommendation."""

    def calculate(self, brand_price: float, generic_price: float) -> dict:
        savings = brand_price - generic_price
        return {
            'estimated_brand_price': round(brand_price, 2),
            'estimated_generic_price': round(generic_price, 2),
            'estimated_savings': round(max(savings, 0.0), 2),
        }
