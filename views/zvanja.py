from tkinter import ttk, Label, Frame, Button, LabelFrame, Entry, Canvas, Toplevel
from views.prozori import DimenzijeProzora
import tkinter as tk


class ZvanjaView:
    def __init__(self, master):
        self.master = master
        self.prozor_zvanja = None
        self.list_sva_zvanja = None
        self.canvas_zvanja = None
        self.my_tree_sva_zvanja = None
        self.style = None
        self.treeZvanjaScroll = None
        self.entry_polja_zvanja = None
        self.oznaka_label_zvanje = None
        self.oznaka_entry_zvanja = None
        self.polje_dugmad_zvanja = None
        self.dugme_dodaj_zvanje = None
        self.dugme_izmeni_zvanje = None
        self.dugme_obrisi_zvanje = None
        self.dugme_izaberi_zvanje = None

    # Prelazak fokusa na sledeci entry
    @staticmethod
    def focus_next_window(event):
        event.widget.tk_focusNext().focus()

    def pokreni(self, controller):
        self.prozor_zvanja = Toplevel(self.master)
        self.prozor_zvanja.grab_set()
        self.prozor_zvanja.title("Pregled i unos zvanja")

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
        self.prozor_zvanja.geometry("{}x{}+{}+{}".format(window_width, window_height, x_cordinate, y_cordinate))
        self.prozor_zvanja.resizable(False, False)
        self.prozor_zvanja.columnconfigure(0, weight=1)
        self.prozor_zvanja.rowconfigure(0, weight=4)
        self.prozor_zvanja.rowconfigure(1, weight=2)
        self.prozor_zvanja.rowconfigure(2, weight=2)

        # Prvi frame za spisak svih vrsta naloga - tabela
        self.list_sva_zvanja = Frame(self.prozor_zvanja)
        self.list_sva_zvanja.grid(row=0, column=0, padx=10, pady=10, sticky='nsew')
        self.list_sva_zvanja.columnconfigure(0, weight=1)
        self.list_sva_zvanja.rowconfigure(0, weight=1)

        # Definisanje Canvasa zbog stavljanja Scroll bara - ne moze scroll bar u labelframe vec samo u canvas
        self.canvas_zvanja = Canvas(self.list_sva_zvanja)
        self.canvas_zvanja.grid(row=0, column=0, sticky='nsew')
        self.canvas_zvanja.columnconfigure(0, weight=1)
        self.canvas_zvanja.rowconfigure(0, weight=1)
        # Definisanje tabele sa proknjizenim nalozima
        self.style = ttk.Style()
        self.style.theme_use('default')
        self.style.configure("Treeview", background="#d3d3d3", foreground="black", rowheight=25,
                             fieldbackground="d3d3d3")
        # Boja selektrovanog reda
        self.style.map('Treeview', background=[('selected', '#347083')])

        # Kreiranje canvasa za tabelu jer ne moze scroll bar da ide na Frame ili LabelFrame
        self.my_tree_sva_zvanja = ttk.Treeview(self.canvas_zvanja)
        self.my_tree_sva_zvanja.grid(row=0, column=0, padx=5, pady=5, sticky='nsew')
        self.my_tree_sva_zvanja['columns'] = "Naziv"
        self.my_tree_sva_zvanja.column("#0", width=0, stretch=False)
        self.my_tree_sva_zvanja.column("Naziv", anchor=tk.CENTER, width=100)

        # Kreiranje vertikalnog scroll bara za tabelu
        self.treeZvanjaScroll = ttk.Scrollbar(self.canvas_zvanja)
        self.treeZvanjaScroll.grid(row=0, column=1, sticky='ns')
        self.treeZvanjaScroll.configure(command=self.my_tree_sva_zvanja.yview)
        self.my_tree_sva_zvanja.configure(yscrollcommand=self.treeZvanjaScroll.set)

        self.my_tree_sva_zvanja.heading("#0", anchor=tk.W, text="")
        self.my_tree_sva_zvanja.heading("Naziv", anchor=tk.CENTER, text="Naziv")

        # Odredjivanje boje u redovima tabele - bela i plava, parni i neparni red
        self.my_tree_sva_zvanja.tag_configure('oddrow', background="white")
        self.my_tree_sva_zvanja.tag_configure('evenrow', background="lightblue")

        # Prikaz svih vrsta naloga u tabeli
        controller.list_sva_zvanja()

        # Drugi frame za entry polje
        self.entry_polja_zvanja = LabelFrame(self.prozor_zvanja, text="Unos")
        self.entry_polja_zvanja.grid(row=1, column=0, padx=10, pady=10, sticky='nsew')
        self.entry_polja_zvanja.columnconfigure(0, weight=1)
        self.entry_polja_zvanja.columnconfigure(1, weight=10)
        self.entry_polja_zvanja.rowconfigure(0, weight=1)

        # Label i polje za unos oznake stope
        self.oznaka_label_zvanje = Label(self.entry_polja_zvanja, text="Naziv zvanja:")
        self.oznaka_label_zvanje.grid(row=0, column=0, padx=10, pady=10, sticky='w')

        self.oznaka_entry_zvanja = Entry(self.entry_polja_zvanja)
        self.oznaka_entry_zvanja.grid(row=0, column=1, padx=10, pady=10, sticky='ew')
        self.oznaka_entry_zvanja.bind("<Return>", self.focus_next_window)
        #self.oznaka_entry_mesto.bind("<KeyRelease>", controller.proveri_jezik_oznaka, add="+")

        # Treci frame za dugmad Dodaj, Izmeni, Obrisi i Izaberi
        self.polje_dugmad_zvanja = LabelFrame(self.prozor_zvanja, text="Komande", bg="lightblue")
        self.polje_dugmad_zvanja.grid(row=2, column=0, padx=10, pady=10, sticky='nsew')
        self.polje_dugmad_zvanja.rowconfigure(0, weight=1)
        self.polje_dugmad_zvanja.columnconfigure(0, weight=1)
        self.polje_dugmad_zvanja.columnconfigure(1, weight=1)
        self.polje_dugmad_zvanja.columnconfigure(2, weight=1)
        self.polje_dugmad_zvanja.columnconfigure(3, weight=1)

        self.dugme_dodaj_zvanje = Button(self.polje_dugmad_zvanja, text="Dodaj novo zvanje",  bg='#40A2D8', fg='white', command=controller.unos_zvanje)
        self.dugme_dodaj_zvanje.grid(row=0, column=0, padx=10, pady=10, sticky='ew')
        # self.dugme_dodaj_nalog.bind("<Return>", self.__proveri_jezik, add='+')
        # self.dugme_dodaj_nalog.bind("<ButtonRelease>", self.__proveri_jezik, add='+')

        self.dugme_izmeni_zvanje = Button(self.polje_dugmad_zvanja, text="Izmeni naziv zvanja",  bg="#265073", fg="white", command=controller.izmeni_zvanje)
        self.dugme_izmeni_zvanje.grid(row=0, column=1, padx=10, pady=10, sticky='ew')
        # self.dugme_izmeni_nalog.bind("<Return>", self.__proveri_jezik, add='+')
        # self.dugme_izmeni_nalog.bind("<ButtonRelease-1>", self.__proveri_jezik, add='+')

        self.dugme_obrisi_zvanje = Button(self.polje_dugmad_zvanja, text="Obriši zvanje",  bg="#FF6868", fg="white", command=controller.obrisi_zvanje)
        self.dugme_obrisi_zvanje.grid(row=0, column=2, padx=10, pady=10, sticky='ew')

        self.dugme_izaberi_zvanje = Button(self.polje_dugmad_zvanja, text="Očisti polja za unos", command=controller.ocisti_polja)
        self.dugme_izaberi_zvanje.grid(row=0, column=3, padx=10, pady=10, sticky='ew')

        # Selektovanje reda iz tabele klikom na slog
        self.my_tree_sva_zvanja.bind("<ButtonRelease-1>", controller.izaberi_red_zvanje)
