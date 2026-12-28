"""SQL analytics with sqlite3: sales database, joins and aggregation."""
import sqlite3
db = sqlite3.connect(":memory:"); c = db.cursor()
c.executescript("""
CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT, city TEXT);
CREATE TABLE orders(id INTEGER PRIMARY KEY, customer_id INT, product TEXT, amount REAL);
INSERT INTO customers VALUES (1,'Ava','Tehran'),(2,'Ben','Shiraz'),(3,'Cid','Tehran');
INSERT INTO orders VALUES (1,1,'laptop',1200),(2,1,'mouse',25),(3,2,'laptop',1200),(4,3,'keyboard',75),(5,2,'mouse',25);
""")
for row in c.execute("""SELECT cu.city, COUNT(*) orders, SUM(o.amount) revenue
                        FROM orders o JOIN customers cu ON cu.id=o.customer_id
                        GROUP BY cu.city ORDER BY revenue DESC"""):
    print(row)
print("top product:", c.execute("SELECT product, SUM(amount) FROM orders GROUP BY product ORDER BY 2 DESC LIMIT 1").fetchone())
