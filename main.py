import sqlite3

connection = sqlite3.connect("chinook.db")
cursor = connection.cursor()

# Fetch all customers
cursor.execute("SELECT CustomerId, FirstName, LastName FROM Customers")
rows = cursor.fetchall()

for row in rows:
    print(row)

# Insert a new customer
cursor.execute("""
    INSERT INTO Customers (FirstName, LastName, Country, Email)
    VALUES (?, ?, ?, ?)
""", ("Roy", "Cheruiyot", "Kenya", "roy@example.com"))

connection.commit()  # IMPORTANT

cursor.execute("""
    UPDATE Customers
    SET Email = ?
    WHERE CustomerId = ?
""", ("roy.new@example.com", 60))

connection.commit()
