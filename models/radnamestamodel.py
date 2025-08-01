from mysql.connector import Error
from baza.connections import Database
from baza.greske import Greske


class RadnaMestaModel:

    tablename = "radna_mesta"

    ''' Unos novos mesta u bazu '''
    def insert_mesto(self, naziv):
        try:
            schema = "naziv"
            value = (naziv,)
            connection = Database()
            connection.insert(self.tablename, schema, value)
        except Error as e:
            Greske("Problem unosa mesta - RadnaMestaModel.insert_mesto", e)

    def pronadji_mesto(self, id_radnog_mesta):
        select_columns = "*"
        condition = 'idradna_mesta'
        value = id_radnog_mesta
        connection = Database()
        pronadjene_stavke = connection.select_where(self.tablename, select_columns, condition, value)
        return pronadjene_stavke

    ''' Citanje svih mesta iz baze '''
    def read(self):
        try:
            connection = Database()
            order = "naziv"
            select_columns = "*"
            sva_mesta = connection.select(self.tablename, select_columns, order)
            return sva_mesta
        except Error as e:
            Greske("Greska citanje svih mesta - RadnaMestaModel.read", e)

    ''' Azuriranje oznake mesta '''
    def update_mesto(self, naziv, idmesto):
        # Ažuriranje baze podataka
        try:
            set_condition = 'naziv="{}"'.format(naziv)
            filter_condition = ' idradna_mesta={}'.format(idmesto)
            connection = Database()
            connection.update(self.tablename, set_condition, filter_condition)
        except Error as e:
            Greske("Problem prilikom izmena mesta - MestoModel.update_mesto", e)

    '''ovde ide provera da li je lokacija dodeljena nekom osnovnom sredstvu, ako jeste - onda ne moze da se brise'''
    def radno_mesto_postoji_u_zaposlenom(self, id_radnogmesta):
        try:
            tabela = 'zaposleni'
            connection = Database()
            select_columns = "*"
            condition = 'id_radno_mesto'
            value = id_radnogmesta
            rezultat = connection.select_where(tabela, select_columns, condition, value)
            return rezultat
        except Error as e:
            Greske("Greska pronalazenje radnog mesta po ID u tabeli zaposleni - MestoModel.radno_mesto_postoji_u_zaposlenom", e)

    ''' Brisanje mesta '''
    def delete_mesto(self, idmesto):
        # Brisanje iz baze podataka
        try:
            delete_condition = "idradna_mesta={}".format(idmesto)
            connection = Database()
            connection.delete(self.tablename, delete_condition)
        except Error as e:
            Greske("Hmmmm, neka greška prilikom brisanja radnog mesta - MestoModel.delete_mesto", e)