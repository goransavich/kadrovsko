from tkinter import Frame, Button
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

class Dugmad:
    def pronadji_poslednjeg_zaposlenog(self):
        zaposleni = ZaposleniModel()
        rezultat = zaposleni.pronadji_poslednji()
        return rezultat[0][0]
    def otvori_pocetni(self):
        poslednji_zaposleni = self.pronadji_poslednjeg_zaposlenog()
        pregled = Pregled(self.master, poslednji_zaposleni)
        pregled.skloni_frame()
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

    def __init__(self, master):
        self.master = master
        self.dugmad_frame = Frame(self.master, bg="red")
        self.dugmad_frame.grid(row=0, column=0, padx=10, pady=1, sticky="nsew")
        self.dugmad_frame.rowconfigure(0, weight=1)
        self.dugmad_frame.columnconfigure(0, weight=1)
        self.dugmad_frame.columnconfigure(1, weight=1)
        self.dugmad_frame.columnconfigure(2, weight=1)
        self.dugmad_frame.columnconfigure(3, weight=1)
        self.dugmad_frame.columnconfigure(4, weight=1)

        self.radna_mesta = Button(self.dugmad_frame, text="Početna", font=("Arial", 12, ""), bg="#0099cc", fg="#fff", command=self.otvori_pocetni)
        self.radna_mesta.grid(row=0, column=0, sticky="nsew")
        self.vrste = Button(self.dugmad_frame, text="Radna mesta", font=("Arial", 12, ""), bg="#0099cc", fg="#fff", command=self.prozor_radna_mesta)
        self.vrste.grid(row=0, column=1, sticky="nsew")
        self.grupe = Button(self.dugmad_frame, text="Zvanja", font=("Arial", 12, ""), bg="#0099cc", fg="#fff", command=self.prozor_zvanja)
        self.grupe.grid(row=0, column=2, sticky="nsew")
        self.razredi = Button(self.dugmad_frame, text="Vrste zaposlenja", font=("Arial", 12, ""), bg="#0099cc", fg="#fff", command=self.prozor_zaposlenja)
        self.razredi.grid(row=0, column=3, sticky="nsew")
        self.sistem = Button(self.dugmad_frame, text="Dodaj zaposlenog", font=("Arial", 12, ""), bg="#1f4e79", fg="#fff", command=self.dodaj_zaposlenog)
        self.sistem.grid(row=0, column=4, sticky="nsew")