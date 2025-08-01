from tkinter import Toplevel, Label, Entry, Button, ttk, messagebox, Frame
from tkcalendar import DateEntry
from mysql.connector import Error
from views.prozori import DimenzijeProzora
from models.radnamestamodel import RadnaMestaModel
from models.zvanjamodel import ZvanjaModel
from models.zaposlenjamodel import ZaposlenjaModel
from models.zaposlenimodel import ZaposleniModel
from views.pretraga import Pretraga
from models.odredjenomodel import OdredjenoModel
from models.radnistazmodel import RadniStazModel
from views.kontrolaunosa import KontrolaUnosa


class DodajZaposlenog:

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

    @staticmethod
    def ukloni_border(event, naziv_polja):
        naziv_polja.config(highlightthickness=0)

    # U tabelu unosim pol 1 ako je muski i 0 ako je zenski
    @staticmethod
    def pol_boolean(izabrano):
        if izabrano == "Muški":
            return 1
        else:
            return 0

    def ocisti_polja_za_unos(self):
        # Prvo isprazniti polja
        self.ime_entry.delete(0, 'end')
        self.prezime_entry.delete(0, 'end')
        self.platna_grupa_entry.delete(0, 'end')
        self.platni_razred_entry.delete(0, 'end')
        self.koeficijent_entry.delete(0, 'end')
        self.datum_zaposlenja_entry.delete(0, 'end')
        self.vrste_zaposlenja_combo.set("")
        self.radno_mesto_combo.set("")
        self.zvanje_combo.set("")
        self.pol_combo.set("")
        self.datum_odredjeno.grid_remove()

        self.radno_mesto_frame.config(highlightthickness=0)
        self.zvanja_frame.config(highlightthickness=0)
        self.vrsta_zaposlenja_frame.config(highlightthickness=0)
        self.ime_entry.config(highlightthickness=0)
        self.prezime_entry.config(highlightthickness=0)
        self.koeficijent_entry.config(highlightthickness=0)
        self.pol_frame.config(highlightthickness=0)
        self.ime_entry.focus()

    def sacuvaj_podatke(self):
        id_radnog_mesta = self.get_id_radno_mesto()
        id_zvanja = self.get_id_zvanje()
        id_zaposlenja = self.get_id_zaposlenje()
        ime_zaposlenog = self.ime_entry.get()
        prezime_zaposlenog = self.prezime_entry.get()
        datum_zaposlenja = self.datum_zaposlenja_entry.get_date()
        pocetni_datum = datum_zaposlenja.strftime('%Y-%m-%d')
        platna_grupa = self.platna_grupa_entry.get()
        platni_razred = self.platni_razred_entry.get()
        koeficijent = self.koeficijent_entry.get()
        izabrani_pol = self.pol_combo.get()
        kontrola = KontrolaUnosa()
        brojac_gresaka = 0
        if id_radnog_mesta is None:
            # promeni border frame
            kontrola.proveri_unos(self.radno_mesto_frame)
            brojac_gresaka += 1
        if id_zvanja is None:
            # promeni border frame
            kontrola.proveri_unos(self.zvanja_frame)
            brojac_gresaka += 1
        if id_zaposlenja is None:
            # promeni border frame
            kontrola.proveri_unos(self.vrsta_zaposlenja_frame)
            brojac_gresaka += 1
        if ime_zaposlenog == "":
            # promeni border entry polja
            kontrola.proveri_unos(self.ime_entry)
            brojac_gresaka += 1
        if prezime_zaposlenog == "":
            # promeni border entry polja
            kontrola.proveri_unos(self.prezime_entry)
            brojac_gresaka += 1
        if koeficijent == "":
            # promeni border entry polja
            kontrola.proveri_unos(self.koeficijent_entry)
            brojac_gresaka += 1
        if izabrani_pol == "":
            # promeni border frame
            kontrola.proveri_unos(self.pol_frame)
            brojac_gresaka += 1
        if brojac_gresaka == 0:
            pol = self.pol_boolean(izabrani_pol)
            try:
                novi_zaposleni = ZaposleniModel()
                novi_zaposleni.insert_zaposleni(ime_zaposlenog, prezime_zaposlenog, id_zaposlenja, id_radnog_mesta, id_zvanja, platna_grupa, platni_razred, koeficijent, pol)
                messagebox.showinfo("Urađeno", "Uspešno ste dodali novog zaposlenog!",
                                       parent=self.prozor_unos_radnika)
                self.ocisti_polja_za_unos()

                poslednji_zaposleni = novi_zaposleni.pronadji_poslednji()
                id_poslednjeg_zaposlenog = poslednji_zaposleni[0][0]
                # ako je novozaposleni na odredjeno vreme, treba u tabelu odredjeno uneti datum zavrsetka ugovora
                if id_zaposlenja == 2:
                    datum_trajanja_ugovora = self.datum_odredjeno.get_date()
                    zavrsni_datum = datum_trajanja_ugovora.strftime('%Y-%m-%d')
                    odredjeno_model = OdredjenoModel()
                    try:
                        odredjeno_model.insert_odredjeno(id_poslednjeg_zaposlenog, zavrsni_datum)
                    except Error as e:
                        messagebox.showwarning("Greška", "Nešto nije u redu sa unosom datuma završetka rada na odredjeno u bazu!",
                                               parent=self.prozor_unos_radnika)

                # U tabelu radni staz treba uneti datum zasnivanja radnog odnosa u Juznobackom upravnom okrugu
                try:
                    radni_staz_pocetak = RadniStazModel()
                    radni_staz_pocetak.insert_staz_pocetak_okrug(pocetni_datum, id_poslednjeg_zaposlenog)
                except Error as e:
                    messagebox.showwarning("Greška", "Nešto nije u redu sa unosom datuma zasnivanja radnog odnosa u bazu!",
                                           parent=self.prozor_unos_radnika)
                Pretraga(self.master)
            except Error as e:
                messagebox.showwarning("Greška", "Nešto nije u redu sa unosom podataka u bazu!",
                                       parent=self.prozor_unos_radnika)
        else:
            messagebox.showwarning("Greška", "Niste popunili sva potrebna polja!",
                                parent=self.prozor_unos_radnika)

    # Ova funkcija se koristi da prikaze polje za unos datuma, ako se odabere odredjeno vreme - inace je ovo polje sakriveno
    def otvori_polje_datum(self, e):
        izabrano = self.vrste_zaposlenja_combo.get()
        if izabrano == "Odredjeno":
            self.datum_odredjeno.grid(row=4, column=2, sticky='w')
        else:
            self.datum_odredjeno.grid_remove()

    def prevent_close(self, e):
        pass

    def __init__(self, master):
        self.master = master
        self.prozor_unos_radnika = Toplevel(self.master)
        self.prozor_unos_radnika.grab_set()
        self.prozor_unos_radnika.title("Unos novog zaposlenog")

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
        self.prozor_unos_radnika.geometry("{}x{}+{}+{}".format(window_width, window_height, x_cordinate, y_cordinate))
        self.prozor_unos_radnika.resizable(False, False)

        self.prozor_unos_radnika.columnconfigure(0, weight=1)
        self.prozor_unos_radnika.columnconfigure(1, weight=1)
        self.prozor_unos_radnika.columnconfigure(2, weight=1)
        self.prozor_unos_radnika.rowconfigure(0, weight=1)
        self.prozor_unos_radnika.rowconfigure(1, weight=1)
        self.prozor_unos_radnika.rowconfigure(2, weight=1)
        self.prozor_unos_radnika.rowconfigure(3, weight=1)
        self.prozor_unos_radnika.rowconfigure(4, weight=1)
        self.prozor_unos_radnika.rowconfigure(5, weight=1)
        self.prozor_unos_radnika.rowconfigure(6, weight=1)
        self.prozor_unos_radnika.rowconfigure(7, weight=1)
        self.prozor_unos_radnika.rowconfigure(8, weight=1)
        self.prozor_unos_radnika.rowconfigure(9, weight=1)
        self.prozor_unos_radnika.rowconfigure(10, weight=1)
        self.prozor_unos_radnika.rowconfigure(11, weight=1)

        self.naslov = Label(self.prozor_unos_radnika, text="UNOS NOVOG ZAPOSLENOG", font=vrsta_slova_naslov)
        self.naslov.grid(row=0, column=1, padx=10)

        self.ime_label = Label(self.prozor_unos_radnika, text="Ime:", font=vrsta_slova)
        self.ime_label.grid(row=1, column=0, padx=10, sticky="e")

        self.ime_entry = Entry(self.prozor_unos_radnika, font=vrsta_slova)
        self.ime_entry.grid(row=1, column=1, padx=10, sticky='ew')
        self.ime_entry.bind("<Button-1>", lambda event: self.ukloni_border(event, self.ime_entry))

        self.prezime_label = Label(self.prozor_unos_radnika, text="Prezime:", font=vrsta_slova)
        self.prezime_label.grid(row=2, column=0, padx=10, sticky="e")

        self.prezime_entry = Entry(self.prozor_unos_radnika, font=vrsta_slova)
        self.prezime_entry.grid(row=2, column=1, padx=10, sticky='ew')
        self.prezime_entry.bind("<Button-1>", lambda event: self.ukloni_border(event, self.prezime_entry))

        self.datum_zaposlenja_label = Label(self.prozor_unos_radnika, text="Datum zaposlenja:", font=vrsta_slova)
        self.datum_zaposlenja_label.grid(row=3, column=0, padx=10, sticky="e")

        self.datum_zaposlenja_entry = DateEntry(self.prozor_unos_radnika, selectmode='day', locale='sr_RS',
                                         date_pattern='dd.MM.yyyy', font='5', state='readonly')
        self.datum_zaposlenja_entry.grid(row=3, padx=10, column=1, sticky='ew')
        self.datum_zaposlenja_entry._calendar.unbind("<FocusOut>")
        self.datum_zaposlenja_entry._calendar.bind("<FocusOut>", self.prevent_close)
        self.vrsta_zaposlenja_label = Label(self.prozor_unos_radnika, text="Vrsta zaposlenja:", font=vrsta_slova)
        self.vrsta_zaposlenja_label.grid(row=4, column=0, padx=10, sticky="e")

        self.vrsta_zaposlenja_frame = Frame(self.prozor_unos_radnika)
        self.vrsta_zaposlenja_frame.grid(row=4, column=1, padx=10, sticky="ew")
        self.vrsta_zaposlenja_frame.rowconfigure(0, weight=1)
        self.vrsta_zaposlenja_frame.columnconfigure(0, weight=1)
        self.vrste_zaposlenja = self.lista_zaposlenja()
        self.vrste_zaposlenja_combo = ttk.Combobox(self.vrsta_zaposlenja_frame, values=list(self.vrste_zaposlenja.keys()), justify='center',
                                              state='readonly', font=vrsta_slova)
        self.vrste_zaposlenja_combo.grid(row=0, column=0, sticky="nsew")
        self.vrste_zaposlenja_combo.bind("<Button-1>", lambda event: self.ukloni_border(event, self.vrsta_zaposlenja_frame))
        self.vrste_zaposlenja_combo.bind("<<ComboboxSelected>>", self.otvori_polje_datum)

        self.datum_odredjeno = DateEntry(self.prozor_unos_radnika, selectmode='day', locale='sr_RS',
                                           date_pattern='dd.MM.yyyy', font='5', state="readonly")
        self.datum_odredjeno.grid(row=4, column=2, sticky='ew')
        self.datum_odredjeno.grid_remove()
        self.datum_odredjeno._calendar.unbind("<FocusOut>")
        self.datum_odredjeno._calendar.bind("<FocusOut>", self.prevent_close)

        self.ucitaj_radna_mesta = self.lista_radnih_mesta()

        self.radno_mesto_label = Label(self.prozor_unos_radnika, text="Radno mesto:", font=vrsta_slova)
        self.radno_mesto_label.grid(row=5, column=0, padx=10, sticky="e")

        self.radno_mesto_frame = Frame(self.prozor_unos_radnika)
        self.radno_mesto_frame.grid(row=5, column=1, padx=10, sticky="ew")
        self.radno_mesto_frame.rowconfigure(0, weight=1)
        self.radno_mesto_frame.columnconfigure(0, weight=1)
        self.radno_mesto_combo = ttk.Combobox(self.radno_mesto_frame, values=list(self.ucitaj_radna_mesta.keys()), justify='center', state='readonly', font=vrsta_slova, style="TCombobox")
        self.radno_mesto_combo.grid(row=0, column=0, sticky="ew")
        self.radno_mesto_combo.bind("<Button-1>",
                                         lambda event: self.ukloni_border(event, self.radno_mesto_frame))
        #self.radno_mesto_combo.bind("<<ComboboxSelected>>", self.get_id_radno_mesto)

        self.zvanje_label = Label(self.prozor_unos_radnika, text="Zvanje:", font=vrsta_slova)
        self.zvanje_label.grid(row=6, column=0, padx=10, sticky="e")

        self.zvanja_frame = Frame(self.prozor_unos_radnika)
        self.zvanja_frame.grid(row=6, column=1, padx=10, sticky="ew")
        self.zvanja_frame.rowconfigure(0, weight=1)
        self.zvanja_frame.columnconfigure(0, weight=1)
        self.ucitaj_zvanja = self.lista_zvanja()
        self.zvanje_combo = ttk.Combobox(self.zvanja_frame, values=list(self.ucitaj_zvanja.keys()), justify='center', state='readonly', font=vrsta_slova, style="TCombobox")
        self.zvanje_combo.grid(row=0, column=0, sticky="ew")
        self.zvanje_combo.bind("<Button-1>",
                                         lambda event: self.ukloni_border(event, self.zvanja_frame))
        #self.zvanje_combo.bind("<<ComboboxSelected>>", self.get_id_zvanje)

        self.platna_grupa_label = Label(self.prozor_unos_radnika, text="Platna grupa:", font=vrsta_slova)
        self.platna_grupa_label.grid(row=7, column=0, padx=10, sticky="e")

        self.platna_grupa_entry = Entry(self.prozor_unos_radnika, font=vrsta_slova)
        self.platna_grupa_entry.grid(row=7, column=1, padx=10, sticky="ew")

        self.platni_razred_label = Label(self.prozor_unos_radnika, text="Platni razred:", font=vrsta_slova)
        self.platni_razred_label.grid(row=8, column=0, padx=10, sticky="e")

        self.platni_razred_entry = Entry(self.prozor_unos_radnika, font=vrsta_slova)
        self.platni_razred_entry.grid(row=8, column=1, padx=10, sticky="ew")

        self.koeficijent_label = Label(self.prozor_unos_radnika, text="Koeficijent:", font=vrsta_slova)
        self.koeficijent_label.grid(row=9, column=0, padx=10, sticky="e")

        self.koeficijent_entry = Entry(self.prozor_unos_radnika, font=vrsta_slova)
        self.koeficijent_entry.grid(row=9, column=1, padx=10, sticky="ew")
        self.koeficijent_entry.bind("<Button-1>",
                                         lambda event: self.ukloni_border(event, self.koeficijent_entry))

        self.pol_label = Label(self.prozor_unos_radnika, text="Pol:", font=vrsta_slova)
        self.pol_label.grid(row=10, column=0, padx=10, sticky="e")

        self.pol_frame = Frame(self.prozor_unos_radnika)
        self.pol_frame.grid(row=10, column=1, padx=10, sticky="ew")
        self.pol_frame.rowconfigure(0, weight=1)
        self.pol_frame.columnconfigure(0, weight=1)
        pol = ["Muški", "Ženski"]
        self.pol_combo = ttk.Combobox(self.pol_frame, values=pol, justify='center',
                                              state='readonly', font=vrsta_slova, style="TCombobox")
        self.pol_combo.grid(row=0, column=0, sticky="ew")
        self.pol_combo.bind("<Button-1>", lambda event: self.ukloni_border(event, self.pol_frame))

        self.dugme_sacuvaj = Button(self.prozor_unos_radnika, text="Unesi zaposlenog", font=vrsta_slova, bg="#1f4e79", fg="#fff", command=self.sacuvaj_podatke)
        self.dugme_sacuvaj.grid(row=11, column=1, padx=10, sticky="ew")
