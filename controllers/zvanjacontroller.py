from tkinter import messagebox


class ZvanjaController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
    ''' Pokretanje otvaranja prozora za unos i pregled zvanja '''
    def start(self):
        self.view.pokreni(self)

    ''' Nakon unosa podataka u bazu ocistiti polja za novi unos '''

    def ocisti_polja(self):
        self.view.oznaka_entry_zvanja.delete(0, 'end')

    ''' Prikaz liste svih zvanja iz baze '''

    def list_sva_zvanja(self):
        # povezivanje na bazu i preuzimanje zvanja iz tabele
        rezultat = self.model.read()
        count_zvanja = 0
        for record in rezultat:

            if count_zvanja % 2 == 0:
                self.view.my_tree_sva_zvanja.insert(parent='', index='end', iid=record[0], text='',
                                                   values=(record[1],),
                                                   tags=('evenrow',))
            else:
                self.view.my_tree_sva_zvanja.insert(parent='', index='end', iid=record[0], text='',
                                                   values=(record[1],),
                                                   tags=('oddrow',))
            count_zvanja += 1

    ''' Unos novog zvanja - obrada unetih podataka '''

    def unos_zvanje(self):
        naziv_zvanja = self.view.oznaka_entry_zvanja.get()

        # Provera da li su polja za unos prazna
        if naziv_zvanja == '':
            messagebox.showwarning("Greška", "Morate popuniti polje!", parent=self.view.prozor_zvanja)
        else:
            self.model.insert_zvanje(naziv_zvanja)
            # Brisanje entry polja nakon unosa stope
            self.ocisti_polja()
            # Brisanje tabele zbog azuriranja nove stope
            self.view.my_tree_sva_zvanja.delete(*self.view.my_tree_sva_zvanja.get_children())
            self.view.oznaka_entry_zvanja.focus()
            # povezivanje na bazu i prikaz u tabeli
            self.list_sva_zvanja()
            #OsnovnaSredstva(self.view.master)

    ''' Selektovanje reda u tabeli '''

    def izaberi_red_zvanje(self, e):
        # Prvo isprazniti polja
        self.view.oznaka_entry_zvanja.delete(0, 'end')
        # Uzeti identifikator reda
        selected = self.view.my_tree_sva_zvanja.focus()
        # Uzamanje vrednosti iz izabranog reda
        # Mora ovaj try exept jer selektuje i header tabele, a onda vraća grešku out of range
        try:
            values_zvanja = self.view.my_tree_sva_zvanja.item(selected, 'values')
            # Prikaz vrednosti u entry poljima
            self.view.oznaka_entry_zvanja.insert(0, values_zvanja[0])
        except IndexError:
            pass

    ''' Izmena oznake zvanja '''

    def izmeni_zvanje(self):
        # Uzeti identifikator reda
        selected = self.view.my_tree_sva_zvanja.focus()
        if selected:
            # x = self.view.my_tree_sva_mesta.selection()[0]
            promenjen_naziv_zvanja = self.view.oznaka_entry_zvanja.get()
            self.view.my_tree_sva_zvanja.item(selected, values=(promenjen_naziv_zvanja,), )

            ''' Povezivanje na bazu i update  
                ova provera sa if je ako je sve u redu vraca None
            '''
            if self.model.update_zvanje(promenjen_naziv_zvanja, selected) is None:
                # Brisanje entry polja nakon azuriranja vrste radnog mesta
                self.ocisti_polja()
                # Brisanje tabele zbog azuriranja radnog mesta
                self.view.my_tree_sva_zvanja.delete(*self.view.my_tree_sva_zvanja.get_children())
                # povezivanje na bazu i prikaz u tabeli
                self.list_sva_zvanja()
                #OsnovnaSredstva(self.view.master)
            else:
                messagebox.showinfo("Greska", "Hmmmm, nešto nije u redu unosom izmenjenih podataka u bazu!!",
                                    parent=self.view.prozor_zvanja)
        else:
            messagebox.showinfo("Greska", "Hmmmm, niste odabrali ni jedno zvanje!!", parent=self.view.prozor_zvanja)

    ''' Brisanje zvanja '''

    def obrisi_zvanje(self):
        # Brisanje iz tabele treeview
        selected = self.view.my_tree_sva_zvanja.focus()
        if selected:
            x = self.view.my_tree_sva_zvanja.selection()[0]
            pronadji_zvanje = self.model.zvanje_postoji_u_zaposlenom(x)
            if pronadji_zvanje:
                messagebox.showinfo("Greška", "Ova zvanje je dodeljeno nekom zaposlenom, ne možete da ga obrišete!", parent=self.view.prozor_zvanja)
            else:
                # Brisanje iz baze podataka
                try:
                    self.model.delete_zvanje(selected)
                    # Brisanje entry polja nakon brisanja konta
                    self.ocisti_polja()
                    # Brisanje tabele zbog azuriranja nove vrste naloga
                    self.view.my_tree_sva_zvanja.delete(*self.view.my_tree_sva_zvanja.get_children())
                    # povezivanje na bazu i prikaz u tabeli
                    self.list_sva_zvanja()
                    # Pop up sa porukom o obrisanom kontu
                    messagebox.showinfo("Obrisano", "Odabrano zvanje je obrisano!", parent=self.view.prozor_zvanja)
                except:
                    messagebox.showinfo("Greska", "Hmmmm, neka greška prilikom povezivanja na bazu podataka!!", parent=self.view.prozor_zvanja)
        else:
            messagebox.showinfo("Greska", "Hmmmm, niste odabrali ni jedno zvanje!!", parent=self.view.prozor_zvanja)

