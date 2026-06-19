import sqlite3
from sqlite3 import Error


def connect_to_sqlite3():
    try:
        conn = sqlite3.connect("hello.db")
        print("connection object is created")
        return conn
    except Error as e:
        print(e)
        return None


conn = connect_to_sqlite3()


def create_table(conn):
    cur = conn.cursor()
    cur.execute("create table employee(id integer primary key, name text)")
    print("table is created Successfully")
    conn.commit()


#create_table(conn)


def insert_data(conn):
    cur = conn.cursor()
    cur.execute("insert into employee(id, name) values (1, 'vinoth')")
    cur.execute("insert into employee(id, name) values (2, 'lokesh')")
    cur.execute("insert into employee(id, name) values (3, 'loki')")
    conn.commit()


#insert_data(conn)


def fetch_data(conn):
    cur = conn.cursor()
    cur.execute("select id, name from employee")
    for row in cur:
        print(row)


fetch_data(conn)


def update_data(conn):
    cur = conn.cursor()
    cur.execute("update employee set name = 'sibi' where id = 3")
    conn.commit()


#update_data(conn)
#fetch_data(conn)


def delete_data(conn):
    cur = conn.cursor()
    cur.execute("delete from employee where id = 1")
    conn.commit()


#delete_data(conn)
#fetch_data(conn)
