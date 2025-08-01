from tkinter import Frame, Button, ttk, messagebox, Canvas, Label, Toplevel, LabelFrame, Entry, IntVar
from views.pregled import Pregled
from views.pocetni import Pocetni
from views.pretraga import Pretraga
from controllers.radnamestacontroller import RadnaMestaController
from models.radnamestamodel import RadnaMestaModel
from views.radnamesta import RadnaMestaView
from controllers.zvanjacontroller import ZvanjaController
from models.zvanjamodel import ZvanjaModel
from views.zvanja import ZvanjaView
from controllers.zaposlenjacontroller import ZaposlenjaController
from models.zaposlenjamodel import ZaposlenjaModel
from views.zaposlenja import ZaposlenjaView
from views.dodajzaposlenog import DodajZaposlenog
from models.zaposlenimodel import ZaposleniModel
from models.radnistazmodel import RadniStazModel
from models.odredjenomodel import OdredjenoModel
from models.dokumentmodel import DokumentModel
import tkinter as tk
import tkinter.font as tkFont
from views.prozori import DimenzijeProzora
from views.kontrolaunosa import KontrolaUnosa
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkcalendar import DateEntry
from dateutil.relativedelta import relativedelta
from mysql.connector import Error
from datetime import datetime, date
from tkinter import filedialog as fd
import os
import random
import shutil

