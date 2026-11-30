
import sqlite3

con = sqlite3.connect("hotel.db")
cur = con.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS customer (
    id INTEGER PRIMARY KEY,
    name TEXT,
    phone TEXT,
    room INTEGER,
    days INTEGER,
    amount INTEGER
)
""")

con.commit()


cur = con.cursor()

while True:

    print("\n===== HOTEL MANAGEMENT SYSTEM =====")
    print("1. Add Customer")
    print("2. Display Customers")
    print("3. Search Customer")
    print("4. Delete Customer")
    print("5. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:

        id = int(input("Enter Customer ID: "))
        name = input("Enter Customer Name: ")
        phone = input("Enter Phone Number: ")
        room = int(input("Enter Room Number: "))
        days = int(input("Enter Number of Days: "))

        amount = days * 1000

        query = "INSERT INTO customer VALUES (?,?,?,?,?,?)"
        data = (id, name, phone, room, days, amount)

        cur.execute(query, data)
        con.commit()

        print("Customer Added Successfully!")
        print("Total Bill:", amount)

    elif ch == 2:

        cur.execute("SELECT * FROM customer")

        records = cur.fetchall()

        for row in records:
            print(row)

    elif ch == 3:

        id = int(input("Enter Customer ID: "))

        cur.execute("SELECT * FROM customer WHERE id=?", (id,))

        record = cur.fetchone()

        if record:
            print(record)
        else:
            print("Customer Not Found!")

    elif ch == 4:

        id = int(input("Enter Customer ID to Delete: "))

        cur.execute("DELETE FROM customer WHERE id=?", (id,))
        con.commit()

        print("Customer Deleted Successfully!")

    elif ch == 5:

        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

cur.close()
con.close()
