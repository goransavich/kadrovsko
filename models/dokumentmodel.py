from mysql.connector import Error
from baza.connections import Database
from baza.greske import Greske

class DokumentModel:
    tablename = "dokumenti"

    ''' Unos novog dokumenta u bazu '''

    def insert_dokument(self, original_naziv_dokumenta, naziv_dokumenta_folder, tip_dokumenta, velicina_dokumenta_mb, tab, zaposleni_id):
        try:
            schema = "naziv_original, naziv_random, tip, velicina, naziv_taba, zaposleni_id"
            value = (original_naziv_dokumenta, naziv_dokumenta_folder, tip_dokumenta, velicina_dokumenta_mb, tab, zaposleni_id)
            connection = Database()
            connection.insert(self.tablename, schema, value)
        except Error as e:
            Greske("Problem unosa dokumenta - DokumentModel.insert_dokument", e)

    def pronadji_dokumente_tab(self, zaposleni_id, tab):
        try:
            select_columns = "iddokumenti, naziv_original, tip, velicina"
            condition1 = 'zaposleni_id'
            value1 = zaposleni_id
            condition2 = "naziv_taba"
            value2 = "tab" + str(tab)
            order = "iddokumenti"
            connection = Database()
            pronadjene_stavke = connection.select_two_where(self.tablename, select_columns, condition1, value1, condition2, value2, order)
            return pronadjene_stavke
        except Error as e:
            Greske("Greska pronadji dokumente u tabu - DokumentModel.pronadji_dokumente_tab", e)

    def pronadji_dokument(self, id_dokumenta):
        try:
            select_columns = "naziv_random"
            condition = 'iddokumenti'
            value = id_dokumenta
            connection = Database()
            pronadjene_stavke = connection.select_where(self.tablename, select_columns, condition, value)
            return pronadjene_stavke
        except Error as e:
            Greske("Greska u pronalazenju dokumenta u tabeli - DokumentModel.pronadji_dokument", e)

    def obrisi_dokument_baza(self, id_dokumenta):
        # Brisanje iz baze podataka
        try:
            delete_condition = "iddokumenti='{}'".format(id_dokumenta)
            connection = Database()
            connection.delete(self.tablename, delete_condition)
        except Error as e:
            Greske("Greška prilikom brisanja dokumenta! - DokumentModel.delete_dokument_baza", e)

    def obrisi_dokumenta_zaposlenog(self, id_zaposlenog):
        # Brisanje iz baze podataka
        try:
            delete_condition = "zaposleni_id='{}'".format(id_zaposlenog)
            connection = Database()
            connection.delete(self.tablename, delete_condition)
        except Error as e:
            Greske("Greška prilikom brisanja dokumenata! - DokumentModel.obrisi_dokumenta_zaposlenog", e)
