import csv
import sqlite3
from sqlite3 import Error

def create_connection(db_file):
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        print(sqlite3.version)
    except Error as e:
        print(e)
    return conn

def create_table(conn, table_name, columns):
    sql = f''' CREATE TABLE IF NOT EXISTS {table_name} '''
    column_str = ', '.join([f'{column[0]} {column[1]}' for column in columns])
    sql += f'({column_str})'
    try:
        c = conn.cursor()
        c.execute(sql)
    except Error as e:
        print(e)

def insert_into_table(conn, table_name, data):
    sql = f''' INSERT INTO {table_name} VALUES '''
    value_str = ', '.join(['?'] * len(data))
    sql += f'({value_str})'
    try:
        c = conn.cursor()
        c.execute(sql, data)
        conn.commit()
    except Error as e:
        print(e)

def csv_to_sql(conn, csv_file, table_name):
    with open(csv_file, 'r') as file:
        reader = csv.reader(file)
        columns = next(reader)
        column_types = ['TEXT' for _ in range(len(columns))]
        create_table(conn, table_name, list(zip(columns, column_types)))
        for row in reader:
            insert_into_table(conn, table_name, row)

def main():
    database = 'database.db'
    csv_file = 'data.csv'
    table_name = 'my_table'
    conn = create_connection(database)
    csv_to_sql(conn, csv_file, table_name)
    conn.close()

if __name__ == '__main__':
    main()