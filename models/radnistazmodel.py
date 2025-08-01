from mysql.connector import Error
from baza.connections import Database
from baza.greske import Greske


class RadniStazModel:
    tablename = "radni_staz"

    # Ovo se koristi kada se unosi novi zaposleni u okrug, tada se unosi samo pocetak rada, odnosno datum zaposlenja
    def insert_staz_pocetak_okrug(self, pocetak, id_zaposlenog):
        try:
            schema = "pocetak, firma, id_zaposlenog, poslodavac"
            firma = "Južnobački upravni okrug"
            poslodavac = 1
            value = (pocetak, firma, id_zaposlenog, poslodavac)
            connection = Database()
            connection.insert(self.tablename, schema, value)
        except Error as e:
            Greske("Problem unosa pocetka rada u okrug - RadniStazModel.insert_staz_pocetak_okrug", e)

    ''' Unos novog radnog staza zaposlenog '''
    def insert_staz(self, pocetak, kraj, firma, id_zaposlenog, firma_poslodavac):
        try:
            schema = "pocetak, kraj, firma, id_zaposlenog, poslodavac"
            value = (pocetak, kraj, firma, id_zaposlenog, firma_poslodavac)
            connection = Database()
            connection.insert(self.tablename, schema, value)
        except Error as e:
            Greske("Problem unosa radnog staza - RadniStazModel.insert_staz", e)

    def read(self):
        try:
            connection = Database()
            order = "idradni_staz"
            select_columns = "*"
            rezultat = connection.select(self.tablename, select_columns, order)
            return rezultat
        except Error as e:
            Greske("Greska citanje svih zaposlenja - RadniStazModel.read", e)

    def delete_staz(self, id_staza):
        # Brisanje iz baze podataka
        try:
            delete_condition = "idradni_staz='{}'".format(id_staza)
            connection = Database()
            connection.delete(self.tablename, delete_condition)
        except Error as e:
            Greske("Greška prilikom brisanja radnog staza! - RadniStazController.delete_staz", e)

    def proveri_raspon_datuma(self, datum_poc, datum_zav, id_zaposlenog):
        try:
            connection = Database()
            where_column = "pocetak"
            where_column2 = "kraj"
            value2 = id_zaposlenog
            where_column3 = "id_zaposlenog"
            rezultat = connection.select_count(self.tablename, where_column, datum_poc, datum_zav, where_column2, value2, where_column3)
            return rezultat
        except Error as e:
            Greske("Greska provera raspona datuma - RadniStazModel.proveri_raspon_datum", e)

    def pronadji_radni_staz(self, id_zaposlenog):
        try:
            select_columns = "*"
            condition = 'id_zaposlenog'
            order = 'pocetak'
            value = id_zaposlenog
            connection = Database()
            pronadjene_stavke = connection.select_where(self.tablename, select_columns, condition, value, order)
            return pronadjene_stavke
        except Error as e:
            Greske("Greska pronadji radni staz - RadniStazModel.pronadji_radni_staz", e)

    def izracunaj_ukupan_radni_staz(self, id_zaposlenog):
        try:
            select_columns = "pocetak, COALESCE(kraj, CURDATE())"
            condition = 'id_zaposlenog'
            value = id_zaposlenog
            connection = Database()
            pronadjene_stavke = connection.select_where(self.tablename, select_columns, condition, value)
            return pronadjene_stavke
        except Error as e:
            Greske("Greska izracunaj ukupan radni staz - RadniStazModel.izracunaj_ukupan_radni_staz", e)

    def izracunaj_radni_staz_poslodavac(self, id_zaposlenog):
        try:
            select_columns = "pocetak, COALESCE(kraj, CURDATE())"
            condition1 = 'id_zaposlenog'
            value1 = id_zaposlenog
            condition2 = 'poslodavac'
            value2 = 1
            connection = Database()
            pronadjene_stavke = connection.select_two_where(self.tablename, select_columns, condition1, value1,
                                                            condition2, value2)
            return pronadjene_stavke
        except Error as e:
            Greske("Greska izracunaj ukupan radni staz - RadniStazModel.izracunaj_ukupan_radni_staz", e)

    def izracunaj_ukupan_radni_staz_na_datum(self, id_zaposlenog, datum):
        try:
            select_columns = "pocetak, kraj"
            condition1 = 'id_zaposlenog'
            value1 = id_zaposlenog
            condition2 = "pocetak"
            value2 = datum
            connection = Database()
            pronadjene_stavke = connection.select_where_na_datum(self.tablename, select_columns, condition1, value1, condition2, value2)
            return pronadjene_stavke
        except Error as e:
            Greske("Greska izracunaj ukupan radni staz na datum - RadniStazModel.izracunaj_ukupan_radni_staz_na_datum", e)

    def izracunaj_poslodavac_radni_staz_na_datum(self, id_zaposlenog, datum):
        try:
            select_columns = "pocetak, kraj"
            condition1 = 'id_zaposlenog'
            value1 = id_zaposlenog
            condition2 = "pocetak"
            value2 = datum
            condition3 = "poslodavac"
            value3 = 1
            connection = Database()
            pronadjene_stavke = connection.select_three_where_na_datum(self.tablename, select_columns, condition1, value1, condition2, value2, condition3, value3)
            return pronadjene_stavke
        except Error as e:
            Greske("Greska izracunaj ukupan radni staz na datum - RadniStazModel.izracunaj_ukupan_radni_staz_na_datum", e)

    def pronadji_datum_zaposlenja(self, id_zaposlenog):
        try:
            select_columns = "pocetak"
            condition1 = 'id_zaposlenog'
            value1 = id_zaposlenog
            condition2 = "kraj"
            connection = Database()
            pronadjene_stavke = connection.select_two_where_null(self.tablename, select_columns, condition1, value1, condition2)
            return pronadjene_stavke
        except Error as e:
            Greske("Greska izracunaj ukupan radni staz - RadniStazModel.izracunaj_ukupan_radni_staz", e)

    def update_datum_zaposlenja(self, id_zaposlenog, datum):
        # Ažuriranje baze podataka
        try:
            set_condition = 'pocetak="{}"'.format(datum)
            filter_condition = ' id_zaposlenog={}'.format(id_zaposlenog) + ' AND kraj IS NULL'
            connection = Database()
            connection.update(self.tablename, set_condition, filter_condition)
        except Error as e:
            Greske("Problem prilikom azuriranja datuma zaposlenja - RadniStazModel.update_datum_zaposlenja", e)

    def obrisi_staz_zaposlenog(self, id_zaposlenog):
        # Brisanje iz baze podataka
        try:
            delete_condition = "id_zaposlenog='{}'".format(id_zaposlenog)
            connection = Database()
            connection.delete(self.tablename, delete_condition)
        except Error as e:
            Greske("Greška prilikom brisanja radnog staza zaposlenog! - RadniStazModel.obrisi_staz_zaposlenog", e)
