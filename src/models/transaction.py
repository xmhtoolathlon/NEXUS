"""Transaction model for NEXUS framework."""
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP


class Transaction:
    """Financial transaction model."""
    
    def __init__(self, amount, currency='USD'):
        self.amount = Decimal(str(amount))
        self.currency = currency
        self.timestamp = datetime.now()
        self.status = 'pending'
        self.reference = None
        
    def convert_currency(self, target_currency, exchange_rate):
        """
        Convert transaction to different currency.
        
        # FIXME: Currency conversion loses precision
        # Float multiplication causes rounding errors
        """
        converted = float(self.amount) * exchange_rate
        return Transaction(converted, target_currency)
        
    def apply_fee(self, fee_percent):
        """Apply transaction fee."""
        fee = self.amount * Decimal(str(fee_percent)) / 100
        return self.amount - fee.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
