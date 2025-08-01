from mysql.connector import Error
from baza.connections import Database
from baza.greske import Greske


class ZvanjaModel:

    tablename = "zvanja"

    ''' Unos novos mesta u bazu '''
    def insert_zvanje(self, naziv):
        try:
            schema = "naziv"
            value = (naziv,)
            connection = Database()
            connection.insert(self.tablename, schema, value)
        except Error as e:
            Greske("Problem unosa zvanja - ZvanjeaModel.insert_zvanje", e)

    def pronadji_zvanje(self, id_zvanja):
        select_columns = "*"
        condition = 'idzvanja'
        value = id_zvanja
        connection = Database()
        pronadjene_stavke = connection.select_where(self.tablename, select_columns, condition, value)
        return pronadjene_stavke

    ''' Citanje svih zvanja iz baze '''
    def read(self):
        try:
            connection = Database()
            order = "naziv"
            select_columns = "*"
            sva_mesta = connection.select(self.tablename, select_columns, order)
            return sva_mesta
        except Error as e:
            Greske("Greska citanje svih zvanja - ZvanjaModel.read", e)

    ''' Azuriranje naziva zvanja '''
    def update_zvanje(self, naziv, idzvanja):
        # Ažuriranje baze podataka
        try:
            set_condition = 'naziv="{}"'.format(naziv)
            filter_condition = ' idzvanja={}'.format(idzvanja)
            connection = Database()
            connection.update(self.tablename, set_condition, filter_condition)
        except Error as e:
            Greske("Problem prilikom izmena zvanja - ZvanjeModel.update_zvanje", e)

    '''ovde ide provera da li je zvanje dodeljena nekom zaposlenom, ako jeste - onda ne moze da se brise'''

    def zvanje_postoji_u_zaposlenom(self, id_zvanja):
        try:
            tabela = 'zaposleni'
            connection = Database()
            select_columns = "*"
            condition = 'id_zvanje'
            value = id_zvanja
            rezultat = connection.select_where(tabela, select_columns, condition, value)
            return rezultat
        except Error as e:
            Greske("Greska pronalazenje radnog mesta po ID u tabeli zaposleni - MestoModel.radno_mesto_postoji_u_zaposlenom", e)


    ''' Brisanje mesta '''
    def delete_zvanje(self, id_zvanja):
        # Brisanje iz baze podataka
        try:
            delete_condition = "idzvanja={}".format(id_zvanja)
            connection = Database()
            connection.delete(self.tablename, delete_condition)
        except Error as e:
            Greske("Hmmmm, neka greška prilikom brisanja zvanja - ZvanjaModel.delete_zvanje", e)

    def grupisi_zaposlene_po_zvanjima(self):
        try:
            kolona = 'zvanja.naziv, count(zaposleni.id_zvanje) as broj_zaposlenih'
            inner_join = "zaposleni on zvanja.idzvanja=zaposleni.id_zvanje"
            group = 'zvanja.naziv'
            connection = Database()
            rezultat = connection.select_join(kolona, self.tablename, inner_join, group)
            return rezultat
        except Error as e:
            Greske(
                "Greska grupisanja zvanja po vrstama - ZvanjaModel-grupisi_zaposlene_po_zvanjima",
                e)