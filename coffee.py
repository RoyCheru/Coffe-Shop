from order import Order

class Coffee:
    def __init__(self, name):
        self.name = name

    
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if isinstance(value, str) and len(value) >= 3:
            self._name = value
        else:
            raise ValueError("Coffee name must be a string with at least 3 characters.")

    # RELATIONSHIPS
    def orders(self):
        """Return all Order instances for this coffee."""
        return [order for order in Order.all if order.coffee == self]

    def customers(self):
        """Return unique Customer instances that ordered this coffee."""
        return list({order.customer for order in self.orders()})

    # AGGREGATE METHODS
    def num_orders(self):
        """Return number of orders for this coffee."""
        return len(self.orders())

    def average_price(self):
        """Return the average price of this coffee based on all orders."""
        orders = self.orders()
        if not orders:
            return 0
        return sum(order.price for order in orders) / len(orders)
