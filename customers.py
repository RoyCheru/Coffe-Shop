from order import Order

class Customer:
    def __init__(self, name):
        self.name = name

    # NAME PROPERTY
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if isinstance(value, str) and 1 <= len(value) <= 15:
            self._name = value
        else:
            raise ValueError("Customer name must be a string between 1 and 15 characters.")

    # RELATIONSHIPS
    def orders(self):
        """Return all Order instances for this customer."""
        return [order for order in Order.all if order.customer == self]

    def coffees(self):
        """Return unique Coffee instances ordered by this customer."""
        return list({order.coffee for order in self.orders()})

    # CREATE ORDER
    def create_order(self, coffee, price):
        """Creates a new Order for this customer."""
        return Order(self, coffee, price)

    @classmethod
    def most_aficionado(cls, coffee):
        """Return the customer who spent the most on the given coffee."""
        # Filter orders only for that coffee
        coffee_orders = [order for order in Order.all if order.coffee == coffee]

        if not coffee_orders:
            return None

        # Calculate spending per customer
        spending = {}
        for order in coffee_orders:
            spending[order.customer] = spending.get(order.customer, 0) + order.price

        # customer with highest spending
        return max(spending, key=spending.get)
