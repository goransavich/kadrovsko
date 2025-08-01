from tkinter import messagebox


class ZaposlenjaController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
    ''' Pokretanje otvaranja prozora za unos i pregled zaposlenja '''
    def start(self):
        self.view.pokreni(self)

    ''' Nakon unosa podataka u bazu ocistiti polja za novi unos '''

    def ocisti_polja(self):
        self.view.oznaka_entry_zaposlenja.delete(0, 'end')

    ''' Prikaz liste svih zaposlenja iz baze '''
    def list_sva_zaposlenja(self):
        # povezivanje na bazu i preuzimanje zaposlenja iz tabele
        rezultat = self.model.read()
        count_zaposlenja = 0
        for record in rezultat:

            if count_zaposlenja % 2 == 0:
                self.view.my_tree_sva_zaposlenja.insert(parent='', index='end', iid=record[0], text='',
                                                   values=(record[1],),
                                                   tags=('evenrow',))
            else:
                self.view.my_tree_sva_zaposlenja.insert(parent='', index='end', iid=record[0], text='',
                                                   values=(record[1],),
                                                   tags=('oddrow',))
            count_zaposlenja += 1

    ''' Unos novog zaposlenja - obrada unetih podataka '''
    def unos_zaposlenje(self):
        naziv_zaposlenja = self.view.oznaka_entry_zaposlenja.get()

        # Provera da li su polja za unos prazna
        if naziv_zaposlenja == '':
            messagebox.showwarning("Greška", "Morate popuniti polje!", parent=self.view.prozor_zaposlenja)
        else:
            self.model.insert_zaposlenje(naziv_zaposlenja)
            # Brisanje entry polja nakon unosa stope
            self.ocisti_polja()
            # Brisanje tabele zbog azuriranja nove stope
            self.view.my_tree_sva_zaposlenja.delete(*self.view.my_tree_sva_zaposlenja.get_children())
            self.view.oznaka_entry_zaposlenja.focus()
            # povezivanje na bazu i prikaz u tabeli
            self.list_sva_zaposlenja()
            #OsnovnaSredstva(self.view.master)

    ''' Selektovanje reda u tabeli '''

    def izaberi_red_zaposlenje(self, e):
        # Prvo isprazniti polja
        self.view.oznaka_entry_zaposlenja.delete(0, 'end')
        # Uzeti identifikator reda
        selected = self.view.my_tree_sva_zaposlenja.focus()
        # Uzamanje vrednosti iz izabranog reda
        # Mora ovaj try exept jer selektuje i header tabele, a onda vraća grešku out of range
        try:
            values_zaposlenja = self.view.my_tree_sva_zaposlenja.item(selected, 'values')
            # Prikaz vrednosti u entry poljima
            self.view.oznaka_entry_zaposlenja.insert(0, values_zaposlenja[0])
        except IndexError:
            pass

    ''' Izmena oznake zvanja '''

    def izmeni_zaposlenje(self):
        # Uzeti identifikator reda
        selected = self.view.my_tree_sva_zaposlenja.focus()
        if selected:
            # x = self.view.my_tree_sva_mesta.selection()[0]
            promenjen_naziv_zaposlenja = self.view.oznaka_entry_zaposlenja.get()
            self.view.my_tree_sva_zaposlenja.item(selected, values=(promenjen_naziv_zaposlenja,), )

            ''' Povezivanje na bazu i update  
                ova provera sa if je ako je sve u redu vraca None
            '''
            if self.model.update_zaposlenje(promenjen_naziv_zaposlenja, selected) is None:
                # Brisanje entry polja nakon azuriranja vrste radnog mesta
                self.ocisti_polja()
                # Brisanje tabele zbog azuriranja radnog mesta
                self.view.my_tree_sva_zaposlenja.delete(*self.view.my_tree_sva_zaposlenja.get_children())
                # povezivanje na bazu i prikaz u tabeli
                self.list_sva_zaposlenja()
            else:
                messagebox.showinfo("Greska", "Hmmmm, nešto nije u redu unosom izmenjenih podataka u bazu!!",
                                    parent=self.view.prozor_zaposlenja)
        else:
            messagebox.showinfo("Greska", "Hmmmm, niste odabrali ni jednu vrstu zaposlenja!!", parent=self.view.prozor_zaposlenja)

    ''' Brisanje zaposlenja '''

    def obrisi_zaposlenje(self):
        # Brisanje iz tabele treeview
        selected = self.view.my_tree_sva_zaposlenja.focus()
        if selected:
            x = self.view.my_tree_sva_zaposlenja.selection()[0]
            if x in ("1", "2", "3"):
                messagebox.showinfo("Greška", "Ne možete obrisati ovu vrstu zaposlenja!", parent=self.view.prozor_zaposlenja)
            else:
                pronadji_zaposlenje = self.model.zaposlenje_postoji_u_radniku(x)
                if pronadji_zaposlenje:
                    messagebox.showinfo("Greška",
                                        "Ovaj vrsti zaposlenja je dodeljen neki radnik, ne možete da je obrišete!",
                                        parent=self.view.prozor_zaposlenja)
                else:
                    try:
                        self.model.delete_zaposlenje(selected)
                        # Brisanje entry polja nakon brisanja konta
                        self.ocisti_polja()
                        # Brisanje tabele zbog azuriranja nove vrste naloga
                        self.view.my_tree_sva_zaposlenja.delete(*self.view.my_tree_sva_zaposlenja.get_children())
                        # povezivanje na bazu i prikaz u tabeli
                        self.list_sva_zaposlenja()
                        # Pop up sa porukom o obrisanom kontu
                        messagebox.showinfo("Obrisano", "Odabrana vrsta zaposlenja je obrisana!", parent=self.view.prozor_zaposlenja)
                        #OsnovnaSredstva(self.view.master)
                    except:
                        messagebox.showinfo("Greska", "Hmmmm, neka greška prilikom povezivanja na bazu podataka!!",
                                            parent=self.view.prozor_zaposlenja)
        else:
            messagebox.showinfo("Greska", "Hmmmm, niste odabrali ni jednu vrstu zaposlenja!!", parent=self.view.prozor_zaposlenja)

