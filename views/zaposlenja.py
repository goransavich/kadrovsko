from tkinter import ttk, Label, Frame, Button, LabelFrame, Entry, Canvas, Toplevel
from views.prozori import DimenzijeProzora
import tkinter as tk


class ZaposlenjaView:
    def __init__(self, master):
        self.master = master
        self.prozor_zaposlenja = None
        self.list_sva_zaposlenja = None
        self.canvas_zaposlenja = None
        self.my_tree_sva_zaposlenja = None
        self.style = None
        self.treeZaposlenjaScroll = None
        self.entry_polja_zaposlenja = None
        self.oznaka_label_zaposlenja = None
        self.oznaka_entry_zaposlenja = None
        self.polje_dugmad_zaposlenja = None
        self.dugme_dodaj_zaposlenje = None
        self.dugme_izmeni_zaposlenje = None
        self.dugme_obrisi_zaposlenje = None
        self.dugme_izaberi_zaposlenje = None

    # Prelazak fokusa na sledeci entry
    @staticmethod
    def focus_next_window(event):
        event.widget.tk_focusNext().focus()

    def pokreni(self, controller):
        self.prozor_zaposlenja = Toplevel(self.master)
        self.prozor_zaposlenja.grab_set()
        self.prozor_zaposlenja.title("Pregled i unos vrsta zaposlenja")

        screen_width = self.master.winfo_screenwidth()
        screen_height = self.master.winfo_screenheight()
        dimenzije = DimenzijeProzora(screen_width, screen_height)
        window_width = dimenzije.odredi_sirinu_prozori_dugmad()
        window_height = dimenzije.odredi_visinu_prozori_dugmad()
        x_cordinate = int((screen_width / 2) - (window_width / 2))
        if self.master.winfo_screenheight() < 800:
            y_cordinate = 0
        else:
            y_cordinate = int((screen_height / 2) - (window_height / 2))
        self.prozor_zaposlenja.geometry("{}x{}+{}+{}".format(window_width, window_height, x_cordinate, y_cordinate))
        self.prozor_zaposlenja.resizable(False, False)
        self.prozor_zaposlenja.columnconfigure(0, weight=1)
        self.prozor_zaposlenja.rowconfigure(0, weight=4)
        self.prozor_zaposlenja.rowconfigure(1, weight=2)
        self.prozor_zaposlenja.rowconfigure(2, weight=2)

        # Prvi frame za spisak svih vrsta naloga - tabela
        self.list_sva_zaposlenja = Frame(self.prozor_zaposlenja)
        self.list_sva_zaposlenja.grid(row=0, column=0, padx=10, pady=10, sticky='nsew')
        self.list_sva_zaposlenja.columnconfigure(0, weight=1)
        self.list_sva_zaposlenja.rowconfigure(0, weight=1)

        # Definisanje Canvasa zbog stavljanja Scroll bara - ne moze scroll bar u labelframe vec samo u canvas
        self.canvas_zaposlenja = Canvas(self.list_sva_zaposlenja)
        self.canvas_zaposlenja.grid(row=0, column=0, sticky='nsew')
        self.canvas_zaposlenja.columnconfigure(0, weight=1)
        self.canvas_zaposlenja.rowconfigure(0, weight=1)
        # Definisanje tabele sa proknjizenim nalozima
        self.style = ttk.Style()
        self.style.theme_use('default')
        self.style.configure("Treeview", background="#d3d3d3", foreground="black", rowheight=25,
                             fieldbackground="d3d3d3")
        # Boja selektrovanog reda
        self.style.map('Treeview', background=[('selected', '#347083')])

        # Kreiranje canvasa za tabelu jer ne moze scroll bar da ide na Frame ili LabelFrame
        self.my_tree_sva_zaposlenja = ttk.Treeview(self.canvas_zaposlenja)
        self.my_tree_sva_zaposlenja.grid(row=0, column=0, padx=5, pady=5, sticky='nsew')
        self.my_tree_sva_zaposlenja['columns'] = "Naziv"
        self.my_tree_sva_zaposlenja.column("#0", width=0, stretch=False)
        self.my_tree_sva_zaposlenja.column("Naziv", anchor=tk.CENTER, width=100)

        # Kreiranje vertikalnog scroll bara za tabelu
        self.treeZaposlenjaScroll = ttk.Scrollbar(self.canvas_zaposlenja)
        self.treeZaposlenjaScroll.grid(row=0, column=1, sticky='ns')
        self.treeZaposlenjaScroll.configure(command=self.my_tree_sva_zaposlenja.yview)
        self.my_tree_sva_zaposlenja.configure(yscrollcommand=self.treeZaposlenjaScroll.set)

        self.my_tree_sva_zaposlenja.heading("#0", anchor=tk.W, text="")
        self.my_tree_sva_zaposlenja.heading("Naziv", anchor=tk.CENTER, text="Naziv")

        # Odredjivanje boje u redovima tabele - bela i plava, parni i neparni red
        self.my_tree_sva_zaposlenja.tag_configure('oddrow', background="white")
        self.my_tree_sva_zaposlenja.tag_configure('evenrow', background="lightblue")

        # Prikaz svih vrsta naloga u tabeli
        controller.list_sva_zaposlenja()

        # Drugi frame za entry polje
        self.entry_polja_zaposlenja = LabelFrame(self.prozor_zaposlenja, text="Unos")
        self.entry_polja_zaposlenja.grid(row=1, column=0, padx=10, pady=10, sticky='nsew')
        self.entry_polja_zaposlenja.columnconfigure(0, weight=1)
        self.entry_polja_zaposlenja.columnconfigure(1, weight=10)
        self.entry_polja_zaposlenja.rowconfigure(0, weight=1)

        # Label i polje za unos oznake stope
        self.oznaka_label_zaposlenja = Label(self.entry_polja_zaposlenja, text="Naziv vrste zaposlenja:")
        self.oznaka_label_zaposlenja.grid(row=0, column=0, padx=10, pady=10, sticky='w')

        self.oznaka_entry_zaposlenja = Entry(self.entry_polja_zaposlenja)
        self.oznaka_entry_zaposlenja.grid(row=0, column=1, padx=10, pady=10, sticky='ew')
        self.oznaka_entry_zaposlenja.bind("<Return>", self.focus_next_window)
        #self.oznaka_entry_mesto.bind("<KeyRelease>", controller.proveri_jezik_oznaka, add="+")

        # Treci frame za dugmad Dodaj, Izmeni, Obrisi i Izaberi
        self.polje_dugmad_zaposlenja = LabelFrame(self.prozor_zaposlenja, text="Komande", bg="lightblue")
        self.polje_dugmad_zaposlenja.grid(row=2, column=0, padx=10, pady=10, sticky='nsew')
        self.polje_dugmad_zaposlenja.rowconfigure(0, weight=1)
        self.polje_dugmad_zaposlenja.columnconfigure(0, weight=1)
        self.polje_dugmad_zaposlenja.columnconfigure(1, weight=1)
        self.polje_dugmad_zaposlenja.columnconfigure(2, weight=1)
        self.polje_dugmad_zaposlenja.columnconfigure(3, weight=1)

        self.dugme_dodaj_zaposlenje = Button(self.polje_dugmad_zaposlenja, text="Dodaj novu vrstu zaposlenja",  bg='#40A2D8', fg='white', command=controller.unos_zaposlenje)
        self.dugme_dodaj_zaposlenje.grid(row=0, column=0, padx=10, pady=10, sticky='ew')
        # self.dugme_dodaj_nalog.bind("<Return>", self.__proveri_jezik, add='+')
        # self.dugme_dodaj_nalog.bind("<ButtonRelease>", self.__proveri_jezik, add='+')

        self.dugme_izmeni_zaposlenje = Button(self.polje_dugmad_zaposlenja, text="Izmeni naziv zaposlenja",  bg="#265073", fg="white", command=controller.izmeni_zaposlenje)
        self.dugme_izmeni_zaposlenje.grid(row=0, column=1, padx=10, pady=10, sticky='ew')
        # self.dugme_izmeni_nalog.bind("<Return>", self.__proveri_jezik, add='+')
        # self.dugme_izmeni_nalog.bind("<ButtonRelease-1>", self.__proveri_jezik, add='+')

        self.dugme_obrisi_zaposlenje = Button(self.polje_dugmad_zaposlenja, text="Obriši zaposlenje",  bg="#FF6868", fg="white", command=controller.obrisi_zaposlenje)
        self.dugme_obrisi_zaposlenje.grid(row=0, column=2, padx=10, pady=10, sticky='ew')

        self.dugme_izaberi_zaposlenje = Button(self.polje_dugmad_zaposlenja, text="Očisti polja za unos", command=controller.ocisti_polja)
        self.dugme_izaberi_zaposlenje.grid(row=0, column=3, padx=10, pady=10, sticky='ew')

        # Selektovanje reda iz tabele klikom na slog
        self.my_tree_sva_zaposlenja.bind("<ButtonRelease-1>", controller.izaberi_red_zaposlenje)
