from mysql.connector import Error
from baza.connections import Database
from baza.greske import Greske


class ZaposlenjaModel:

    tablename = "zaposlenja"

    ''' Unos novog zaposlenja u bazu '''
    def insert_zaposlenje(self, naziv):
        try:
            schema = "naziv"
            value = (naziv,)
            connection = Database()
            connection.insert(self.tablename, schema, value)
        except Error as e:
            Greske("Problem unosa zaposlenja - ZaposlenjaModel.insert_zaposlenje", e)

    def pronadji_zaposlenje(self, id_zaposlenja):
        select_columns = "*"
        condition = 'idzaposlenja'
        value = id_zaposlenja
        connection = Database()
        pronadjene_stavke = connection.select_where(self.tablename, select_columns, condition, value)
        return pronadjene_stavke

    ''' Citanje svih zaposlenja iz baze '''
    def read(self):
        try:
            connection = Database()
            order = "naziv"
            select_columns = "*"
            sva_mesta = connection.select(self.tablename, select_columns, order)
            return sva_mesta
        except Error as e:
            Greske("Greska citanje svih zaposlenja - ZaposlenjaModel.read", e)

    ''' Azuriranje naziva zaposlenja '''
    def update_zaposlenje(self, naziv, id_zaposlenja):
        # Ažuriranje baze podataka
        try:
            set_condition = 'naziv="{}"'.format(naziv)
            filter_condition = ' idzaposlenja={}'.format(id_zaposlenja)
            connection = Database()
            connection.update(self.tablename, set_condition, filter_condition)
        except Error as e:
            Greske("Problem prilikom izmena zaposlenja - ZaposlenjeModel.update_zaposlenje", e)

    ''' Brisanje mesta '''
    def delete_zaposlenje(self, id_zaposlenje):
        # Brisanje iz baze podataka
        try:
            delete_condition = "idzaposlenja={}".format(id_zaposlenje)
            connection = Database()
            connection.delete(self.tablename, delete_condition)
        except Error as e:
            Greske("Hmmmm, neka greška prilikom brisanja zaposlenja - ZaposlenjaModel.delete_zaposlenje", e)

    def grupisi_zaposlene_po_zaposlenjima(self):
        try:
            kolona = 'zaposlenja.naziv, count(zaposleni.id_zaposlenje) as broj_zaposlenih'
            inner_join = "zaposleni on zaposlenja.idzaposlenja=zaposleni.id_zaposlenje"
            group = 'zaposlenja.naziv'
            connection = Database()
            rezultat = connection.select_join(kolona, self.tablename, inner_join, group)
            return rezultat
        except Error as e:
            Greske("Greska grupisanja zaposlenih po vrstama zaposlenja - ZaposlenjaModel-grupisi_zaposlene_po_zaposlenjima", e)

    def zaposlenje_postoji_u_radniku(self, id_zaposlenja):
        try:
            naziv_tabele = "zaposleni"
            select_columns = "*"
            condition = 'id_zaposlenje'
            value = id_zaposlenja
            connection = Database()
            pronadjene_stavke = connection.select_where(naziv_tabele, select_columns, condition, value)
            return pronadjene_stavke
        except Error as e:
            Greske("Greska pronalazenje zaposlenja u radniku - ZaposlenjaModel.zaposlenje_postoji_u_radniku", e)
