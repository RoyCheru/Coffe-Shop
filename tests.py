from customer import Customer
from coffee import Coffee
from order import Order

# Create customers
roy = Customer("Roy")
john = Customer("John")

# Create coffees
latte = Coffee("Latte")
mocha = Coffee("Mocha")

# Create orders
o1 = roy.create_order(latte, 4.5)
o2 = roy.create_order(mocha, 5.0)
o3 = john.create_order(latte, 3.0)
o4 = john.create_order(latte, 4.0)

# --- TESTING ---

print("----- CUSTOMER ORDERS -----")
print("Roy's orders:", roy.orders())
print("John's orders:", john.orders())

print("\n----- COFFEES PER CUSTOMER -----")
print("Roy ordered coffees:", [c.name for c in roy.coffees()])
print("John ordered coffees:", [c.name for c in john.coffees()])

print("\n----- COFFEE ORDERS -----")
print("Latte orders:", latte.orders())
print("Mocha orders:", mocha.orders())

print("\n----- CUSTOMERS WHO ORDERED EACH COFFEE -----")
print("Latte customers:", [c.name for c in latte.customers()])
print("Mocha customers:", [c.name for c in mocha.customers()])

print("\n----- AGGREGATE METHODS -----")
print("Latte num_orders:", latte.num_orders())  # should be 3
print("Latte average_price:", latte.average_price())  # (4.5+3+4)/3

print("\n----- MOST AFICIONADO -----")
top_customer = Customer.most_aficionado(latte)
print("Customer who spent most on Latte:", top_customer.name)
