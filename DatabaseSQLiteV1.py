import sqlite3

#1 Connect to an SQLite database (or create it if it doesn't exist)
connection = sqlite3.connect('MyDB_example.db')

#2 Create a cursor object. The cursor is used to execute SQL commands and fetch results.
cursor = connection.cursor()

#3 Execute SQL commands (such as creating tables, inserting data, updating records, or querying data.)
cursor.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)''')
cursor.execute('''INSERT INTO users (name, age) VALUES (?, ?)''', ('Alice', 30), )
cursor.execute('''INSERt INTO users (name, age) VALUES (?, ?)''', ('Grace', 20))
cursor.execute('''INSERt INTO users (name, age) VALUES (?, ?)''', ('Allaadin', 150))
cursor.execute('''INSERt INTO users (name, age) VALUES (?, ?)''', ('Jeeny', 350))


#4 Commit the changes. If changed (insert, update, or delete records),
# you need to commit those changes using the commit() method
connection.commit()
##############################
##############################

# Fetch data


cursor.execute('''SELECT * FROM users''')
rows = cursor.fetchall()
for row in rows:
    print(row)

connection.close()