# Glavni prozor
class MainWindow:
    ''' START FUNKCIJE PRVOG FRAME '''
    def pronadji_poslednjeg_zaposlenog(self):
        zaposleni = ZaposleniModel()
        rezultat = zaposleni.pronadji_poslednji()
        return rezultat[0][0]
    def otvori_pocetni(self):
        poslednji_zaposleni = self.pronadji_poslednjeg_zaposlenog()
        #pregled = Pregled(self.master, poslednji_zaposleni)
        self.skloni_frame_pregled()
        Pocetni(self.master)
        Pretraga(self.master)

    def prozor_radna_mesta(self):
        m = RadnaMestaController(RadnaMestaModel(), RadnaMestaView(self.master))
        m.start()

    def prozor_zvanja(self):
        z = ZvanjaController(ZvanjaModel(), ZvanjaView(self.master))
        z.start()

    def prozor_zaposlenja(self):
        zap = ZaposlenjaController(ZaposlenjaModel(), ZaposlenjaView(self.master))
        zap.start()

    def dodaj_zaposlenog(self):
        DodajZaposlenog(self.master)

    ''' END FUNKCIJE PRVOG FRAME'''

    ''' START FUNKCIJE DRUGOG FRAME '''
    @staticmethod
    def lista_zaposlenih():
        svi_zaposleni_model = ZaposleniModel()
        svi_zaposleni = svi_zaposleni_model.read_listu_combo()
        nova_lista = []
        for radnik in svi_zaposleni:
            novi_niz = (radnik[0], radnik[1] + " " + radnik[2])
            nova_lista.append(novi_niz)
        svi_zaposleni_dict = dict(nova_lista)
        reversed_dict = {value: key for key, value in svi_zaposleni_dict.items()}
        return reversed_dict

    def pronadji_id_zaposlenog(self, ime_zaposlenog):
        item_id = self.izaberi_zaposlenog.get(ime_zaposlenog)
        return item_id

    def on_select(self, event):
        ime_zaposlenog = self.pretraga_combo.get()
        id_zaposlenog = self.pronadji_id_zaposlenog(ime_zaposlenog)
        #pocetni = Pocetni(self.master)
        self.skloni_frame_pocetni()
        self.id_zaposlenog.set(id_zaposlenog)
        # Pregled(self.master, id_zaposlenog)

    ''' END FUNKCIJE DRUGOG FRAME '''

    ''' START FUNKCIJE POCETNE STRANE GRAFIKONI '''
    def skloni_frame_pocetni(self):
        self.pocetni_frame.destroy()

    @staticmethod
    def prvi_grafikon_podaci():
        zaposlenja_model = ZaposlenjaModel()
        rezultat = zaposlenja_model.grupisi_zaposlene_po_zaposlenjima()
        return rezultat

    @staticmethod
    def drugi_grafikon_podaci():
        zvanja_model = ZvanjaModel()
        rezultat = zvanja_model.grupisi_zaposlene_po_zvanjima()
        return rezultat

    @staticmethod
    def treci_grafikon_podaci():
        zaposleni_model = ZaposleniModel()
        rezultat = zaposleni_model.grupisi_zaposlene_po_polu()
        return rezultat

    @staticmethod
    def generisi_boje(n):
        # return ['#%06X' % random.randint(0, 0xFFFFFF) for _ in range(n)]
        niz = ["skyblue", "orange", "red", "green", "purple", "olive", "cyan", "pink", "gray", "brown"]
        return niz[:n]
    ''' END FUNKCIJE POCETNE STRANE GRAFIKONI'''

    ''' START FUNKCIJE TRECEG FRAME PODACI O ZAPOSLENOM'''
    def skloni_frame_pregled(self):
        self.pregled_frame.destroy()

    @staticmethod
    def podaci_o_zaposlenom(id_zaposlenog):
        zaposleni_model = ZaposleniModel()
        rezultat = zaposleni_model.podaci_za_prikaz(id_zaposlenog)
        return rezultat

    @staticmethod
    def ucitaj_staz_model():
        staz_model = RadniStazModel()
        return staz_model

    @staticmethod
    def konvert_poslodavac(poslodavac):
        if poslodavac == 1:
            return "Da"
        else:
            return "Ne"

    def lista_svih_zaposlenja(self):
        model_radnog_staza = self.ucitaj_staz_model()
        sva_zaposlenja = model_radnog_staza.pronadji_radni_staz(self.id_zaposlenog)

        count_zaposlenja = 0
        for record in sva_zaposlenja:
            poslodavac_da_ne = self.konvert_poslodavac(record[5])
            if record[2] is None:
                datum_kraj = ""
            else:
                datum_kraj = record[2].strftime("%d.%m.%Y.")
            if count_zaposlenja % 2 == 0:
                self.my_tree_radni_staz.insert(parent='', index='end', iid=record[0], text='',
                                                   values=(record[1].strftime("%d.%m.%Y."), datum_kraj, record[3], poslodavac_da_ne),
                                                   tags=('evenrow',))
            else:
                self.my_tree_radni_staz.insert(parent='', index='end', iid=record[0], text='',
                                                   values=(record[1].strftime("%d.%m.%Y."), datum_kraj, record[3], poslodavac_da_ne),
                                                   tags=('oddrow',))
            count_zaposlenja += 1

    def ocisti_polja(self):
        self.oznaka_entry_firma.delete(0, 'end')
        self.oznaka_combo_poslodavac.set("")

    @staticmethod
    def poslodavac_boolean(izabrano):
        if izabrano == "Da":
            return 1
        else:
            return 0

    def proveri_datum_u_rasponu_datuma(self, datum_pocetni, datum_zavrsni):
        model = self.ucitaj_staz_model()
        rezultat = model.proveri_raspon_datuma(datum_pocetni, datum_zavrsni, self.id_zaposlenog)
        if rezultat:
            return True
        else:
            return False

    @staticmethod
    def proveri_datum(pocetni, krajnji):
        if krajnji < pocetni:
            return False
        else:
            return True

    def dodaj_radni_staz(self):
        pocetni_datum = self.oznaka_entry_pocetak.get_date()
        zavrsni_datum = self.oznaka_entry_kraj.get_date()
        provera_datuma = self.proveri_datum(pocetni_datum, zavrsni_datum)
        if provera_datuma:
            provera_raspona = self.proveri_datum_u_rasponu_datuma(pocetni_datum, zavrsni_datum)
            if provera_raspona is False:

                pocetni = pocetni_datum.strftime('%Y-%m-%d')
                zavrsni = zavrsni_datum.strftime('%Y-%m-%d')
                naziv_firme = self.oznaka_entry_firma.get()
                poslodavac = self.oznaka_combo_poslodavac.get()
                brojac_gresaka = 0
                if poslodavac == "":
                    # promeni border frame
                    self.oznaka_combo_frame.config(highlightbackground="red", highlightthickness=1)
                    brojac_gresaka += 1
                if brojac_gresaka == 0:
                    id_radnika = self.id_zaposlenog
                    firma_poslodavac = self.poslodavac_boolean(poslodavac)
                    model_radnog_staza = self.ucitaj_staz_model()
                    try:
                        model_radnog_staza.insert_staz(pocetni, zavrsni, naziv_firme, id_radnika, firma_poslodavac)
                        # Brisanje entry polja nakon unosa
                        self.ocisti_polja()
                        self.oznaka_combo_frame.config(highlightthickness=0)
                        # Brisanje tabele zbog azuriranja liste
                        self.my_tree_radni_staz.delete(*self.my_tree_radni_staz.get_children())
                        # povezivanje na bazu i prikaz u tabeli
                        self.lista_svih_zaposlenja()
                        # Ucitavanje pregleda zaposlenih zbog azuriranja radnog staza
                        Pregled(self.master, id_radnika)
                    except Exception as e:
                        messagebox.showwarning("Greška", f"Podaci nisu uneti u bazu, u pitanju je neka greška! {e}",
                                               parent=self.prozor_radni_staz)
                else:
                    messagebox.showwarning("Greška", "Niste popunili sva potrebna polja!",
                                           parent=self.prozor_radni_staz)

            else:
                messagebox.showwarning("Greška", "Proverite datume, izgleda da se nalaze već u nekom radnom stažu!",
                                       parent=self.prozor_radni_staz)
        else:
            messagebox.showwarning("Greška", "Proverite datume - Početni datum je veći od krajnjeg!",
                                   parent=self.prozor_radni_staz)

    def obrisi_radni_staz(self):
        # Pronalazenje ID staza na osnovu klika
        selected = self.my_tree_radni_staz.focus()
        # x = self.my_tree.selection()[0]
        if selected:
            # Pronadji nalog po ID-u
            conn_pronadji = self.ucitaj_staz_model()
            conn_pronadji.delete_staz(selected)
            # OVDE PONOVO UCITATI TABELU I UNETI PROVERU DA LI JE OBRISANO
            # Brisanje entry polja nakon unosa stope
            self.ocisti_polja()
            # Brisanje tabele zbog azuriranja nove stope
            self.my_tree_radni_staz.delete(*self.my_tree_radni_staz.get_children())
            self.oznaka_entry_firma.focus()
            # povezivanje na bazu i prikaz u tabeli
            self.lista_svih_zaposlenja()
            Pregled(self.master, self.id_zaposlenog)

    def ispisi_datum_isteka_radnog_odnosa(self, id_zaposlenog):
        odredjeno_model = OdredjenoModel()
        try:
            rezultat = odredjeno_model.pronadji_zaposleni_odredjeno(id_zaposlenog)
            if not rezultat:

                messagebox.showwarning("Greška",
                                       f"Hmmm nešto nije u redu sa učitavanjem dužine radnog staža na odredjeno radno vreme!",
                                       parent=self.pregled_frame)
                return ""
            else:
                formatiran_datum = rezultat[0][0].strftime("%d.%m.%Y.")
                return formatiran_datum
        except Error as e:
            messagebox.showwarning("Greška", f"Hmmm nešto nije u redu sa učitavanjem dužine radnog staža na odredjeno radno vreme! {e}",
                                   parent=self.pregled_frame)
            return ""

    def izracunaj_ukupan_staz_zaposlenog(self, id_zaposlenog):
        staz_model = self.ucitaj_staz_model()
        rezultat = staz_model.izracunaj_ukupan_radni_staz(id_zaposlenog)
        return rezultat

    def izracunaj_staz_zaposlenog_kod_poslodavca(self, id_zaposlenog):
        staz_model = self.ucitaj_staz_model()
        rezultat = staz_model.izracunaj_radni_staz_poslodavac(id_zaposlenog)
        return rezultat

    @staticmethod
    def godina_mesec_dan(ukupan_staz):
        ukupna_razlika = relativedelta()
        for pocetak, kraj in ukupan_staz:
            d1 = datetime.strptime(str(pocetak), "%Y-%m-%d").date()
            d2 = datetime.strptime(str(kraj), "%Y-%m-%d").date()
            razlika = relativedelta(d2, d1)

            # Saberi ukupnu razliku ručno po komponentama
            ukupna_razlika.years += razlika.years
            ukupna_razlika.months += razlika.months
            ukupna_razlika.days += razlika.days

            # Normalizuj dane i mesece ako pređu granicu
            if ukupna_razlika.days >= 30:
                ukupna_razlika.months += ukupna_razlika.days // 30
                ukupna_razlika.days = ukupna_razlika.days % 30
            if ukupna_razlika.months >= 12:
                ukupna_razlika.years += ukupna_razlika.months // 12
                ukupna_razlika.months = ukupna_razlika.months % 12

        return f"{ukupna_razlika.years}g {ukupna_razlika.months}m {ukupna_razlika.days}d"

    @staticmethod
    def izracunaj_i_prikazi(izabran_datum, rezultat):
        ukupno = relativedelta()

        for pocetak, kraj in rezultat:
            d1 = datetime.strptime(str(pocetak), "%Y-%m-%d").date()

            if kraj is None or kraj > izabran_datum:
                d2 = izabran_datum
            else:
                d2 = datetime.strptime(str(kraj), "%Y-%m-%d").date()

            if d1 <= d2:
                delta = relativedelta(d2, d1)
                ukupno.years += delta.years
                ukupno.months += delta.months
                ukupno.days += delta.days

                # Normalizacija ako pređu granice
                if ukupno.days >= 30:
                    ukupno.months += ukupno.days // 30
                    ukupno.days %= 30
                if ukupno.months >= 12:
                    ukupno.years += ukupno.months // 12
                    ukupno.months %= 12

        return f"{ukupno.years}g {ukupno.months}m {ukupno.days}d"
        # self.ukupan_staz_na_dan_izracunato.config(text=f"{ukupno.years}g {ukupno.months}m {ukupno.days}d")

    def izracunaj_staz_na_dan(self, e):
        izabran_datum = self.izaberi_datum_entry.get_date()
        krajnji_datum = izabran_datum.strftime('%Y-%m-%d')
        staz_model = self.ucitaj_staz_model()
        # Pronadji ukupan staz na izabrani datum
        rezultat_ukupno = staz_model.izracunaj_ukupan_radni_staz_na_datum(self.id_zaposlenog, krajnji_datum)
        ukupno1 = self.izracunaj_i_prikazi(izabran_datum, rezultat_ukupno)
        self.ukupan_staz_na_dan_izracunato.config(text=ukupno1)
        # Pronadji staz kod poslodavaca na izabrani datum
        rezultat_poslodavac = staz_model.izracunaj_poslodavac_radni_staz_na_datum(self.id_zaposlenog, krajnji_datum)
        ukupno2 = self.izracunaj_i_prikazi(izabran_datum, rezultat_poslodavac)
        self.poslodavac_staz_na_dan_izracunato.config(text=ukupno2)

    def prevent_close(self, e):
        pass

    @staticmethod
    def ukloni_border(event, naziv_polja):
        naziv_polja.config(highlightthickness=0)

    @staticmethod
    def lista_zaposlenja():
        sva_zaposlenja_model = ZaposlenjaModel()
        sva_zaposlenja = sva_zaposlenja_model.read()
        sva_zaposlenja_dict = dict(sva_zaposlenja)
        reversed_dict = {value: key for key, value in sva_zaposlenja_dict.items()}
        return reversed_dict

    def get_id_zaposlenje(self):
        selected_name = self.vrste_zaposlenja_combo.get()
        item_id = self.vrste_zaposlenja.get(selected_name)
        return item_id

    # Ovo se koristi kod azuriranja zaposlenog, da bi se dobio naziv vrste zaposlenja u comboboxu
    @staticmethod
    def pronadji_naziv_zaposlenja(id_zaposlenja):
        zaposlenja_model = ZaposlenjaModel()
        rezultat = zaposlenja_model.pronadji_zaposlenje(id_zaposlenja)
        return rezultat[0][1]
    @staticmethod
    def lista_radnih_mesta():
        sva_radna_mesta_model = RadnaMestaModel()
        sva_radna_mesta = sva_radna_mesta_model.read()
        sva_radna_mesta_dict = dict(sva_radna_mesta)
        reversed_dict = {value: key for key, value in sva_radna_mesta_dict.items()}
        return reversed_dict

    def get_id_radno_mesto(self):
        selected_name = self.radno_mesto_combo.get()
        item_id = self.ucitaj_radna_mesta.get(selected_name)
        return item_id

    @staticmethod
    def pronadji_naziv_radnog_mesta(id_radnog_mesta):
        radna_mesta_model = RadnaMestaModel()
        rezultat = radna_mesta_model.pronadji_mesto(id_radnog_mesta)
        return rezultat[0][1]

    @staticmethod
    def lista_zvanja():
        sva_zvanja_model = ZvanjaModel()
        sva_zvanja = sva_zvanja_model.read()
        sva_zvanja_dict = dict(sva_zvanja)
        reversed_dict = {value: key for key, value in sva_zvanja_dict.items()}
        return reversed_dict

    def get_id_zvanje(self):
        selected_name = self.zvanje_combo.get()
        item_id = self.ucitaj_zvanja.get(selected_name)
        return item_id

    @staticmethod
    def pronadji_naziv_zvanja(id_zvanja):
        zvanja_model = ZvanjaModel()
        rezultat = zvanja_model.pronadji_zvanje(id_zvanja)
        return rezultat[0][1]

    # def sacuvaj_azurirane_podatke(self, id_zaposlenog, ime, prezime, datum_zaposlenja, vrsta_zaposlenja, datum_zavrsetka, radno_mesto, zvanje, platna_grupa, platni_razred, koeficijent, pol):


    def podaci_za_azuriranje(self, id_zaposlenog):
        zaposleni_model = ZaposleniModel()
        rezultat = zaposleni_model.pronadji_zaposlenog(id_zaposlenog)
        # ovde na osnovu id vrste zaposlenja trazim naziv zaposlenja da ga stavim da bude aktivan u comboboxu kod azuriranja zaposlenog
        id_vrste_zaposlenja = rezultat[0][3]
        naziv_zaposlenja = self.pronadji_naziv_zaposlenja(id_vrste_zaposlenja)
        # ovde na osnovu id radnog mesta trazim naziv radnog mesta da ga stavim da bude aktivan u comboboxu kod azuriranja zaposlenog
        id_radnog_mesta = rezultat[0][4]
        naziv_radnog_mesta = self.pronadji_naziv_radnog_mesta(id_radnog_mesta)
        # ovde na osnovu id zvanja trazim naziv zvanja da ga stavim da bude aktivan u comboboxu kod azuriranja zaposlenog
        id_zvanja = rezultat[0][5]
        naziv_zvanja = self.pronadji_naziv_zvanja(id_zvanja)
        # Trazenje datuma zaposlenja u okrugu
        radni_staz_model = self.ucitaj_staz_model()
        datum_zaposlenja_pronadjen = radni_staz_model.pronadji_datum_zaposlenja(self.id_zaposlenog)
        if not datum_zaposlenja_pronadjen:
            datum_zaposlenja = date.today()
        else:
            datum_zaposlenja = datum_zaposlenja_pronadjen[0][0]
        self.ime_entry.insert(0, rezultat[0][1])
        self.prezime_entry.insert(0, rezultat[0][2])
        self.datum_zaposlenja_entry.set_date(datum_zaposlenja)
        self.vrste_zaposlenja_combo.set(naziv_zaposlenja)
        self.radno_mesto_combo.set(naziv_radnog_mesta)
        self.zvanje_combo.set(naziv_zvanja)
        self.platna_grupa_entry.insert(0, rezultat[0][6])
        self.platni_razred_entry.insert(0, rezultat[0][7])
        self.koeficijent_entry.insert(0, rezultat[0][8])
        if rezultat[0][9] == 1:
            self.pol_combo.set("Muški")
        else:
            self.pol_combo.set("Ženski")

        # Ako je zaposlen na odredjeno, otvoriti pored ovog polja kalendar
        if rezultat[0][3] == 2:
            self.datum_odredjeno.grid(row=4, column=2, sticky='w')
            # Postaviti datum do kojeg je zaposlen
            odredjeno_model = OdredjenoModel()
            datum_odredjeno = odredjeno_model.pronadji_zaposleni_odredjeno(self.id_zaposlenog)
            self.datum_odredjeno.set_date(datum_odredjeno[0][0])

    @staticmethod
    def pol_boolean(izabrano):
        if izabrano == "Muški":
            return 1
        else:
            return 0

    def sacuvaj_promene(self):
        # Podaci za azuriranje
        ime = self.ime_entry.get()
        prezime = self.prezime_entry.get()
        datum_zaposlenja = self.datum_zaposlenja_entry.get_date()
        vrsta_zaposlenja = self.get_id_zaposlenje()
        datum_zavrsetka = self.datum_odredjeno.get_date()
        radno_mesto = self.get_id_radno_mesto()
        zvanje = self.get_id_zvanje()
        platna_grupa = self.platna_grupa_entry.get()
        platni_razred = self.platni_razred_entry.get()
        koeficijent = self.koeficijent_entry.get()
        pol = self.pol_combo.get()

        kontrola = KontrolaUnosa()
        brojac_gresaka = 0
        model_odredjeno = OdredjenoModel()
        if ime == "":
            # promeni border entry polja
            kontrola.proveri_unos(self.ime_entry)
            brojac_gresaka += 1
        if prezime == "":
            # promeni border entry polja
            kontrola.proveri_unos(self.prezime_entry)
            brojac_gresaka += 1
        if koeficijent == "":
            # promeni border entry polja
            kontrola.proveri_unos(self.koeficijent_entry)
            brojac_gresaka += 1

        if brojac_gresaka == 0:
            pol_snimi = self.pol_boolean(pol)
            try:
                zaposleni_model = ZaposleniModel()
                # Prvo pronadji zaposlenog da vidis koja je vrsta zaposlenja, ako je 2 - odredjeno, proveri da li je sada 1 ili 3, pa ako jeste obrisi ga iz tabele odredjeno
                provera_odredjeno = zaposleni_model.pronadji_zaposlenog(self.id_zaposlenog)
                if provera_odredjeno[0][3] == 2 and (vrsta_zaposlenja == 1 or vrsta_zaposlenja == 3):
                    # Obrisi ovog zaposlenog u tabeli Odredjeno
                    model_odredjeno.delete_odredjeno(self.id_zaposlenog)
                zaposleni_model.update_zaposlenog(self.id_zaposlenog, ime, prezime, vrsta_zaposlenja, radno_mesto, zvanje, platna_grupa, platni_razred, koeficijent, pol_snimi)
                # Azurirati datum zaposlenja u tabeli Radni staz
                try:
                    staz_model = self.ucitaj_staz_model()
                    staz_model.update_datum_zaposlenja(self.id_zaposlenog, datum_zaposlenja.strftime('%Y-%m-%d'))
                    # Azurirati datum zavrsetka u tabeli Odredjeno
                    # Ovde se proverava da li je zaposlenje na odredjeno, kako bi se azurirao datum u tabeli Odredjeno
                    if vrsta_zaposlenja == 2:
                        # Prvo proveri da li postoji u tabeli Odredjeno, ako postoji Azuriraj zaposlenog u tabeli Određeno
                        pronadjen_odredjeno = model_odredjeno.pronadji_zaposleni_odredjeno(self.id_zaposlenog)
                        if pronadjen_odredjeno:
                            # Azuriraj zaposlenog u tabeli Određeno
                            try:
                                model_odredjeno.update_zaposleni_odredjeno(self.id_zaposlenog, datum_zavrsetka.strftime('%Y-%m-%d'))
                            except Error as e:
                                messagebox.showwarning("Greška", "Nešto nije u redu sa izmenom zavrsnog datuma zaposlenja u bazi!", parent=self.prozor_azuriranje_radnika)
                        else:
                            # ako ne postoji - unesi zaposlenog u tabelu Određeno i datum zavrsetka
                            try:
                                model_odredjeno.insert_odredjeno(self.id_zaposlenog, datum_zavrsetka.strftime('%Y-%m-%d'))
                            except Error as e:
                                messagebox.showwarning("Greška", "Nešto nije u redu sa izmenom statusa na odredjeno vreme i unosom datuma zavrsetka rada!", parent=self.prozor_azuriranje_radnika)
                    # Ucitati ponovo prozor sa podacima o zaposlenom

                    Pregled(self.master, self.id_zaposlenog)
                    messagebox.showinfo("Urađeno", "Uspešno ste izmenili podatke o zaposlenom!", parent=self.prozor_azuriranje_radnika)
                except Error as e:
                    messagebox.showwarning("Greška", "Nešto nije u redu sa izmenom datuma zaposlenja u bazi!", parent=self.prozor_azuriranje_radnika)
            except Error as e:
                messagebox.showwarning("Greška", "Nešto nije u redu sa unosom podataka u bazu!", parent=self.prozor_azuriranje_radnika)
        else:
            messagebox.showwarning("Greška", "Niste popunili sva potrebna polja!", parent=self.prozor_azuriranje_radnika)

    def otvori_prozor_staz_na_datum(self):
        self.prozor_radni_staz_datum = Toplevel(self.master)
        self.prozor_radni_staz_datum.grab_set()
        self.prozor_radni_staz_datum.title("Obračun radnog staža da određeni datum")

        screen_width = self.master.winfo_screenwidth()
        screen_height = self.master.winfo_screenheight()
        dimenzije = DimenzijeProzora(screen_width, screen_height)
        window_width = dimenzije.odredi_sirinu_prozor_radni_staz_datum()
        window_height = dimenzije.odredi_visinu_prozor_radni_staz_datum()
        x_cordinate = int((screen_width / 2) - (window_width / 2))
        if self.master.winfo_screenheight() < 800:
            y_cordinate = 0
        else:
            y_cordinate = int((screen_height / 2) - (window_height / 2))
        self.prozor_radni_staz_datum.geometry("{}x{}+{}+{}".format(window_width, window_height, x_cordinate, y_cordinate))
        self.prozor_radni_staz_datum.resizable(False, False)
        self.prozor_radni_staz_datum.columnconfigure(0, weight=1)
        self.prozor_radni_staz_datum.columnconfigure(1, weight=1)
        self.prozor_radni_staz_datum.columnconfigure(2, weight=1)
        self.prozor_radni_staz_datum.columnconfigure(3, weight=1)
        self.prozor_radni_staz_datum.rowconfigure(0, weight=1)
        self.prozor_radni_staz_datum.rowconfigure(1, weight=1)
        self.prozor_radni_staz_datum.rowconfigure(2, weight=1)
        self.prozor_radni_staz_datum.rowconfigure(3, weight=1)
        self.prozor_radni_staz_datum.rowconfigure(4, weight=1)

        self.izaberi_datum_label = Label(self.prozor_radni_staz_datum, text="Izaberi datum:", font=('Arial', 11))
        self.izaberi_datum_label.grid(row=1, column=1, padx=10, sticky='w')

        self.izaberi_datum_entry = DateEntry(self.prozor_radni_staz_datum, selectmode='day', locale='sr_RS', date_pattern='dd.MM.yyyy', font='5')
        self.izaberi_datum_entry.grid(row=1, column=2, sticky='w')
        self.izaberi_datum_entry._calendar.unbind("<FocusOut>")
        self.izaberi_datum_entry._calendar.bind("<FocusOut>", self.prevent_close)

        self.izaberi_datum_entry.bind("<<DateEntrySelected>>", self.izracunaj_staz_na_dan)

        self.ukupan_staz_na_dan = Label(self.prozor_radni_staz_datum, text="Ukupan staž:", font=('Arial', 11))
        self.ukupan_staz_na_dan.grid(row=2, column=1, padx=10, sticky="w")
        self.ukupan_staz_na_dan_izracunato = Label(self.prozor_radni_staz_datum, text="", font=('Arial', 14))
        self.ukupan_staz_na_dan_izracunato.grid(row=2, column=2, sticky="w")

        self.poslodavac_staz_na_dan = Label(self.prozor_radni_staz_datum, text="Staz kod poslodavaca:", font=('Arial', 11))
        self.poslodavac_staz_na_dan.grid(row=3, column=1, padx=10, sticky="w")
        self.poslodavac_staz_na_dan_izracunato = Label(self.prozor_radni_staz_datum, text="", font=('Arial', 14))
        self.poslodavac_staz_na_dan_izracunato.grid(row=3, column=2, sticky="w")

    def otvori_polje_datum(self, e):
        izabrano = self.vrste_zaposlenja_combo.get()
        if izabrano == "Odredjeno":
            self.datum_odredjeno.grid(row=4, column=2, sticky='w')
        else:
            self.datum_odredjeno.grid_remove()

    def otvori_prozor_radni_staz(self):
        self.prozor_radni_staz = Toplevel(self.master)
        self.prozor_radni_staz.grab_set()
        self.prozor_radni_staz.title("Pregled i unos radnog staza zaposlenog")

        screen_width = self.master.winfo_screenwidth()
        screen_height = self.master.winfo_screenheight()
        dimenzije = DimenzijeProzora(screen_width, screen_height)
        window_width = dimenzije.odredi_sirinu_prozor_radni_staz()
        window_height = dimenzije.odredi_visinu_prozor_radni_staz()
        x_cordinate = int((screen_width / 2) - (window_width / 2))
        if self.master.winfo_screenheight() < 800:
            y_cordinate = 0
        else:
            y_cordinate = int((screen_height / 2) - (window_height / 2))
        self.prozor_radni_staz.geometry("{}x{}+{}+{}".format(window_width, window_height, x_cordinate, y_cordinate))
        self.prozor_radni_staz.resizable(False, False)
        self.prozor_radni_staz.columnconfigure(0, weight=1)
        self.prozor_radni_staz.rowconfigure(0, weight=4)
        self.prozor_radni_staz.rowconfigure(1, weight=1)
        self.prozor_radni_staz.rowconfigure(2, weight=1)

        # Prvi frame za spisak svih radnih stazeva - tabela
        self.list_radni_staz = Frame(self.prozor_radni_staz)
        self.list_radni_staz.grid(row=0, column=0, padx=10, pady=10, sticky='nsew')
        self.list_radni_staz.columnconfigure(0, weight=1)
        self.list_radni_staz.rowconfigure(0, weight=1)

        # Definisanje Canvasa zbog stavljanja Scroll bara - ne moze scroll bar u labelframe vec samo u canvas
        self.canvas_staz = Canvas(self.list_radni_staz)
        self.canvas_staz.grid(row=0, column=0, sticky='nsew')
        self.canvas_staz.columnconfigure(0, weight=1)
        self.canvas_staz.rowconfigure(0, weight=1)
        # Definisanje tabele sa proknjizenim nalozima
        self.style = ttk.Style()
        self.style.theme_use('default')
        self.style.configure("Treeview", background="#d3d3d3", foreground="black", rowheight=25,
                             fieldbackground="d3d3d3")
        # Boja selektrovanog reda
        self.style.map('Treeview', background=[('selected', '#347083')])

        # Kreiranje canvasa za tabelu jer ne moze scroll bar da ide na Frame ili LabelFrame
        self.my_tree_radni_staz = ttk.Treeview(self.canvas_staz)
        self.my_tree_radni_staz.grid(row=0, column=0, padx=5, pady=5, sticky='nsew')
        self.my_tree_radni_staz['columns'] = "Početak", "Završetak", "Firma", "Poslodavac"
        self.my_tree_radni_staz.column("#0", width=0, stretch=False)
        self.my_tree_radni_staz.column("Početak", anchor=tk.CENTER, width=80)
        self.my_tree_radni_staz.column("Završetak", anchor=tk.CENTER, width=80)
        self.my_tree_radni_staz.column("Firma", anchor=tk.CENTER, width=300)
        self.my_tree_radni_staz.column("Poslodavac", anchor=tk.CENTER, width=20)

        # Kreiranje vertikalnog scroll bara za tabelu
        self.treeStazScroll = ttk.Scrollbar(self.canvas_staz)
        self.treeStazScroll.grid(row=0, column=1, sticky='ns')
        self.treeStazScroll.configure(command=self.my_tree_radni_staz.yview)
        self.my_tree_radni_staz.configure(yscrollcommand=self.treeStazScroll.set)

        self.my_tree_radni_staz.heading("#0", anchor=tk.W, text="")
        self.my_tree_radni_staz.heading("Početak", anchor=tk.CENTER, text="Početak")
        self.my_tree_radni_staz.heading("Završetak", anchor=tk.CENTER, text="Završetak")
        self.my_tree_radni_staz.heading("Firma", anchor=tk.CENTER, text="Firma")
        self.my_tree_radni_staz.heading("Poslodavac", anchor=tk.CENTER, text="Poslodavac")

        # Odredjivanje boje u redovima tabele - bela i plava, parni i neparni red
        self.my_tree_radni_staz.tag_configure('oddrow', background="white")
        self.my_tree_radni_staz.tag_configure('evenrow', background="lightblue")

        # Prikaz svih vrsta naloga u tabeli
        self.lista_svih_zaposlenja()

        # Drugi frame za entry polje
        self.entry_polja_staz = LabelFrame(self.prozor_radni_staz, text="Unos")
        self.entry_polja_staz.grid(row=1, column=0, padx=10, pady=10, sticky='nsew')
        self.entry_polja_staz.columnconfigure(0, weight=1)
        self.entry_polja_staz.columnconfigure(1, weight=1)
        self.entry_polja_staz.columnconfigure(2, weight=1)
        self.entry_polja_staz.columnconfigure(3, weight=1)
        self.entry_polja_staz.rowconfigure(0, weight=1)
        self.entry_polja_staz.rowconfigure(1, weight=1)

        # Label i polje za unos oznake stope
        self.oznaka_label_pocetak = Label(self.entry_polja_staz, text="Početak radnog odnosa:")
        self.oznaka_label_pocetak.grid(row=0, column=0, padx=10, pady=10, sticky='w')

        self.oznaka_label_kraj = Label(self.entry_polja_staz, text="Kraj radnog odnosa:")
        self.oznaka_label_kraj.grid(row=0, column=1, padx=10, pady=10, sticky='w')

        self.oznaka_label_firma = Label(self.entry_polja_staz, text="Naziv firme:")
        self.oznaka_label_firma.grid(row=0, column=2, padx=10, pady=10, sticky='w')

        self.oznaka_label_poslodavac = Label(self.entry_polja_staz, text="Poslodavac R.Srbija:")
        self.oznaka_label_poslodavac.grid(row=0, column=3, padx=10, pady=10, sticky='w')

        self.oznaka_entry_pocetak = DateEntry(self.entry_polja_staz, selectmode='day', locale='sr_RS', date_pattern='dd.MM.yyyy', font='5')
        self.oznaka_entry_pocetak.grid(row=1, column=0, padx=10, pady=10, sticky='ew')
        self.oznaka_entry_pocetak._calendar.unbind("<FocusOut>")
        self.oznaka_entry_pocetak._calendar.bind("<FocusOut>", self.prevent_close)
        # self.oznaka_entry_mesto.bind("<Return>", self.focus_next_window)
        # self.oznaka_entry_mesto.bind("<KeyRelease>", controller.proveri_jezik_oznaka, add="+")
        self.oznaka_entry_kraj = DateEntry(self.entry_polja_staz, selectmode='day', locale='sr_RS', date_pattern='dd.MM.yyyy', font='5')
        self.oznaka_entry_kraj.grid(row=1, column=1, padx=10, pady=10, sticky='ew')
        self.oznaka_entry_kraj._calendar.unbind("<FocusOut>")
        self.oznaka_entry_kraj._calendar.bind("<FocusOut>", self.prevent_close)

        self.oznaka_entry_firma = Entry(self.entry_polja_staz)
        self.oznaka_entry_firma.grid(row=1, column=2, padx=10, pady=10, sticky='ew')

        self.oznaka_combo_frame = Frame(self.entry_polja_staz)
        self.oznaka_combo_frame.grid(row=1, column=3, sticky="w")
        self.oznaka_combo_frame.rowconfigure(0, weight=1)
        self.oznaka_label_firma.columnconfigure(0, weight=1)
        self.da_li_poslodavac = ["Da", "Ne"]
        self.oznaka_combo_poslodavac = ttk.Combobox(self.oznaka_combo_frame, values=self.da_li_poslodavac, justify='center', state='readonly')
        self.oznaka_combo_poslodavac.grid(row=1, column=3, sticky="nsew")

        # Treci frame za dugmad Dodaj, Izmeni, Obrisi i Izaberi
        self.polje_dugmad_staz = LabelFrame(self.prozor_radni_staz, text="Komande", bg="lightblue")
        self.polje_dugmad_staz.grid(row=2, column=0, padx=10, pady=10, sticky='nsew')
        self.polje_dugmad_staz.rowconfigure(0, weight=1)
        self.polje_dugmad_staz.columnconfigure(0, weight=1)
        self.polje_dugmad_staz.columnconfigure(1, weight=1)
        self.polje_dugmad_staz.columnconfigure(2, weight=1)
        self.polje_dugmad_staz.columnconfigure(3, weight=1)

        self.dugme_dodaj_staz = Button(self.polje_dugmad_staz, text="Dodaj radni staž", bg='#40A2D8', fg='white', command=self.dodaj_radni_staz)
        self.dugme_dodaj_staz.grid(row=0, column=1, padx=10, pady=10, sticky="e")
        # self.dugme_dodaj_nalog.bind("<Return>", self.__proveri_jezik, add='+')
        # self.dugme_dodaj_nalog.bind("<ButtonRelease>", self.__proveri_jezik, add='+')

        self.dugme_obrisi_staz = Button(self.polje_dugmad_staz, text="Obriši radni staž", bg="#FF6868", fg="white", command=self.obrisi_radni_staz)
        self.dugme_obrisi_staz.grid(row=0, column=2, padx=10, pady=10, sticky="w")

    def azuriraj_zaposlenog(self):
        self.prozor_azuriranje_radnika = Toplevel(self.master)
        self.prozor_azuriranje_radnika.grab_set()
        self.prozor_azuriranje_radnika.title("Izmena podataka o zaposlenom")

        vrsta_slova = ("Arial", 11, "")
        vrsta_slova_naslov = ("Arial", 13, "bold")

        style = ttk.Style()
        style.configure("TCombobox", fieldbackground="white", background="white")

        screen_width = self.master.winfo_screenwidth()
        screen_height = self.master.winfo_screenheight()
        dimenzije = DimenzijeProzora(screen_width, screen_height)
        window_width = dimenzije.odredi_sirinu_prozori_zaposleni()
        window_height = dimenzije.odredi_visinu_prozori_zaposleni()
        x_cordinate = int((screen_width / 2) - (window_width / 2))
        if self.master.winfo_screenheight() < 800:
            y_cordinate = 0
        else:
            y_cordinate = int((screen_height / 2) - (window_height / 2))
        self.prozor_azuriranje_radnika.geometry("{}x{}+{}+{}".format(window_width, window_height, x_cordinate, y_cordinate))
        self.prozor_azuriranje_radnika.resizable(False, False)

        self.prozor_azuriranje_radnika.columnconfigure(0, weight=1)
        self.prozor_azuriranje_radnika.columnconfigure(1, weight=1)
        self.prozor_azuriranje_radnika.columnconfigure(2, weight=1)
        self.prozor_azuriranje_radnika.rowconfigure(0, weight=1)
        self.prozor_azuriranje_radnika.rowconfigure(1, weight=1)
        self.prozor_azuriranje_radnika.rowconfigure(2, weight=1)
        self.prozor_azuriranje_radnika.rowconfigure(3, weight=1)
        self.prozor_azuriranje_radnika.rowconfigure(4, weight=1)
        self.prozor_azuriranje_radnika.rowconfigure(5, weight=1)
        self.prozor_azuriranje_radnika.rowconfigure(6, weight=1)
        self.prozor_azuriranje_radnika.rowconfigure(7, weight=1)
        self.prozor_azuriranje_radnika.rowconfigure(8, weight=1)
        self.prozor_azuriranje_radnika.rowconfigure(9, weight=1)
        self.prozor_azuriranje_radnika.rowconfigure(10, weight=1)
        self.prozor_azuriranje_radnika.rowconfigure(11, weight=1)

        self.naslov_azuriranje = Label(self.prozor_azuriranje_radnika, text="IZMENA PODATAKA O ZAPOSLENOM", font=vrsta_slova_naslov)
        self.naslov_azuriranje.grid(row=0, column=1, padx=10)

        self.ime_label = Label(self.prozor_azuriranje_radnika, text="Ime:", font=vrsta_slova)
        self.ime_label.grid(row=1, column=0, padx=10, sticky="e")

        self.ime_entry = Entry(self.prozor_azuriranje_radnika, font=vrsta_slova)
        self.ime_entry.grid(row=1, column=1, padx=10, sticky='ew')
        self.ime_entry.bind("<Button-1>", lambda event: self.ukloni_border(event, self.ime_entry))

        self.prezime_label = Label(self.prozor_azuriranje_radnika, text="Prezime:", font=vrsta_slova)
        self.prezime_label.grid(row=2, column=0, padx=10, sticky="e")

        self.prezime_entry = Entry(self.prozor_azuriranje_radnika, font=vrsta_slova)
        self.prezime_entry.grid(row=2, column=1, padx=10, sticky='ew')
        self.prezime_entry.bind("<Button-1>", lambda event: self.ukloni_border(event, self.prezime_entry))

        self.datum_zaposlenja_label = Label(self.prozor_azuriranje_radnika, text="Datum zaposlenja:", font=vrsta_slova)
        self.datum_zaposlenja_label.grid(row=3, column=0, padx=10, sticky="e")

        self.datum_zaposlenja_entry = DateEntry(self.prozor_azuriranje_radnika, selectmode='day', locale='sr_RS',
                                                date_pattern='dd.MM.yyyy', font='5', state='readonly')
        self.datum_zaposlenja_entry.grid(row=3, padx=10, column=1, sticky='ew')
        self.datum_zaposlenja_entry._calendar.unbind("<FocusOut>")
        self.datum_zaposlenja_entry._calendar.bind("<FocusOut>", self.prevent_close)
        self.vrsta_zaposlenja_label = Label(self.prozor_azuriranje_radnika, text="Vrsta zaposlenja:", font=vrsta_slova)
        self.vrsta_zaposlenja_label.grid(row=4, column=0, padx=10, sticky="e")

        self.vrsta_zaposlenja_frame = Frame(self.prozor_azuriranje_radnika)
        self.vrsta_zaposlenja_frame.grid(row=4, column=1, padx=10, sticky="ew")
        self.vrsta_zaposlenja_frame.rowconfigure(0, weight=1)
        self.vrsta_zaposlenja_frame.columnconfigure(0, weight=1)
        self.vrste_zaposlenja = self.lista_zaposlenja()

        self.vrste_zaposlenja_combo = ttk.Combobox(self.vrsta_zaposlenja_frame,
                                                   values=list(self.vrste_zaposlenja.keys()), justify='center',
                                                   state='readonly', font=vrsta_slova)
        self.vrste_zaposlenja_combo.grid(row=0, column=0, sticky="nsew")
        self.vrste_zaposlenja_combo.bind("<Button-1>",
                                         lambda event: self.ukloni_border(event, self.vrsta_zaposlenja_frame))
        self.vrste_zaposlenja_combo.bind("<<ComboboxSelected>>", self.otvori_polje_datum)

        self.datum_odredjeno = DateEntry(self.prozor_azuriranje_radnika, selectmode='day', locale='sr_RS',
                                         date_pattern='dd.MM.yyyy', font='5', state="readonly")
        self.datum_odredjeno.grid(row=4, column=2, sticky='w')
        self.datum_odredjeno.grid_remove()
        self.datum_odredjeno._calendar.unbind("<FocusOut>")
        self.datum_odredjeno._calendar.bind("<FocusOut>", self.prevent_close)

        self.ucitaj_radna_mesta = self.lista_radnih_mesta()

        self.radno_mesto_label = Label(self.prozor_azuriranje_radnika, text="Radno mesto:", font=vrsta_slova)
        self.radno_mesto_label.grid(row=5, column=0, padx=10, sticky="e")

        self.radno_mesto_frame = Frame(self.prozor_azuriranje_radnika)
        self.radno_mesto_frame.grid(row=5, column=1, padx=10, sticky="ew")
        self.radno_mesto_frame.rowconfigure(0, weight=1)
        self.radno_mesto_frame.columnconfigure(0, weight=1)
        self.radno_mesto_combo = ttk.Combobox(self.radno_mesto_frame, values=list(self.ucitaj_radna_mesta.keys()),
                                              justify='center', state='readonly', font=vrsta_slova, style="TCombobox")
        self.radno_mesto_combo.grid(row=0, column=0, sticky="ew")
        self.radno_mesto_combo.bind("<Button-1>",
                                    lambda event: self.ukloni_border(event, self.radno_mesto_frame))
        # self.radno_mesto_combo.bind("<<ComboboxSelected>>", self.get_id_radno_mesto)

        self.zvanje_label = Label(self.prozor_azuriranje_radnika, text="Zvanje:", font=vrsta_slova)
        self.zvanje_label.grid(row=6, column=0, padx=10, sticky="e")

        self.zvanja_frame = Frame(self.prozor_azuriranje_radnika)
        self.zvanja_frame.grid(row=6, column=1, padx=10, sticky="ew")
        self.zvanja_frame.rowconfigure(0, weight=1)
        self.zvanja_frame.columnconfigure(0, weight=1)
        self.ucitaj_zvanja = self.lista_zvanja()
        self.zvanje_combo = ttk.Combobox(self.zvanja_frame, values=list(self.ucitaj_zvanja.keys()), justify='center',
                                         state='readonly', font=vrsta_slova, style="TCombobox")
        self.zvanje_combo.grid(row=0, column=0, sticky="ew")
        self.zvanje_combo.bind("<Button-1>",
                               lambda event: self.ukloni_border(event, self.zvanja_frame))
        # self.zvanje_combo.bind("<<ComboboxSelected>>", self.get_id_zvanje)

        self.platna_grupa_label = Label(self.prozor_azuriranje_radnika, text="Platna grupa:", font=vrsta_slova)
        self.platna_grupa_label.grid(row=7, column=0, padx=10, sticky="e")

        self.platna_grupa_entry = Entry(self.prozor_azuriranje_radnika, font=vrsta_slova)
        self.platna_grupa_entry.grid(row=7, column=1, padx=10, sticky="ew")

        self.platni_razred_label = Label(self.prozor_azuriranje_radnika, text="Platni razred:", font=vrsta_slova)
        self.platni_razred_label.grid(row=8, column=0, padx=10, sticky="e")

        self.platni_razred_entry = Entry(self.prozor_azuriranje_radnika, font=vrsta_slova)
        self.platni_razred_entry.grid(row=8, column=1, padx=10, sticky="ew")

        self.koeficijent_label = Label(self.prozor_azuriranje_radnika, text="Koeficijent:", font=vrsta_slova)
        self.koeficijent_label.grid(row=9, column=0, padx=10, sticky="e")

        self.koeficijent_entry = Entry(self.prozor_azuriranje_radnika, font=vrsta_slova)
        self.koeficijent_entry.grid(row=9, column=1, padx=10, sticky="ew")
        self.koeficijent_entry.bind("<Button-1>", lambda event: self.ukloni_border(event, self.koeficijent_entry))

        self.pol_label = Label(self.prozor_azuriranje_radnika, text="Pol:", font=vrsta_slova)
        self.pol_label.grid(row=10, column=0, padx=10, sticky="e")

        self.pol_frame = Frame(self.prozor_azuriranje_radnika)
        self.pol_frame.grid(row=10, column=1, padx=10, sticky="ew")
        self.pol_frame.rowconfigure(0, weight=1)
        self.pol_frame.columnconfigure(0, weight=1)
        pol = ["Muški", "Ženski"]
        self.pol_combo = ttk.Combobox(self.pol_frame, values=pol, justify='center',
                                      state='readonly', font=vrsta_slova, style="TCombobox")
        self.pol_combo.grid(row=0, column=0, sticky="ew")
        self.pol_combo.bind("<Button-1>", lambda event: self.ukloni_border(event, self.pol_frame))

        self.podaci_za_azuriranje(self.id_zaposlenog)

        self.dugme_izmeni = Button(self.prozor_azuriranje_radnika, text="Sačuvaj izmene", font=vrsta_slova, bg="#1f4e79", fg="#fff", command=self.sacuvaj_promene)
        self.dugme_izmeni.grid(row=11, column=1, padx=10, sticky="ew")

    def izracunaj_velicinu_dokumenta(self, dokument):

        # Veličina u megabajtima
        size_mb = dokument / (1024 * 1024)
        return round(size_mb, 2)

    def odredi_folder_ucitavanje_dokumenta(self, tab):
        return f"\\dokumentacija\\{tab}\\"

    def ucitaj_odgovarajucu_tabelu(self, tab):
        if tab == "tab1":
            return self.prikaz_dokumenata_u_tabu1()
        elif tab == "tab2":
            return self.prikaz_dokumenata_u_tabu2()
        elif tab == "tab3":
            return self.prikaz_dokumenata_u_tabu3()
        elif tab == "tab4":
            return self.prikaz_dokumenata_u_tabu4()
        elif tab == "tab5":
            return self.prikaz_dokumenata_u_tabu5()
        elif tab == "tab6":
            return self.prikaz_dokumenata_u_tabu6()
        else:
            return ""

    def dodaj_dokument(self, tab):
        desktop = os.path.normpath(os.path.expanduser("~/Desktop"))
        filetypes = [
                ("Documents", ["*.pdf", "*.doc", "*.docx", "*.txt"])
            ]

        izabrani_dokument = fd.askopenfilename(
            parent=self.master,
            title='Izaberi dokument',
            initialdir=desktop,
            filetypes=filetypes)

        if izabrani_dokument:
            # izvlacenje naziva i ekstenzije fakture
            base = os.path.basename(izabrani_dokument)
            # dobijanje naziva i ekstenzije
            original_naziv_dokumenta, tip_dokumenta = os.path.splitext(base)
            velicina_dokumenta = os.path.getsize(izabrani_dokument)
            velicina_dokumenta_mb = self.izracunaj_velicinu_dokumenta(velicina_dokumenta)
            # dodavanje random broja nazivu fakture, da se ne bi slucajno pojavile dve razlicite fakture sa istim brojem
            random_broj = str(random.randint(1, 1000000))
            folder = self.odredi_folder_ucitavanje_dokumenta(tab)
            # destinacija = os.getcwd() + "\\dokumentacija\\tab1\\" + random_broj + "_" + base
            destinacija = os.getcwd() + folder + random_broj + "_" + base
            naziv_dokumenta_folder = random_broj + "_" + base
            # Unos podataka o dokumentu u tabelu

            try:
                dokument_model = DokumentModel()
                dokument_model.insert_dokument(original_naziv_dokumenta, naziv_dokumenta_folder, tip_dokumenta, velicina_dokumenta_mb, tab, self.id_zaposlenog)
                self.ucitaj_odgovarajucu_tabelu(tab)

                # kopiranje fakture u folder efakture
                shutil.copy(izabrani_dokument, destinacija)
            except Error as e:
                messagebox.showwarning("Greška", "Nešto nije u redu sa unosom dokumenta u bazu!", parent=self.pregled_frame)

    def lista_dokumenata(self, tab):
        # ucitaj dokumente iz izabranog taba
        dokument_model = DokumentModel()
        try:
            rezultat = dokument_model.pronadji_dokumente_tab(self.id_zaposlenog, tab)
            return rezultat
        except Error as e:
            messagebox.showwarning("Greška", "Nešto nije u redu sa učitavanjem spiska dokumenata za zaposlenog!", parent=self.pregled_frame)

    def prikaz_dokumenata_u_tabu1(self):
        # Brisanje tabele zbog popunjavanja tabele podacima iza baze
        self.my_tree_dokumenti_tab1.delete(*self.my_tree_dokumenti_tab1.get_children())
        # prikazi dokumente u izabranom tabu
        rezultat = self.lista_dokumenata(1)
        count_dokumenti = 0
        for record in rezultat:
            redni_broj = count_dokumenti + 1
            if count_dokumenti % 2 == 0:
                self.my_tree_dokumenti_tab1.insert(parent='', index='end', iid=record[0], text='',
                                             values=(redni_broj, record[1], record[2], record[3] + " MB"), tags=('evenrow',))
            else:
                self.my_tree_dokumenti_tab1.insert(parent='', index='end', iid=record[0], text='',
                                             values=(redni_broj, record[1], record[2], record[3] + " MB"), tags=('oddrow',))
            count_dokumenti += 1

    def prikaz_dokumenata_u_tabu2(self):
        # Brisanje tabele zbog popunjavanja tabele podacima iza baze
        self.my_tree_dokumenti_tab2.delete(*self.my_tree_dokumenti_tab2.get_children())
        # prikazi dokumente u izabranom tabu
        rezultat = self.lista_dokumenata(2)
        count_dokumenti = 0
        for record in rezultat:
            redni_broj = count_dokumenti + 1
            if count_dokumenti % 2 == 0:
                self.my_tree_dokumenti_tab2.insert(parent='', index='end', iid=record[0], text='',
                                             values=(redni_broj, record[1], record[2], record[3] + " MB"), tags=('evenrow',))
            else:
                self.my_tree_dokumenti_tab2.insert(parent='', index='end', iid=record[0], text='',
                                             values=(redni_broj, record[1], record[2], record[3] + " MB"), tags=('oddrow',))
            count_dokumenti += 1

    def prikaz_dokumenata_u_tabu3(self):
        # Brisanje tabele zbog popunjavanja tabele podacima iza baze
        self.my_tree_dokumenti_tab3.delete(*self.my_tree_dokumenti_tab3.get_children())
        # prikazi dokumente u izabranom tabu
        rezultat = self.lista_dokumenata(3)
        count_dokumenti = 0
        for record in rezultat:
            redni_broj = count_dokumenti + 1
            if count_dokumenti % 2 == 0:
                self.my_tree_dokumenti_tab3.insert(parent='', index='end', iid=record[0], text='',
                                             values=(redni_broj, record[1], record[2], record[3] + " MB"), tags=('evenrow',))
            else:
                self.my_tree_dokumenti_tab3.insert(parent='', index='end', iid=record[0], text='',
                                             values=(redni_broj, record[1], record[2], record[3] + " MB"), tags=('oddrow',))
            count_dokumenti += 1

    def prikaz_dokumenata_u_tabu4(self):
        # Brisanje tabele zbog popunjavanja tabele podacima iza baze
        self.my_tree_dokumenti_tab4.delete(*self.my_tree_dokumenti_tab4.get_children())
        # prikazi dokumente u izabranom tabu
        rezultat = self.lista_dokumenata(4)
        count_dokumenti = 0
        for record in rezultat:
            redni_broj = count_dokumenti + 1
            if count_dokumenti % 2 == 0:
                self.my_tree_dokumenti_tab4.insert(parent='', index='end', iid=record[0], text='',
                                             values=(redni_broj, record[1], record[2], record[3] + " MB"), tags=('evenrow',))
            else:
                self.my_tree_dokumenti_tab4.insert(parent='', index='end', iid=record[0], text='',
                                             values=(redni_broj, record[1], record[2], record[3] + " MB"), tags=('oddrow',))
            count_dokumenti += 1

    def prikaz_dokumenata_u_tabu5(self):
        # Brisanje tabele zbog popunjavanja tabele podacima iza baze
        self.my_tree_dokumenti_tab5.delete(*self.my_tree_dokumenti_tab5.get_children())
        # prikazi dokumente u izabranom tabu
        rezultat = self.lista_dokumenata(5)
        count_dokumenti = 0
        for record in rezultat:
            redni_broj = count_dokumenti + 1
            if count_dokumenti % 2 == 0:
                self.my_tree_dokumenti_tab5.insert(parent='', index='end', iid=record[0], text='',
                                             values=(redni_broj, record[1], record[2], record[3] + " MB"), tags=('evenrow',))
            else:
                self.my_tree_dokumenti_tab5.insert(parent='', index='end', iid=record[0], text='',
                                             values=(redni_broj, record[1], record[2], record[3] + " MB"), tags=('oddrow',))
            count_dokumenti += 1

    def prikaz_dokumenata_u_tabu6(self):
        # Brisanje tabele zbog popunjavanja tabele podacima iza baze
        self.my_tree_dokumenti_tab6.delete(*self.my_tree_dokumenti_tab6.get_children())
        # prikazi dokumente u izabranom tabu
        rezultat = self.lista_dokumenata(6)
        count_dokumenti = 0
        for record in rezultat:
            redni_broj = count_dokumenti + 1
            if count_dokumenti % 2 == 0:
                self.my_tree_dokumenti_tab6.insert(parent='', index='end', iid=record[0], text='',
                                             values=(redni_broj, record[1], record[2], record[3] + " MB"), tags=('evenrow',))
            else:
                self.my_tree_dokumenti_tab6.insert(parent='', index='end', iid=record[0], text='',
                                             values=(redni_broj, record[1], record[2], record[3] + " MB"), tags=('oddrow',))
            count_dokumenti += 1

    def odredi_tab(self, tab):
        if tab == "tab1":
            selected = self.my_tree_dokumenti_tab1.focus()
            destinacija = os.getcwd() + "\\dokumentacija\\tab1\\"
        elif tab == "tab2":
            selected = self.my_tree_dokumenti_tab2.focus()
            destinacija = os.getcwd() + "\\dokumentacija\\tab2\\"
        elif tab == "tab3":
            selected = self.my_tree_dokumenti_tab3.focus()
            destinacija = os.getcwd() + "\\dokumentacija\\tab3\\"
        elif tab == "tab4":
            selected = self.my_tree_dokumenti_tab4.focus()
            destinacija = os.getcwd() + "\\dokumentacija\\tab4\\"
        elif tab == "tab5":
            selected = self.my_tree_dokumenti_tab5.focus()
            destinacija = os.getcwd() + "\\dokumentacija\\tab5\\"
        elif tab == "tab6":
            selected = self.my_tree_dokumenti_tab6.focus()
            destinacija = os.getcwd() + "\\dokumentacija\\tab6\\"
        else:
            selected = ""
            destinacija = ""

        return selected, destinacija
    def otvori_dokument(self, tab):
        selected, destinacija = self.odredi_tab(tab)
        # pronadji dokumenat
        dokument_model = DokumentModel()
        try:
            pronadjen = dokument_model.pronadji_dokument(selected)
            # otvori dokumenat
            if not pronadjen:
                messagebox.showwarning("Greška", "Nešto nije u redu sa pronalaskom dokumenta u tabeli baze podataka!", parent=self.pregled_frame)
            else:
                putanja_do_dokumenta = destinacija + pronadjen[0][0]
                os.startfile(putanja_do_dokumenta)
        except Error as e:
            messagebox.showwarning("Greška", "Nešto nije u redu sa pronalaskom dokumenta u tabeli baze podataka!", parent=self.pregled_frame)

    def obrisi_dokument(self, tab):
        selected, destinacija = self.odredi_tab(tab)
        # pronadji dokumenat
        dokument_model = DokumentModel()
        try:
            pronadjen = dokument_model.pronadji_dokument(selected)

            # otvori dokumenat
            if not pronadjen:
                messagebox.showwarning("Greška", "Nešto nije u redu sa pronalaskom dokumenta u tabeli baze podataka!",
                                       parent=self.pregled_frame)
            else:
                dokument_model.obrisi_dokument_baza(selected)
                putanja_do_dokumenta = destinacija + pronadjen[0][0]
                os.remove(putanja_do_dokumenta)
                # ponovo ucitaj tabelu
                self.ucitaj_odgovarajucu_tabelu(tab)
        except Error as e:
            messagebox.showwarning("Greška", "Nešto nije u redu sa brisanjem dokumenta!", parent=self.pregled_frame)

    def obrisi_zaposlenog(self):
        try:
            # obrisi dokumenta zaposlenog
            model_dokumenta = DokumentModel()
            model_dokumenta.obrisi_dokumenta_zaposlenog(self.id_zaposlenog)
            # obrisi radni staz zaposlenog
            model_staz = RadniStazModel()
            model_staz.obrisi_staz_zaposlenog(self.id_zaposlenog)
            # obrisi zaposlenog u tabeli
            model_zaposleni = ZaposleniModel()
            model_zaposleni.delete_zaposleni(self.id_zaposlenog)

            # PONOVO UCITAJ POCETNU STRANICU
            Pocetni(self.master)

        except Error as e:
            messagebox.showwarning("Greška", "Nešto nije u redu sa brisanjem zaposlenog!", parent=self.pregled_frame)


    def tab1_zasnivanje(self):
        self.zasnivanje = Frame(self.tab1)
        self.zasnivanje.grid(row=0, column=0, padx=10, pady=5, sticky="nsew")
        self.zasnivanje.columnconfigure(0, weight=1)
        self.zasnivanje.rowconfigure(0, weight=1)
        self.zasnivanje.rowconfigure(1, weight=16)
        self.zasnivanje.rowconfigure(2, weight=1)

        # Prvi frame - dugme Dodaj
        self.prvi_frame_dugme = Frame(self.zasnivanje)
        self.prvi_frame_dugme.grid(row=0, column=0, padx=10, pady=10, sticky='ew')
        self.zasnivanje_dugme_dodaj = Button(self.prvi_frame_dugme, text="+ Dodaj dokument", font=('Arial', 11), bg="#1f4e79", fg="#fff", command=lambda: self.dodaj_dokument("tab1"))
        self.zasnivanje_dugme_dodaj.grid(row=0, column=0, pady=0, sticky="w")
        # Drugi frame - Tabela
        self.drugi_frame_tabela = Frame(self.zasnivanje)
        self.drugi_frame_tabela.grid(row=1, column=0, padx=10, pady=10, sticky='nsew')
        self.drugi_frame_tabela.rowconfigure(0, weight=1)
        self.drugi_frame_tabela.columnconfigure(0, weight=1)
        # Definisanje Canvasa zbog stavljanja Scroll bara - ne moze scroll bar u labelframe vec samo u canvas
        self.canvas_zasnivanje = Canvas(self.drugi_frame_tabela)
        self.canvas_zasnivanje.grid(row=0, column=0, sticky='nsew')
        self.canvas_zasnivanje.columnconfigure(0, weight=1)
        self.canvas_zasnivanje.rowconfigure(0, weight=1)
        # canvas_vrste_naloga.rowconfigure(0, weight=1)
        # Definisanje tabele sa proknjizenim nalozima
        style = ttk.Style()
        style.theme_use('default')
        style.configure("Treeview", background="#d3d3d3", foreground="black", rowheight=25, fieldbackground="d3d3d3")
        # Boja selektrovanog reda
        style.map('Treeview', background=[('selected', '#347083')])

        # Kreiranje canvasa za tabelu jer ne moze scroll bar da ide na Frame ili LabelFrame
        self.my_tree_dokumenti_tab1 = ttk.Treeview(self.canvas_zasnivanje)
        self.my_tree_dokumenti_tab1.grid(row=0, column=0, pady=5, sticky='nsew')
        self.my_tree_dokumenti_tab1['columns'] = (
            "R.br", "Naziv dokumenta", "Tip", "Veličina")
        self.my_tree_dokumenti_tab1.column("#0", width=0, stretch=False)
        self.my_tree_dokumenti_tab1.column("R.br", anchor='c', width=6)
        self.my_tree_dokumenti_tab1.column("Naziv dokumenta", anchor='w', minwidth=120)
        # self.my_tree_dokumenti_tab1.column("Datum dokumenta", anchor='w', width=40)
        self.my_tree_dokumenti_tab1.column("Tip", anchor='c', width=10)
        self.my_tree_dokumenti_tab1.column("Veličina", anchor='c', width=10)

        # Kreiranje vertikalnog scroll bara za tabelu
        self.treetab1Scroll = ttk.Scrollbar(self.canvas_zasnivanje)
        self.treetab1Scroll.grid(row=0, column=1, sticky='ns')
        self.treetab1Scroll.configure(command=self.my_tree_dokumenti_tab1.yview)
        self.my_tree_dokumenti_tab1.configure(yscrollcommand=self.treetab1Scroll.set)

        self.my_tree_dokumenti_tab1.heading("#0", anchor='w', text="")
        self.my_tree_dokumenti_tab1.heading("R.br", anchor='c', text="R.br")
        self.my_tree_dokumenti_tab1.heading("Naziv dokumenta", anchor='c', text="Naziv dokumenta")
        # self.my_tree_dokumenti_tab1.heading("Datum dokumenta", anchor='c', text="Datum dokumenta")
        self.my_tree_dokumenti_tab1.heading("Tip", anchor='c', text="Tip")
        self.my_tree_dokumenti_tab1.heading("Veličina", anchor='c', text="Veličina")

        # Odredjivanje boje u redovima tabele - bela i plava, parni i neparni red
        self.my_tree_dokumenti_tab1.tag_configure('oddrow', background="white")
        self.my_tree_dokumenti_tab1.tag_configure('evenrow', background="lightblue")
        # ovde treba spisak za prikaz u tabeli
        self.prikaz_dokumenata_u_tabu1()
        # Treci frame - dugmad komande

        self.komande_tab1 = Frame(self.zasnivanje)
        self.komande_tab1.grid(row=2, column=0, padx=10, sticky="ew")
        self.komande_tab1.columnconfigure(0, weight=1)
        self.komande_tab1.columnconfigure(1, weight=1)
        self.komande_tab1.columnconfigure(2, weight=1)
        self.komande_tab1.columnconfigure(3, weight=1)
        self.komande_tab1.columnconfigure(4, weight=1)
        self.komande_tab1.columnconfigure(5, weight=1)

        self.dugme_otvori_tab1 = Button(self.komande_tab1, text="Otvori dokument", bg="lightblue", command=lambda: self.otvori_dokument("tab1"))
        self.dugme_otvori_tab1.grid(row=0, column=2, padx=10, pady=10, sticky="ew")

        self.dugme_obrisi_tab1 = Button(self.komande_tab1, text="Obriši dokument", bg="#ffcbcb", command=lambda: self.obrisi_dokument("tab1"))
        self.dugme_obrisi_tab1.grid(row=0, column=3, padx=10, pady=10, sticky="ew")

    def tab2_usavrsavanje(self):
        self.usavrsavanje = Frame(self.tab2)
        self.usavrsavanje.grid(row=0, column=0, padx=10, pady=5, sticky="nsew")
        self.usavrsavanje.columnconfigure(0, weight=1)
        self.usavrsavanje.rowconfigure(0, weight=1)
        self.usavrsavanje.rowconfigure(1, weight=16)
        self.usavrsavanje.rowconfigure(2, weight=1)

        # Prvi frame - dugme Dodaj
        self.prvi_frame_dugme_usavrsavanje = Frame(self.usavrsavanje)
        self.prvi_frame_dugme_usavrsavanje.grid(row=0, column=0, padx=10, pady=10, sticky='ew')
        self.usavrsavanje_dugme_dodaj = Button(self.prvi_frame_dugme_usavrsavanje, text="+ Dodaj dokument", font=('Arial', 11), bg="#1f4e79", fg="#fff", command=lambda: self.dodaj_dokument("tab2"))
        self.usavrsavanje_dugme_dodaj.grid(row=0, column=0, pady=0, sticky="w")
        # Drugi frame - Tabela
        self.drugi_frame_tabela_usavrsavanje = Frame(self.usavrsavanje)
        self.drugi_frame_tabela_usavrsavanje.grid(row=1, column=0, padx=10, pady=10, sticky='nsew')
        self.drugi_frame_tabela_usavrsavanje.rowconfigure(0, weight=1)
        self.drugi_frame_tabela_usavrsavanje.columnconfigure(0, weight=1)
        # Definisanje Canvasa zbog stavljanja Scroll bara - ne moze scroll bar u labelframe vec samo u canvas
        self.canvas_usavrsavanje = Canvas(self.drugi_frame_tabela_usavrsavanje)
        self.canvas_usavrsavanje.grid(row=0, column=0, sticky='nsew')
        self.canvas_usavrsavanje.columnconfigure(0, weight=1)
        self.canvas_usavrsavanje.rowconfigure(0, weight=1)
        # canvas_vrste_naloga.rowconfigure(0, weight=1)
        # Definisanje tabele sa proknjizenim nalozima
        style = ttk.Style()
        style.theme_use('default')
        style.configure("Treeview", background="#d3d3d3", foreground="black", rowheight=25, fieldbackground="d3d3d3")
        # Boja selektrovanog reda
        style.map('Treeview', background=[('selected', '#347083')])

        # Kreiranje canvasa za tabelu jer ne moze scroll bar da ide na Frame ili LabelFrame
        self.my_tree_dokumenti_tab2 = ttk.Treeview(self.canvas_usavrsavanje)
        self.my_tree_dokumenti_tab2.grid(row=0, column=0, pady=5, sticky='nsew')
        self.my_tree_dokumenti_tab2['columns'] = (
            "R.br", "Naziv dokumenta", "Tip", "Veličina")
        self.my_tree_dokumenti_tab2.column("#0", width=0, stretch=False)
        self.my_tree_dokumenti_tab2.column("R.br", anchor='c', width=6)
        self.my_tree_dokumenti_tab2.column("Naziv dokumenta", anchor='w', minwidth=120)
        # self.my_tree_dokumenti_tab2.column("Datum dokumenta", anchor='w', width=40)
        self.my_tree_dokumenti_tab2.column("Tip", anchor='c', width=10)
        self.my_tree_dokumenti_tab2.column("Veličina", anchor='c', width=10)

        # Kreiranje vertikalnog scroll bara za tabelu
        self.treetab2Scroll = ttk.Scrollbar(self.canvas_usavrsavanje)
        self.treetab2Scroll.grid(row=0, column=1, sticky='ns')
        self.treetab2Scroll.configure(command=self.my_tree_dokumenti_tab2.yview)
        self.my_tree_dokumenti_tab2.configure(yscrollcommand=self.treetab2Scroll.set)

        self.my_tree_dokumenti_tab2.heading("#0", anchor='w', text="")
        self.my_tree_dokumenti_tab2.heading("R.br", anchor='c', text="R.br")
        self.my_tree_dokumenti_tab2.heading("Naziv dokumenta", anchor='c', text="Naziv dokumenta")
        # self.my_tree_dokumenti_tab2.heading("Datum dokumenta", anchor='c', text="Datum dokumenta")
        self.my_tree_dokumenti_tab2.heading("Tip", anchor='c', text="Tip")
        self.my_tree_dokumenti_tab2.heading("Veličina", anchor='c', text="Veličina")

        # Odredjivanje boje u redovima tabele - bela i plava, parni i neparni red
        self.my_tree_dokumenti_tab2.tag_configure('oddrow', background="white")
        self.my_tree_dokumenti_tab2.tag_configure('evenrow', background="lightblue")
        # ovde treba spisak za prikaz u tabeli
        self.prikaz_dokumenata_u_tabu2()
        # Treci frame - dugmad komande

        self.komande_tab2 = Frame(self.usavrsavanje)
        self.komande_tab2.grid(row=2, column=0, padx=10, sticky="ew")
        self.komande_tab2.columnconfigure(0, weight=1)
        self.komande_tab2.columnconfigure(1, weight=1)
        self.komande_tab2.columnconfigure(2, weight=1)
        self.komande_tab2.columnconfigure(3, weight=1)
        self.komande_tab2.columnconfigure(4, weight=1)
        self.komande_tab2.columnconfigure(5, weight=1)

        self.dugme_otvori_tab2 = Button(self.komande_tab2, text="Otvori dokument", bg="lightblue", command=lambda: self.otvori_dokument("tab2"))
        self.dugme_otvori_tab2.grid(row=0, column=2, padx=10, pady=10, sticky="ew")

        self.dugme_obrisi_tab2 = Button(self.komande_tab2, text="Obriši dokument", bg="#ffcbcb", command=lambda: self.obrisi_dokument("tab2"))
        self.dugme_obrisi_tab2.grid(row=0, column=3, padx=10, pady=10, sticky="ew")

    def tab3_odmori(self):
        self.odmori = Frame(self.tab3)
        self.odmori.grid(row=0, column=0, padx=10, pady=5, sticky="nsew")
        self.odmori.columnconfigure(0, weight=1)
        self.odmori.rowconfigure(0, weight=1)
        self.odmori.rowconfigure(1, weight=16)
        self.odmori.rowconfigure(2, weight=1)

        # Prvi frame - dugme Dodaj
        self.prvi_frame_dugme_odmori = Frame(self.odmori)
        self.prvi_frame_dugme_odmori.grid(row=0, column=0, padx=10, pady=10, sticky='ew')
        self.odmori_dugme_dodaj = Button(self.prvi_frame_dugme_odmori, text="+ Dodaj dokument", font=('Arial', 11), bg="#1f4e79", fg="#fff", command=lambda: self.dodaj_dokument("tab3"))
        self.odmori_dugme_dodaj.grid(row=0, column=0, pady=0, sticky="w")
        # Drugi frame - Tabela
        self.drugi_frame_tabela_odmori = Frame(self.odmori)
        self.drugi_frame_tabela_odmori.grid(row=1, column=0, padx=10, pady=10, sticky='nsew')
        self.drugi_frame_tabela_odmori.rowconfigure(0, weight=1)
        self.drugi_frame_tabela_odmori.columnconfigure(0, weight=1)
        # Definisanje Canvasa zbog stavljanja Scroll bara - ne moze scroll bar u labelframe vec samo u canvas
        self.canvas_odmori = Canvas(self.drugi_frame_tabela_odmori)
        self.canvas_odmori.grid(row=0, column=0, sticky='nsew')
        self.canvas_odmori.columnconfigure(0, weight=1)
        self.canvas_odmori.rowconfigure(0, weight=1)
        # canvas_vrste_naloga.rowconfigure(0, weight=1)
        # Definisanje tabele sa proknjizenim nalozima
        style = ttk.Style()
        style.theme_use('default')
        style.configure("Treeview", background="#d3d3d3", foreground="black", rowheight=25, fieldbackground="d3d3d3")
        # Boja selektrovanog reda
        style.map('Treeview', background=[('selected', '#347083')])

        # Kreiranje canvasa za tabelu jer ne moze scroll bar da ide na Frame ili LabelFrame
        self.my_tree_dokumenti_tab3 = ttk.Treeview(self.canvas_odmori)
        self.my_tree_dokumenti_tab3.grid(row=0, column=0, pady=5, sticky='nsew')
        self.my_tree_dokumenti_tab3['columns'] = (
            "R.br", "Naziv dokumenta", "Tip", "Veličina")
        self.my_tree_dokumenti_tab3.column("#0", width=0, stretch=False)
        self.my_tree_dokumenti_tab3.column("R.br", anchor='c', width=6)
        self.my_tree_dokumenti_tab3.column("Naziv dokumenta", anchor='w', minwidth=120)
        # self.my_tree_dokumenti_tab3.column("Datum dokumenta", anchor='w', width=40)
        self.my_tree_dokumenti_tab3.column("Tip", anchor='c', width=10)
        self.my_tree_dokumenti_tab3.column("Veličina", anchor='c', width=10)

        # Kreiranje vertikalnog scroll bara za tabelu
        self.treetab3Scroll = ttk.Scrollbar(self.canvas_odmori)
        self.treetab3Scroll.grid(row=0, column=1, sticky='ns')
        self.treetab3Scroll.configure(command=self.my_tree_dokumenti_tab3.yview)
        self.my_tree_dokumenti_tab3.configure(yscrollcommand=self.treetab3Scroll.set)

        self.my_tree_dokumenti_tab3.heading("#0", anchor='w', text="")
        self.my_tree_dokumenti_tab3.heading("R.br", anchor='c', text="R.br")
        self.my_tree_dokumenti_tab3.heading("Naziv dokumenta", anchor='c', text="Naziv dokumenta")
        # self.my_tree_dokumenti_tab3.heading("Datum dokumenta", anchor='c', text="Datum dokumenta")
        self.my_tree_dokumenti_tab3.heading("Tip", anchor='c', text="Tip")
        self.my_tree_dokumenti_tab3.heading("Veličina", anchor='c', text="Veličina")

        # Odredjivanje boje u redovima tabele - bela i plava, parni i neparni red
        self.my_tree_dokumenti_tab3.tag_configure('oddrow', background="white")
        self.my_tree_dokumenti_tab3.tag_configure('evenrow', background="lightblue")
        # ovde treba spisak za prikaz u tabeli
        self.prikaz_dokumenata_u_tabu3()
        # Treci frame - dugmad komande

        self.komande_tab3 = Frame(self.odmori)
        self.komande_tab3.grid(row=2, column=0, padx=10, sticky="ew")
        self.komande_tab3.columnconfigure(0, weight=1)
        self.komande_tab3.columnconfigure(1, weight=1)
        self.komande_tab3.columnconfigure(2, weight=1)
        self.komande_tab3.columnconfigure(3, weight=1)
        self.komande_tab3.columnconfigure(4, weight=1)
        self.komande_tab3.columnconfigure(5, weight=1)

        self.dugme_otvori_tab3 = Button(self.komande_tab3, text="Otvori dokument", bg="lightblue", command=lambda: self.otvori_dokument("tab3"))
        self.dugme_otvori_tab3.grid(row=0, column=2, padx=10, pady=10, sticky="ew")

        self.dugme_obrisi_tab3 = Button(self.komande_tab3, text="Obriši dokument", bg="#ffcbcb", command=lambda: self.obrisi_dokument("tab3"))
        self.dugme_obrisi_tab3.grid(row=0, column=3, padx=10, pady=10, sticky="ew")

    def tab4_vrednovanje(self):
        self.vrednovanje = Frame(self.tab4)
        self.vrednovanje.grid(row=0, column=0, padx=10, pady=5, sticky="nsew")
        self.vrednovanje.columnconfigure(0, weight=1)
        self.vrednovanje.rowconfigure(0, weight=1)
        self.vrednovanje.rowconfigure(1, weight=16)
        self.vrednovanje.rowconfigure(2, weight=1)

        # Prvi frame - dugme Dodaj
        self.prvi_frame_dugme_vrednovanje = Frame(self.vrednovanje)
        self.prvi_frame_dugme_vrednovanje.grid(row=0, column=0, padx=10, pady=10, sticky='ew')
        self.vrednovanje_dugme_dodaj = Button(self.prvi_frame_dugme_vrednovanje, text="+ Dodaj dokument", font=('Arial', 11), bg="#1f4e79", fg="#fff", command=lambda: self.dodaj_dokument("tab4"))
        self.vrednovanje_dugme_dodaj.grid(row=0, column=0, pady=0, sticky="w")
        # Drugi frame - Tabela
        self.drugi_frame_tabela_vrednovanje = Frame(self.vrednovanje)
        self.drugi_frame_tabela_vrednovanje.grid(row=1, column=0, padx=10, pady=10, sticky='nsew')
        self.drugi_frame_tabela_vrednovanje.rowconfigure(0, weight=1)
        self.drugi_frame_tabela_vrednovanje.columnconfigure(0, weight=1)
        # Definisanje Canvasa zbog stavljanja Scroll bara - ne moze scroll bar u labelframe vec samo u canvas
        self.canvas_vrednovanje = Canvas(self.drugi_frame_tabela_vrednovanje)
        self.canvas_vrednovanje.grid(row=0, column=0, sticky='nsew')
        self.canvas_vrednovanje.columnconfigure(0, weight=1)
        self.canvas_vrednovanje.rowconfigure(0, weight=1)
        # canvas_vrste_naloga.rowconfigure(0, weight=1)
        # Definisanje tabele sa proknjizenim nalozima
        style = ttk.Style()
        style.theme_use('default')
        style.configure("Treeview", background="#d3d3d3", foreground="black", rowheight=25, fieldbackground="d3d3d3")
        # Boja selektrovanog reda
        style.map('Treeview', background=[('selected', '#347083')])

        # Kreiranje canvasa za tabelu jer ne moze scroll bar da ide na Frame ili LabelFrame
        self.my_tree_dokumenti_tab4 = ttk.Treeview(self.canvas_vrednovanje)
        self.my_tree_dokumenti_tab4.grid(row=0, column=0, pady=5, sticky='nsew')
        self.my_tree_dokumenti_tab4['columns'] = (
            "R.br", "Naziv dokumenta", "Tip", "Veličina")
        self.my_tree_dokumenti_tab4.column("#0", width=0, stretch=False)
        self.my_tree_dokumenti_tab4.column("R.br", anchor='c', width=6)
        self.my_tree_dokumenti_tab4.column("Naziv dokumenta", anchor='w', minwidth=120)
        # self.my_tree_dokumenti_tab4.column("Datum dokumenta", anchor='w', width=40)
        self.my_tree_dokumenti_tab4.column("Tip", anchor='c', width=10)
        self.my_tree_dokumenti_tab4.column("Veličina", anchor='c', width=10)

        # Kreiranje vertikalnog scroll bara za tabelu
        self.treetab4Scroll = ttk.Scrollbar(self.canvas_vrednovanje)
        self.treetab4Scroll.grid(row=0, column=1, sticky='ns')
        self.treetab4Scroll.configure(command=self.my_tree_dokumenti_tab4.yview)
        self.my_tree_dokumenti_tab4.configure(yscrollcommand=self.treetab4Scroll.set)

        self.my_tree_dokumenti_tab4.heading("#0", anchor='w', text="")
        self.my_tree_dokumenti_tab4.heading("R.br", anchor='c', text="R.br")
        self.my_tree_dokumenti_tab4.heading("Naziv dokumenta", anchor='c', text="Naziv dokumenta")
        # self.my_tree_dokumenti_tab4.heading("Datum dokumenta", anchor='c', text="Datum dokumenta")
        self.my_tree_dokumenti_tab4.heading("Tip", anchor='c', text="Tip")
        self.my_tree_dokumenti_tab4.heading("Veličina", anchor='c', text="Veličina")

        # Odredjivanje boje u redovima tabele - bela i plava, parni i neparni red
        self.my_tree_dokumenti_tab4.tag_configure('oddrow', background="white")
        self.my_tree_dokumenti_tab4.tag_configure('evenrow', background="lightblue")
        # ovde treba spisak za prikaz u tabeli
        self.prikaz_dokumenata_u_tabu4()
        # Treci frame - dugmad komande

        self.komande_tab4 = Frame(self.vrednovanje)
        self.komande_tab4.grid(row=2, column=0, padx=10, sticky="ew")
        self.komande_tab4.columnconfigure(0, weight=1)
        self.komande_tab4.columnconfigure(1, weight=1)
        self.komande_tab4.columnconfigure(2, weight=1)
        self.komande_tab4.columnconfigure(3, weight=1)
        self.komande_tab4.columnconfigure(4, weight=1)
        self.komande_tab4.columnconfigure(5, weight=1)

        self.dugme_otvori_tab4 = Button(self.komande_tab4, text="Otvori dokument", bg="lightblue", command=lambda: self.otvori_dokument("tab4"))
        self.dugme_otvori_tab4.grid(row=0, column=2, padx=10, pady=10, sticky="ew")

        self.dugme_obrisi_tab4 = Button(self.komande_tab4, text="Obriši dokument", bg="#ffcbcb", command=lambda: self.obrisi_dokument("tab4"))
        self.dugme_obrisi_tab4.grid(row=0, column=3, padx=10, pady=10, sticky="ew")

    def tab5_nagradjivanje(self):
        self.nagradjivanje = Frame(self.tab5)
        self.nagradjivanje.grid(row=0, column=0, padx=10, pady=5, sticky="nsew")
        self.nagradjivanje.columnconfigure(0, weight=1)
        self.nagradjivanje.rowconfigure(0, weight=1)
        self.nagradjivanje.rowconfigure(1, weight=16)
        self.nagradjivanje.rowconfigure(2, weight=1)

        # Prvi frame - dugme Dodaj
        self.prvi_frame_dugme_nagradjivanje = Frame(self.nagradjivanje)
        self.prvi_frame_dugme_nagradjivanje.grid(row=0, column=0, padx=10, pady=10, sticky='ew')
        self.nagradjivanje_dugme_dodaj = Button(self.prvi_frame_dugme_nagradjivanje, text="+ Dodaj dokument", font=('Arial', 11), bg="#1f4e79", fg="#fff", command=lambda: self.dodaj_dokument("tab5"))
        self.nagradjivanje_dugme_dodaj.grid(row=0, column=0, pady=0, sticky="w")
        # Drugi frame - Tabela
        self.drugi_frame_tabela_nagradjivanje = Frame(self.nagradjivanje)
        self.drugi_frame_tabela_nagradjivanje.grid(row=1, column=0, padx=10, pady=10, sticky='nsew')
        self.drugi_frame_tabela_nagradjivanje.rowconfigure(0, weight=1)
        self.drugi_frame_tabela_nagradjivanje.columnconfigure(0, weight=1)
        # Definisanje Canvasa zbog stavljanja Scroll bara - ne moze scroll bar u labelframe vec samo u canvas
        self.canvas_nagradjivanje = Canvas(self.drugi_frame_tabela_nagradjivanje)
        self.canvas_nagradjivanje.grid(row=0, column=0, sticky='nsew')
        self.canvas_nagradjivanje.columnconfigure(0, weight=1)
        self.canvas_nagradjivanje.rowconfigure(0, weight=1)
        # canvas_vrste_naloga.rowconfigure(0, weight=1)
        # Definisanje tabele sa proknjizenim nalozima
        style = ttk.Style()
        style.theme_use('default')
        style.configure("Treeview", background="#d3d3d3", foreground="black", rowheight=25, fieldbackground="d3d3d3")
        # Boja selektrovanog reda
        style.map('Treeview', background=[('selected', '#347083')])

        # Kreiranje canvasa za tabelu jer ne moze scroll bar da ide na Frame ili LabelFrame
        self.my_tree_dokumenti_tab5 = ttk.Treeview(self.canvas_nagradjivanje)
        self.my_tree_dokumenti_tab5.grid(row=0, column=0, pady=5, sticky='nsew')
        self.my_tree_dokumenti_tab5['columns'] = (
            "R.br", "Naziv dokumenta", "Tip", "Veličina")
        self.my_tree_dokumenti_tab5.column("#0", width=0, stretch=False)
        self.my_tree_dokumenti_tab5.column("R.br", anchor='c', width=6)
        self.my_tree_dokumenti_tab5.column("Naziv dokumenta", anchor='w', minwidth=120)
        # self.my_tree_dokumenti_tab5.column("Datum dokumenta", anchor='w', width=40)
        self.my_tree_dokumenti_tab5.column("Tip", anchor='c', width=10)
        self.my_tree_dokumenti_tab5.column("Veličina", anchor='c', width=10)

        # Kreiranje vertikalnog scroll bara za tabelu
        self.treetab5Scroll = ttk.Scrollbar(self.canvas_nagradjivanje)
        self.treetab5Scroll.grid(row=0, column=1, sticky='ns')
        self.treetab5Scroll.configure(command=self.my_tree_dokumenti_tab5.yview)
        self.my_tree_dokumenti_tab5.configure(yscrollcommand=self.treetab5Scroll.set)

        self.my_tree_dokumenti_tab5.heading("#0", anchor='w', text="")
        self.my_tree_dokumenti_tab5.heading("R.br", anchor='c', text="R.br")
        self.my_tree_dokumenti_tab5.heading("Naziv dokumenta", anchor='c', text="Naziv dokumenta")
        # self.my_tree_dokumenti_tab5.heading("Datum dokumenta", anchor='c', text="Datum dokumenta")
        self.my_tree_dokumenti_tab5.heading("Tip", anchor='c', text="Tip")
        self.my_tree_dokumenti_tab5.heading("Veličina", anchor='c', text="Veličina")

        # Odredjivanje boje u redovima tabele - bela i plava, parni i neparni red
        self.my_tree_dokumenti_tab5.tag_configure('oddrow', background="white")
        self.my_tree_dokumenti_tab5.tag_configure('evenrow', background="lightblue")
        # ovde treba spisak za prikaz u tabeli
        self.prikaz_dokumenata_u_tabu5()
        # Treci frame - dugmad komande

        self.komande_tab5 = Frame(self.nagradjivanje)
        self.komande_tab5.grid(row=2, column=0, padx=10, sticky="ew")
        self.komande_tab5.columnconfigure(0, weight=1)
        self.komande_tab5.columnconfigure(1, weight=1)
        self.komande_tab5.columnconfigure(2, weight=1)
        self.komande_tab5.columnconfigure(3, weight=1)
        self.komande_tab5.columnconfigure(4, weight=1)
        self.komande_tab5.columnconfigure(5, weight=1)

        self.dugme_otvori_tab5 = Button(self.komande_tab5, text="Otvori dokument", bg="lightblue", command=lambda: self.otvori_dokument("tab5"))
        self.dugme_otvori_tab5.grid(row=0, column=2, padx=10, pady=10, sticky="ew")

        self.dugme_obrisi_tab5 = Button(self.komande_tab5, text="Obriši dokument", bg="#ffcbcb", command=lambda: self.obrisi_dokument("tab5"))
        self.dugme_obrisi_tab5.grid(row=0, column=3, padx=10, pady=10, sticky="ew")

    def tab6_pio(self):
        self.pio = Frame(self.tab6)
        self.pio.grid(row=0, column=0, padx=10, pady=5, sticky="nsew")
        self.pio.columnconfigure(0, weight=1)
        self.pio.rowconfigure(0, weight=1)
        self.pio.rowconfigure(1, weight=16)
        self.pio.rowconfigure(2, weight=1)

        # Prvi frame - dugme Dodaj
        self.prvi_frame_dugme_pio = Frame(self.pio)
        self.prvi_frame_dugme_pio.grid(row=0, column=0, padx=10, pady=10, sticky='ew')
        self.pio_dugme_dodaj = Button(self.prvi_frame_dugme_pio, text="+ Dodaj dokument", font=('Arial', 11), bg="#1f4e79", fg="#fff", command=lambda: self.dodaj_dokument("tab6"))
        self.pio_dugme_dodaj.grid(row=0, column=0, pady=0, sticky="w")
        # Drugi frame - Tabela
        self.drugi_frame_tabela_pio = Frame(self.pio)
        self.drugi_frame_tabela_pio.grid(row=1, column=0, padx=10, pady=10, sticky='nsew')
        self.drugi_frame_tabela_pio.rowconfigure(0, weight=1)
        self.drugi_frame_tabela_pio.columnconfigure(0, weight=1)
        # Definisanje Canvasa zbog stavljanja Scroll bara - ne moze scroll bar u labelframe vec samo u canvas
        self.canvas_pio = Canvas(self.drugi_frame_tabela_pio)
        self.canvas_pio.grid(row=0, column=0, sticky='nsew')
        self.canvas_pio.columnconfigure(0, weight=1)
        self.canvas_pio.rowconfigure(0, weight=1)
        # canvas_vrste_naloga.rowconfigure(0, weight=1)
        # Definisanje tabele sa proknjizenim nalozima
        style = ttk.Style()
        style.theme_use('default')
        style.configure("Treeview", background="#d3d3d3", foreground="black", rowheight=25, fieldbackground="d3d3d3")
        # Boja selektrovanog reda
        style.map('Treeview', background=[('selected', '#347083')])

        # Kreiranje canvasa za tabelu jer ne moze scroll bar da ide na Frame ili LabelFrame
        self.my_tree_dokumenti_tab6 = ttk.Treeview(self.canvas_pio)
        self.my_tree_dokumenti_tab6.grid(row=0, column=0, pady=5, sticky='nsew')
        self.my_tree_dokumenti_tab6['columns'] = (
            "R.br", "Naziv dokumenta", "Tip", "Veličina")
        self.my_tree_dokumenti_tab6.column("#0", width=0, stretch=False)
        self.my_tree_dokumenti_tab6.column("R.br", anchor='c', width=6)
        self.my_tree_dokumenti_tab6.column("Naziv dokumenta", anchor='w', minwidth=120)
        #self.my_tree_dokumenti_tab6.column("Datum dokumenta", anchor='w', width=40)
        self.my_tree_dokumenti_tab6.column("Tip", anchor='c', width=10)
        self.my_tree_dokumenti_tab6.column("Veličina", anchor='c', width=10)

        # Kreiranje vertikalnog scroll bara za tabelu
        self.treetab6Scroll = ttk.Scrollbar(self.canvas_pio)
        self.treetab6Scroll.grid(row=0, column=1, sticky='ns')
        self.treetab6Scroll.configure(command=self.my_tree_dokumenti_tab6.yview)
        self.my_tree_dokumenti_tab6.configure(yscrollcommand=self.treetab6Scroll.set)

        self.my_tree_dokumenti_tab6.heading("#0", anchor='w', text="")
        self.my_tree_dokumenti_tab6.heading("R.br", anchor='c', text="R.br")
        self.my_tree_dokumenti_tab6.heading("Naziv dokumenta", anchor='c', text="Naziv dokumenta")
        # self.my_tree_dokumenti_tab6.heading("Datum dokumenta", anchor='c', text="Datum dokumenta")
        self.my_tree_dokumenti_tab6.heading("Tip", anchor='c', text="Tip")
        self.my_tree_dokumenti_tab6.heading("Veličina", anchor='c', text="Veličina")

        # Odredjivanje boje u redovima tabele - bela i plava, parni i neparni red
        self.my_tree_dokumenti_tab6.tag_configure('oddrow', background="white")
        self.my_tree_dokumenti_tab6.tag_configure('evenrow', background="lightblue")
        # ovde treba spisak za prikaz u tabeli
        self.prikaz_dokumenata_u_tabu6()
        # Treci frame - dugmad komande

        self.komande_tab6 = Frame(self.pio)
        self.komande_tab6.grid(row=2, column=0, padx=10, sticky="ew")
        self.komande_tab6.columnconfigure(0, weight=1)
        self.komande_tab6.columnconfigure(1, weight=1)
        self.komande_tab6.columnconfigure(2, weight=1)
        self.komande_tab6.columnconfigure(3, weight=1)
        self.komande_tab6.columnconfigure(4, weight=1)
        self.komande_tab6.columnconfigure(5, weight=1)

        self.dugme_otvori_tab6 = Button(self.komande_tab6, text="Otvori dokument", bg="lightblue", command=lambda: self.otvori_dokument("tab6"))
        self.dugme_otvori_tab6.grid(row=0, column=2, padx=10, pady=10, sticky="ew")

        self.dugme_obrisi_tab6 = Button(self.komande_tab6, text="Obriši dokument", bg="#ffcbcb", command=lambda: self.obrisi_dokument("tab6"))
        self.dugme_obrisi_tab6.grid(row=0, column=3, padx=10, pady=10, sticky="ew")
    ''' END FUNKCIJE TRECEG FRAME PODACI O ZAPOSLENOM'''

    def __init__(self, master):
        self.master = master
        self.screen_width = str(master.winfo_screenwidth())
        self.screen_height = str(master.winfo_screenheight()-60)
        self.master.geometry(self.screen_width+'x'+self.screen_height+'+0+0')
        self.master.resizable(False, False)
        self.master.title("Personalni dosije")
        self.id_zaposlenog = IntVar()

        # DUGMAD - prvi red

        self.dugmad_frame = Frame(self.master, bg="red")
        self.dugmad_frame.grid(row=0, column=0, padx=10, pady=1, sticky="nsew")
        self.dugmad_frame.rowconfigure(0, weight=1)
        self.dugmad_frame.columnconfigure(0, weight=1)
        self.dugmad_frame.columnconfigure(1, weight=1)
        self.dugmad_frame.columnconfigure(2, weight=1)
        self.dugmad_frame.columnconfigure(3, weight=1)
        self.dugmad_frame.columnconfigure(4, weight=1)

        self.radna_mesta = Button(self.dugmad_frame, text="Početna", font=("Arial", 12, ""), bg="#0099cc", fg="#fff",
                                  command=self.otvori_pocetni)
        self.radna_mesta.grid(row=0, column=0, sticky="nsew")
        self.vrste = Button(self.dugmad_frame, text="Radna mesta", font=("Arial", 12, ""), bg="#0099cc", fg="#fff",
                            command=self.prozor_radna_mesta)
        self.vrste.grid(row=0, column=1, sticky="nsew")
        self.grupe = Button(self.dugmad_frame, text="Zvanja", font=("Arial", 12, ""), bg="#0099cc", fg="#fff",
                            command=self.prozor_zvanja)
        self.grupe.grid(row=0, column=2, sticky="nsew")
        self.razredi = Button(self.dugmad_frame, text="Vrste zaposlenja", font=("Arial", 12, ""), bg="#0099cc",
                              fg="#fff", command=self.prozor_zaposlenja)
        self.razredi.grid(row=0, column=3, sticky="nsew")
        self.sistem = Button(self.dugmad_frame, text="Dodaj zaposlenog", font=("Arial", 12, ""), bg="#1f4e79",
                             fg="#fff", command=self.dodaj_zaposlenog)
        self.sistem.grid(row=0, column=4, sticky="nsew")

        # PRETRAGA IMENA COMBOBOX - drugi red
        self.pretraga_frame = Frame(self.master, bg='#898989')
        self.pretraga_frame.grid(row=1, column=0, padx=10, pady=1, sticky="nsew")
        self.pretraga_frame.rowconfigure(0, weight=1)
        self.pretraga_frame.columnconfigure(0, weight=1)

        # custom_font = ("Verdana", 14)
        # self.master.option_add("*TCombobox*Listbox.font", custom_font)

        # Combobox za izbor vrste naloga
        self.izaberi_zaposlenog = self.lista_zaposlenih()
        self.pretraga_combo = ttk.Combobox(self.pretraga_frame, values=list(self.izaberi_zaposlenog.keys()),
                                           state="readonly", background="lightblue", font="Helvetica 16")
        self.pretraga_combo.grid(row=0, column=0, padx=10)
        self.pretraga_combo.bind("<<ComboboxSelected>>", self.on_select)

        # POCETNI EKRAN
        self.pocetni_frame = Frame(self.master)
        self.pocetni_frame.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")
        self.pocetni_frame.rowconfigure(0, weight=1)
        self.pocetni_frame.columnconfigure(0, weight=1)
        self.pocetni_frame.columnconfigure(1, weight=1)
        self.pocetni_frame.columnconfigure(2, weight=1)

        # Prvi grafikon: Ukupan broj zaposlenih - odredjeno neodredjeno
        self.prvi_grafikon = Frame(self.pocetni_frame, bg="red")
        self.prvi_grafikon.grid(row=0, column=0, padx=10, pady=100, sticky="nsew")
        self.prvi_grafikon.rowconfigure(0, weight=1)
        self.prvi_grafikon.columnconfigure(0, weight=1)
        # Podaci - dve promenljive
        podaci_za_prvi_grafikon = self.prvi_grafikon_podaci()
        labels_1 = []
        values_1 = []
        for podatak in podaci_za_prvi_grafikon:
            labels_1.append(podatak[0])
            values_1.append(podatak[1])

        # Funkcija za prikaz procenata i apsolutnih vrednosti
        def func(pct, all_vals):
            absolute = int(round(pct / 100. * sum(all_vals)))  # Izračunavanje apsolutnih vrednosti
            return f"{pct:.1f}%\n({absolute})"  # Formatiranje kao procenat + apsolutna vrednost

        # Kreiranje figure i dodavanje pie chart-a
        fig = Figure(figsize=(5, 5), dpi=100, facecolor="none")
        ax = fig.add_subplot(111)
        ax.set_facecolor("none")  # Transparentna pozadina za subplot

        colors_1 = self.generisi_boje(len(labels_1))

        ax.pie(values_1, labels=labels_1, autopct=lambda pct: func(pct, values_1), colors=colors_1)
        ax.set_title("Zaposleni prema vrsti zaposlenja (" + str(sum(values_1)) + ")")
        # Integracija sa Tkinterom
        # Integracija matplotlib figure sa Tkinterom pomoću grid-a
        canvas = FigureCanvasTkAgg(fig, master=self.prvi_grafikon)
        canvas.draw()
        canvas.get_tk_widget().grid(row=0, column=0, sticky="nsew")  # Postavljanje grafikona u grid

        # Drugi grafikon> Broj zaposlenih prema zvanju
        self.drugi_grafikon = Frame(self.pocetni_frame)
        self.drugi_grafikon.grid(row=0, column=1, padx=10, pady=100, sticky="nsew")
        self.drugi_grafikon.rowconfigure(0, weight=1)
        self.drugi_grafikon.columnconfigure(0, weight=1)

        # Podaci - dve promenljive
        podaci_za_drugi_grafikon = self.drugi_grafikon_podaci()
        labels_drugi = []
        values_drugi = []
        for podatak in podaci_za_drugi_grafikon:
            labels_drugi.append(podatak[0])
            values_drugi.append(podatak[1])

        # labels_drugi = ["Položaj", "Savetnik", "Saradnik", "Referent", "Nameštenik"]
        # values_drugi = [1, 3, 1, 6, 2]
        colors_2 = self.generisi_boje(len(labels_drugi))
        # Kreiranje figure i horizontalnog bar chart-a
        fig = Figure(figsize=(5, 5), dpi=100)  # Podešavanje veličine figure
        ax = fig.add_subplot(111)
        ax.bar(labels_drugi, values_drugi, color=colors_2)  # Crtanje bar chart-a

        # Dodavanje naziva osa
        # ax.set_xlabel("Vrednosti")
        # ax.set_ylabel("Promenljive")
        ax.set_title("Zaposleni prema zvanju (" + str(sum(values_drugi)) + ")")

        # Integracija sa Tkinterom
        # Integracija matplotlib figure sa Tkinterom pomoću grid-a
        canvas_drugi = FigureCanvasTkAgg(fig, master=self.drugi_grafikon)
        canvas_drugi.draw()
        canvas_drugi.get_tk_widget().grid(row=0, column=0, sticky="nsew")  # Postavljanje grafikona u grid

        # Treci grafikom > Zaposleni prema polu
        self.treci_grafikon = Frame(self.pocetni_frame, bg="red")
        self.treci_grafikon.grid(row=0, column=2, padx=10, pady=100, sticky="nsew")
        self.treci_grafikon.rowconfigure(0, weight=1)
        self.treci_grafikon.columnconfigure(0, weight=1)
        # Podaci - dve promenljive
        podaci_za_treci_grafikon = self.treci_grafikon_podaci()
        labels_treci = []
        values_treci = []
        for podatak in podaci_za_treci_grafikon:
            if podatak[0] == 0:
                labels_treci.append("Ženski")
            else:
                labels_treci.append("Muški")
            values_treci.append(podatak[1])

        # labels_drugi = ["Položaj", "Savetnik", "Saradnik", "Referent", "Nameštenik"]
        # values_drugi = [1, 3, 1, 6, 2]
        colors_3 = self.generisi_boje(len(labels_treci))

        # labels_treci = ["Muški", "Ženski"]
        # values_treci = [7, 6]

        # Funkcija za prikaz procenata i apsolutnih vrednosti
        def func_treci(pct, all_vals):
            absolute = int(round(pct / 100. * sum(all_vals)))  # Izračunavanje apsolutnih vrednosti
            return f"{pct:.1f}%\n({absolute})"  # Formatiranje kao procenat + apsolutna vrednost

        # Kreiranje figure i dodavanje pie chart-a
        fig_treci = Figure(figsize=(5, 5), dpi=100, facecolor="none")
        ax_treci = fig_treci.add_subplot(111)
        ax_treci.set_facecolor("none")  # Transparentna pozadina za subplot

        ax_treci.pie(values_treci, labels=labels_treci, autopct=lambda pct: func_treci(pct, values_treci),
                     colors=colors_3)
        ax_treci.set_title("Zaposleni prema polu (" + str(sum(values_treci)) + ")")
        # Integracija sa Tkinterom
        # Integracija matplotlib figure sa Tkinterom pomoću grid-a
        canvas_treci = FigureCanvasTkAgg(fig_treci, master=self.treci_grafikon)
        canvas_treci.draw()
        canvas_treci.get_tk_widget().grid(row=0, column=0, sticky="nsew")  # Postavljanje grafikona u grid

        # PODACI O ZAPOSLENIMA
        self.pregled_frame = Frame(self.master)
        self.pregled_frame.grid(row=2, column=0, pady=5, sticky="nsew")
        self.pregled_frame.rowconfigure(0, weight=1)
        self.pregled_frame.rowconfigure(1, weight=8)
        self.pregled_frame.columnconfigure(0, weight=1)

        # Define a custom font
        custom_font_light = tkFont.Font(family="Arial", size=10)
        custom_font_bold = tkFont.Font(family="Arial", size=10, weight="bold")

        # Traka sa pojedinacnim podacima o zaposlenom
        self.podaci_zaposleni = LabelFrame(self.pregled_frame, text="Podaci o radniku")
        self.podaci_zaposleni.grid(row=0, column=0, padx=10, pady=5, sticky="nsew")
        self.podaci_zaposleni.rowconfigure(0, weight=1)
        self.podaci_zaposleni.rowconfigure(1, weight=1)
        self.podaci_zaposleni.rowconfigure(2, weight=1)
        self.podaci_zaposleni.rowconfigure(3, weight=1)
        self.podaci_zaposleni.rowconfigure(4, weight=1)
        self.podaci_zaposleni.columnconfigure(0, weight=1)
        self.podaci_zaposleni.columnconfigure(1, weight=1)
        self.podaci_zaposleni.columnconfigure(2, weight=1)
        self.podaci_zaposleni.columnconfigure(3, weight=1)
        self.podaci_zaposleni.columnconfigure(4, weight=1)
        self.podaci_zaposleni.columnconfigure(5, weight=1)
        self.podaci_zaposleni.columnconfigure(6, weight=1)
        self.podaci_zaposleni.columnconfigure(7, weight=1)
        self.podaci_zaposleni.columnconfigure(8, weight=1)

        podaci = self.podaci_o_zaposlenom(self.id_zaposlenog)

        self.radno_mesto_label = Label(self.podaci_zaposleni, text="Radno mesto:", font=custom_font_light)
        self.radno_mesto_label.grid(row=0, column=0, padx=5, sticky="w")

        self.radno_mesto = Label(self.podaci_zaposleni, text=podaci[0][0], width=50, anchor="w", font=custom_font_bold)
        self.radno_mesto.grid(row=0, column=1, padx=5, sticky="w")

        self.zvanje_label = Label(self.podaci_zaposleni, text="Zvanje:", font=custom_font_light)
        self.zvanje_label.grid(row=1, column=0, padx=5, sticky="w")

        self.zvanje = Label(self.podaci_zaposleni, text=podaci[0][1], font=custom_font_bold)
        self.zvanje.grid(row=1, column=1, padx=5, sticky="w")

        self.platna_grupa_label = Label(self.podaci_zaposleni, text="Platna grupa:", font=custom_font_light)
        self.platna_grupa_label.grid(row=2, column=0, padx=5, sticky="w")

        self.platna_grupa = Label(self.podaci_zaposleni, text=podaci[0][2], font=custom_font_bold)
        self.platna_grupa.grid(row=2, column=1, padx=5, sticky="w")

        self.platni_razred_label = Label(self.podaci_zaposleni, text="Platni razred:", font=custom_font_light)
        self.platni_razred_label.grid(row=3, column=0, padx=5, sticky="w")

        self.platni_razred = Label(self.podaci_zaposleni, text=podaci[0][3], font=custom_font_bold)
        self.platni_razred.grid(row=3, column=1, padx=5, sticky="w")

        self.koeficijent_label = Label(self.podaci_zaposleni, text="Koeficijent:", font=custom_font_light)
        self.koeficijent_label.grid(row=4, column=0, padx=5, sticky="w")

        self.koeficijent = Label(self.podaci_zaposleni, text=podaci[0][4], font=custom_font_bold)
        self.koeficijent.grid(row=4, column=1, padx=5, sticky="w")

        self.vrsta_zaposlenja_label = Label(self.podaci_zaposleni, text="Zaposlenje:", font=custom_font_light)
        self.vrsta_zaposlenja_label.grid(row=0, column=2, padx=5, sticky="w")

        if podaci[0][6] == 2:
            zaposlenje = "Do: " + self.ispisi_datum_isteka_radnog_odnosa(self.id_zaposlenog)
        else:
            zaposlenje = podaci[0][5]

        self.vrsta_zaposlenja = Label(self.podaci_zaposleni, text=zaposlenje, font=custom_font_bold)
        self.vrsta_zaposlenja.grid(row=0, column=3, padx=5, sticky="w")

        ukupan_staz_zaposlenog = self.izracunaj_ukupan_staz_zaposlenog(self.id_zaposlenog)

        if ukupan_staz_zaposlenog is None:
            staz_za_prikaz_ukupno = "0"
        else:
            staz_za_prikaz_ukupno = self.godina_mesec_dan(ukupan_staz_zaposlenog)

        self.ukupan_staz_label = Label(self.podaci_zaposleni, text="Ukupan staž:", font=custom_font_light)
        self.ukupan_staz_label.grid(row=1, column=2, padx=5, sticky="w")

        self.ukupan_staz = Label(self.podaci_zaposleni, text=staz_za_prikaz_ukupno, font=custom_font_bold)
        self.ukupan_staz.grid(row=1, column=3, padx=5, sticky="w")

        staz_zaposlenog_poslodavac = self.izracunaj_staz_zaposlenog_kod_poslodavca(self.id_zaposlenog)
        if staz_zaposlenog_poslodavac is None:
            staz_za_prikaz_poslodavac = "0"
        else:
            staz_za_prikaz_poslodavac = self.godina_mesec_dan(staz_zaposlenog_poslodavac)

        self.staz_poslodavac_label = Label(self.podaci_zaposleni, text="Staž kod poslodavca:", font=custom_font_light)
        self.staz_poslodavac_label.grid(row=2, column=2, padx=5, sticky="w")

        self.staz_poslodavac = Label(self.podaci_zaposleni, text=staz_za_prikaz_poslodavac, font=custom_font_bold)
        self.staz_poslodavac.grid(row=2, column=3, padx=5, sticky="w")

        self.staz_na_datum_button = Button(self.podaci_zaposleni, text="Staž na datum", bg="lightblue",
                                           command=self.otvori_prozor_staz_na_datum)
        self.staz_na_datum_button.grid(row=4, column=2, padx=5, sticky="ew")

        self.pregled_staza_button = Button(self.podaci_zaposleni, text="Unos i pregled staža", bg="#0099cc", fg="#fff",
                                           command=self.otvori_prozor_radni_staz)
        self.pregled_staza_button.grid(row=3, column=2, padx=5, sticky="ew")

        self.izmeni_button = Button(self.podaci_zaposleni, text="Izmena podataka o zaposlenom", bg="#ffd3ac",
                                    command=self.azuriraj_zaposlenog)
        self.izmeni_button.grid(row=0, column=4, rowspan=3, padx=5, sticky="nsew")

        self.obrisi_button = Button(self.podaci_zaposleni, text="Brisanje zaposlenog", bg="#e65447", fg="#fff",
                                    command=self.obrisi_zaposlenog)
        self.obrisi_button.grid(row=3, column=4, padx=5, pady=3, sticky="ew")

        # Notebook sa dokumentima iz personalnog dosijea
        self.dokumenti_dosije = LabelFrame(self.pregled_frame, text="Dokumentacija")
        self.dokumenti_dosije.grid(row=1, column=0, padx=10, pady=1, sticky="nsew")
        self.dokumenti_dosije.rowconfigure(0, weight=1)
        self.dokumenti_dosije.columnconfigure(0, weight=1)

        self.tabovi = ttk.Notebook(self.dokumenti_dosije)
        self.tabovi.grid(row=0, column=0, sticky='nsew')
        # tabovi.bind('<<NotebookTabChanged>>', self.on_tab_change)

        self.tab1 = Frame(self.tabovi)
        self.tab1.columnconfigure(0, weight=1)
        self.tab1.rowconfigure(0, weight=1)

        self.tab2 = Frame(self.tabovi)
        self.tab2.columnconfigure(0, weight=1)
        self.tab2.rowconfigure(0, weight=1)

        self.tab3 = Frame(self.tabovi)
        self.tab3.columnconfigure(0, weight=1)
        self.tab3.rowconfigure(0, weight=1)

        self.tab4 = Frame(self.tabovi)
        self.tab4.columnconfigure(0, weight=1)
        self.tab4.rowconfigure(0, weight=1)

        self.tab5 = Frame(self.tabovi)
        self.tab5.columnconfigure(0, weight=1)
        self.tab5.rowconfigure(0, weight=1)

        self.tab6 = Frame(self.tabovi)
        self.tab6.columnconfigure(0, weight=1)
        self.tab6.rowconfigure(0, weight=1)

        self.tabovi.add(self.tab1, text="Zasnivanje radnog odnosa")
        self.tabovi.add(self.tab2, text="Usavršavanje")
        self.tabovi.add(self.tab3, text="Odmori i odsustva")
        self.tabovi.add(self.tab4, text="Vrednovanje rada")
        self.tabovi.add(self.tab5, text="Nagrađivanje i kazne")
        self.tabovi.add(self.tab6, text="PIO")

        # Tabela u Tab 1 - Zasnivanje radnog odnosa
        self.tab1_zasnivanje()

        # Tabela u Tab 2 - Usavrsavanje
        self.tab2_usavrsavanje()

        # Tabela u Ta3 - Odmori i odsustva
        self.tab3_odmori()

        # Tabela u Tab4 - Vrednovanje rada
        self.tab4_vrednovanje()

        # Tabela u Tab5 - Nagradjivanje i kazne
        self.tab5_nagradjivanje()

        # Tabela u Tab6 - PIO
        self.tab6_pio()

