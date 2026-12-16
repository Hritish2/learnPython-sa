class currency:

    def __init__(self, amount):
        self.amount = amount

    def format_currency(self):
            try:
                 return f"NRs.{self.amount:,.2f}"
            except ValueError:
                return "Invalid amount. Please provide a valid number."





