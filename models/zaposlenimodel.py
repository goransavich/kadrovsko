from mysql.connector import Error
from baza.connections import Database
from baza.greske import Greske

class ZaposleniModel:
    tablename = "zaposleni"

    ''' Unos novog zaposlenog u bazu '''

    def insert_zaposleni(self, ime, prezime, vrsta_zaposlenja, radno_mesto, zvanje, platna_grupa, platni_razred, koeficijent, pol):
        try:
            schema = "ime, prezime, id_zaposlenje, id_radno_mesto, id_zvanje, platna_grupa, platni_razred, koeficijent, pol"
            value = (ime, prezime, vrsta_zaposlenja, radno_mesto, zvanje, platna_grupa, platni_razred, koeficijent, pol)
            connection = Database()
            connection.insert(self.tablename, schema, value)
        except Error as e:
            Greske("Problem unosa zaposlenog - RadnaMestaModel.insert_zaposleni", e)

    def pronadji_mesto(self, id_lokacije):
        select_columns = "*"
        condition = 'idmesto'
        value = id_lokacije
        connection = Database()
        pronadjene_stavke = connection.select_where(self.tablename, select_columns, condition, value)
        return pronadjene_stavke

    def read(self):
        try:
            connection = Database()
            order = "naziv"
            select_columns = "*"
            sva_mesta = connection.select(self.tablename, select_columns, order)
            return sva_mesta
        except Error as e:
            Greske("Greska citanje svih zaposlenih - ZaposleniModel.read", e)

    def pronadji_poslednji(self):
        try:
            connection = Database()
            order = "idzaposleni"
            select_columns = "idzaposleni"
            sva_mesta = connection.select_last(self.tablename, select_columns, order)
            return sva_mesta
        except Error as e:
            Greske("Greska pronadji poslednji slog u tabeli zaposleni - ZaposleniModel.pronadji_poslednji", e)

    def read_listu_combo(self):
        try:
            connection = Database()
            order = "prezime"
            select_columns = "idzaposleni, prezime, ime"
            sva_mesta = connection.select(self.tablename, select_columns, order)
            return sva_mesta
        except Error as e:
            Greske("Greska citanje svih zaposlenih - ZaposleniModel.read", e)

    def grupisi_zaposlene_po_polu(self):
        try:
            kolona = 'zaposleni.pol, count(zaposleni.pol) as broj_zaposlenih'
            group = 'zaposleni.pol'
            connection = Database()
            rezultat = connection.select_sum_group(kolona, self.tablename, group)
            return rezultat
        except Error as e:
            Greske(
                "Greska grupisanja zaposlenih po polu - ZaposlenjaModel-grupisi_zaposlene_po_zaposlenjima",
                e)

    def podaci_za_prikaz(self, id_zaposlenog):
        try:
            select_columns = "radna_mesta.naziv, zvanja.naziv, zaposleni.platna_grupa, zaposleni.platni_razred, zaposleni.koeficijent, zaposlenja.naziv, zaposleni.id_zaposlenje"
            join1 = "radna_mesta on zaposleni.id_radno_mesto=radna_mesta.idradna_mesta"
            join2 = "zvanja on zaposleni.id_zvanje=zvanja.idzvanja"
            join3 = "zaposlenja on zaposleni.id_zaposlenje=zaposlenja.idzaposlenja"
            condition = 'zaposleni.idzaposleni="{}"'.format(id_zaposlenog)
            connection = Database()
            pronadjene_stavke = connection.select_where_join(select_columns, self.tablename, join1, join2, join3, condition)
            return pronadjene_stavke
        except Error as e:
            Greske("Pronalazenje podataka za prikaz zaposlenog", e)

    def pronadji_zaposlenog(self, id_zaposlenog):
        select_columns = "*"
        condition = 'idzaposleni'
        value = id_zaposlenog
        connection = Database()
        pronadjene_stavke = connection.select_where(self.tablename, select_columns, condition, value)
        return pronadjene_stavke

    def update_zaposlenog(self, id_zaposlenog, ime, prezime, vrsta_zaposlenja, radno_mesto, zvanje, platna_grupa, platni_razred, koeficijent, pol_snimi):
        # Ažuriranje baze podataka
        try:
            set_condition = 'ime="{}"'.format(ime) + ', prezime="{}"'.format(prezime) + ', id_zaposlenje="{}"'.format(vrsta_zaposlenja) + ', id_radno_mesto="{}"'.format(radno_mesto) + ', id_zvanje="{}"'.format(zvanje) + ', platna_grupa="{}"'.format(platna_grupa) + ', platni_razred="{}"'.format(platni_razred) + ', koeficijent="{}"'.format(koeficijent) + ', pol="{}"'.format(pol_snimi)
            filter_condition = ' idzaposleni={}'.format(id_zaposlenog)
            connection = Database()
            connection.update(self.tablename, set_condition, filter_condition)
        except Error as e:
            Greske("Problem prilikom azuriranja zaposlenog - ZaposleniModel.update_zaposlenog", e)

    def delete_zaposleni(self, id_zaposlenog):
        # Brisanje iz baze podataka
        try:
            delete_condition = "idzaposleni='{}'".format(id_zaposlenog)
            connection = Database()
            connection.delete(self.tablename, delete_condition)
        except Error as e:
            Greske("Greška prilikom brisanja zaposlenog! - ZaposleniModel.delete_zaposleni", e)
