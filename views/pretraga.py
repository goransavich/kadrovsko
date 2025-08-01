from tkinter import Frame, ttk
from views.pregled import Pregled
from views.pocetni import Pocetni
from models.zaposlenimodel import ZaposleniModel


class Pretraga:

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
        pocetni = Pocetni(self.master)
        pocetni.skloni_frame()
        Pregled(self.master, id_zaposlenog)

    def postavi_ime_combobox(self, ime):
        self.pretraga_combo.set(ime)

    def __init__(self, master):
        self.master = master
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

