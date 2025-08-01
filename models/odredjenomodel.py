from mysql.connector import Error
from baza.connections import Database
from baza.greske import Greske


class OdredjenoModel:

    tablename = "odredjeno"

    ''' Unos novos mesta u bazu '''
    def insert_odredjeno(self, id_zaposlenog, datum_zavrsetka):
        try:
            schema = "id_zaposlenog_odredjeno, datum_zavrsetka"
            value = (id_zaposlenog, datum_zavrsetka)
            connection = Database()
            connection.insert(self.tablename, schema, value)
        except Error as e:
            Greske("Problem unosa odredjenog radnog vremena - OdredjenoModel.insert_odredjeno", e)

    def pronadji_zaposleni_odredjeno(self, id_zaposleni):
        try:
            connection = Database()
            condition = "id_zaposlenog_odredjeno"
            value = id_zaposleni
            select_columns = "datum_zavrsetka"
            rezultat = connection.select_where(self.tablename, select_columns, condition, value)
            return rezultat
        except Error as e:
            Greske("Greska pronadji u tabeli odredjeno radno vreme za zaposlenog - OdredjenoModel.pronadji_zaposleni_odredjeno", e)

    def update_zaposleni_odredjeno(self, id_zaposleni, datum_zavrsetka):
        try:
            set_condition = 'datum_zavrsetka="{}"'.format(datum_zavrsetka)
            filter_condition = ' id_zaposlenog_odredjeno={}'.format(id_zaposleni)
            connection = Database()
            connection.update(self.tablename, set_condition, filter_condition)
        except Error as e:
            Greske("Problem prilikom azuriranja datuma zavrsetka zaposlenja na odredjeno - OdredjenoModel.update_zaposleni_odredjeno", e)

    def delete_odredjeno(self, id_zaposlenog):
        # Brisanje iz baze podataka
        try:
            delete_condition = "id_zaposlenog_odredjeno={}".format(id_zaposlenog)
            connection = Database()
            connection.delete(self.tablename, delete_condition)
        except Error as e:
            Greske("Hmmmm, neka greška prilikom brisanja radnika iz tabele Odredjeno - OdredjenoModel.delete_odredjeno", e)
