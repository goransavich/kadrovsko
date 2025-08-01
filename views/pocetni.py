from tkinter import Frame
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from models.zaposlenjamodel import ZaposlenjaModel
from models.zvanjamodel import ZvanjaModel
from models.zaposlenimodel import ZaposleniModel


class Pocetni:
    def skloni_frame(self):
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

    def __init__(self, master):
        self.master = master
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

        ax_treci.pie(values_treci, labels=labels_treci, autopct=lambda pct: func_treci(pct, values_treci), colors=colors_3)
        ax_treci.set_title("Zaposleni prema polu (" + str(sum(values_treci)) + ")")
        # Integracija sa Tkinterom
        # Integracija matplotlib figure sa Tkinterom pomoću grid-a
        canvas_treci = FigureCanvasTkAgg(fig_treci, master=self.treci_grafikon)
        canvas_treci.draw()
        canvas_treci.get_tk_widget().grid(row=0, column=0, sticky="nsew")  # Postavljanje grafikona u grid
