import mysql.connector as conn
from mysql.connector import Error
from baza.greske import Greske
# Connect to database


class Database:
    con = None

    def __init__(self):
        try:
            self.con = conn.connect(host='localhost', database='kadrovsko', user='root', password='UrLe19023009')
        except Error as e:
            Greske("Greska prilikom povezivanja na bazu", e)

    def select(self, tablename, select_columns, order=None):
        if order is None:
            query_select = "SELECT {1} from {0}".format(tablename, select_columns)
        else:
            query_select = "SELECT {1} from {0} ORDER by {2}".format(tablename, select_columns, order)
        cursor = self.con.cursor()
        cursor.execute(query_select)
        rezultat = cursor.fetchall()
        cursor.close()
        self.con.close()
        return rezultat

    def select_last(self, tablename, select_columns, order):
        query_select = "SELECT {1} from {0} ORDER by {2} desc limit 1".format(tablename, select_columns, order)
        cursor = self.con.cursor()
        cursor.execute(query_select)
        rezultat = cursor.fetchall()
        cursor.close()
        self.con.close()
        return rezultat

    def select_where(self, tablename, select_columns, condition, value, order=None):
        if order is None:
            query_select = "SELECT {1} from {0} WHERE {2} = '{3}'".format(tablename, select_columns, condition, value)
        else:
            query_select = "SELECT {1} from {0} WHERE {2} = '{3}' ORDER by {4}".format(tablename, select_columns, condition, value, order)
        cursor = self.con.cursor()
        cursor.execute(query_select)
        rezultat = cursor.fetchall()
        cursor.close()
        self.con.close()
        return rezultat

    def select_two_where(self, tablename, select_columns, condition1, value1, condition2, value2, order=None):
        if order is None:
            query_select = "SELECT {1} from {0} WHERE {2} = '{3}' AND {4} = '{5}'".format(tablename, select_columns, condition1, value1, condition2, value2)
        else:
            query_select = "SELECT {1} from {0} WHERE {2} = '{3}' AND {4} = '{5}' ORDER by {6}".format(tablename, select_columns, condition1, value1, condition2, value2, order)
        cursor = self.con.cursor()
        cursor.execute(query_select)
        rezultat = cursor.fetchall()
        cursor.close()
        self.con.close()
        return rezultat

    def select_two_where_null(self, tablename, select_columns, condition1, value1, condition2, order=None):
        if order is None:
            query_select = "SELECT {1} from {0} WHERE {2} = '{3}' AND {4} IS NULL".format(tablename, select_columns, condition1, value1, condition2)
        else:
            query_select = "SELECT {1} from {0} WHERE {2} = '{3}' AND {4} IS NULL ORDER by {5}".format(tablename, select_columns, condition1, value1, condition2, order)
        cursor = self.con.cursor()
        cursor.execute(query_select)
        rezultat = cursor.fetchall()
        cursor.close()
        self.con.close()
        return rezultat

    def select_where_na_datum(self, tablename, select_columns, condition1, value1, condition2, value2, order=None):
        if order is None:
            query_select = "SELECT {1} from {0} WHERE {2} = '{3}' AND {4} <= '{5}'".format(tablename, select_columns, condition1, value1, condition2, value2)
        else:
            query_select = "SELECT {1} from {0} WHERE {2} = '{3}' AND {4} <= '{5}' ORDER by {6}".format(tablename, select_columns, condition1, value1, condition2, value2, order)
        cursor = self.con.cursor()
        cursor.execute(query_select)
        rezultat = cursor.fetchall()
        cursor.close()
        self.con.close()
        return rezultat

    def select_three_where_na_datum(self, tablename, select_columns, condition1, value1, condition2, value2, condition3, value3, order=None):
        if order is None:
            query_select = "SELECT {1} from {0} WHERE {2} = '{3}' AND {4} <= '{5}' AND {6} = '{7}'".format(tablename, select_columns, condition1, value1, condition2, value2, condition3, value3)
        else:
            query_select = "SELECT {1} from {0} WHERE {2} = '{3}' AND {4} <= '{5}' AND {6} = '{7}' ORDER by {8}".format(tablename, select_columns, condition1, value1, condition2, value2, condition3, value3, order)
        cursor = self.con.cursor()
        cursor.execute(query_select)
        rezultat = cursor.fetchall()
        cursor.close()
        self.con.close()
        return rezultat

    def insert(self, tablename, schema, value):
        # ako vrednost value ima samo jednu kolonu, onda mora da se ukloni zarez na kraju tupla
        if len(value) == 1:
            values = str(value)[:-2] + str(value)[-1]
        else:
            values = value
        query_insert = "INSERT INTO {0} ({1}) VALUES {2}".format(tablename, schema, values)
        cursor = self.con.cursor()
        cursor.execute(query_insert)
        self.con.commit()
        cursor.close()
        self.con.close()

    def update(self, tablename, set_condition, filter_condition):
        query_update = "UPDATE {0} SET {1} WHERE {2}".format(tablename, set_condition, filter_condition)
        cursor = self.con.cursor()
        cursor.execute(query_update)
        self.con.commit()
        cursor.close()
        self.con.close()

    def select_join(self, select_columns, iz_tabele, join1, group):
        query_select = "SELECT {0} FROM {1} INNER JOIN {2} GROUP BY {3}".format(select_columns, iz_tabele, join1, group)
        cursor = self.con.cursor()
        cursor.execute(query_select)
        rezultat = cursor.fetchall()
        cursor.close()
        self.con.close()
        return rezultat

    def select_count(self, tablename, where_column, datum_poc, datum_zav, where_column2, value2, where_column3):
        query_select_count = "SELECT COUNT(*) FROM {0} WHERE {6} = {5} AND ({1} BETWEEN '{2}' AND '{3}' or {4} BETWEEN '{2}' AND '{3}' OR('{2}' BETWEEN {1} AND {4}) OR('{3}' BETWEEN {1} AND {4}))".format(tablename, where_column, datum_poc, datum_zav, where_column2, value2, where_column3)
        cursor = self.con.cursor()
        cursor.execute(query_select_count)
        rezultat = cursor.fetchone()[0]
        cursor.close()
        self.con.close()
        return rezultat > 0

    def delete(self, tablename, delete_condition):
        query_delete = "DELETE FROM {0} WHERE {1}".format(tablename, delete_condition)
        cursor = self.con.cursor()
        cursor.execute(query_delete)
        self.con.commit()
        cursor.close()
        self.con.close()

    def select_last_where(self, tablename, select_columns, condition, value, order):
        query_select = "SELECT {1} from {0} WHERE {2} = {3} ORDER BY {4}".format(tablename, select_columns, condition, value, order)
        cursor = self.con.cursor()
        cursor.execute(query_select)
        rezultat = cursor.fetchall()
        cursor.close()
        self.con.close()
        return rezultat

    def select_sum_group(self, select_columns, tablename, group, order=None):
        if order is None:
            query_select_sum = "SELECT {0} from {1} group by {2}".format(select_columns, tablename, group)
        else:
            query_select_sum = "SELECT {0} from {1} group by {2} ORDER by {3}".format(select_columns, tablename, group, order)
        cursor = self.con.cursor()
        cursor.execute(query_select_sum)
        rezultat = cursor.fetchall()
        cursor.close()
        self.con.close()
        return rezultat

    def select_where_join(self, select_columns, iz_tabele, join1, join2, join3, where_condition):
        query_select = "SELECT {0} FROM {1} join {2} join {3} join {4} WHERE {5}".format(select_columns, iz_tabele, join1, join2, join3, where_condition)
        cursor = self.con.cursor()
        cursor.execute(query_select)
        rezultat = cursor.fetchall()
        cursor.close()
        self.con.close()
        return rezultat
