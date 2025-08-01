
class RadniciController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    ''' Pokretanje otvaranja prozora za unos i pregled korisnika '''

    def start(self):
        self.view.pokreni(self)

    def list_svi_zaposleni(self):
        ''' Prikaz liste svih stopa iz baze '''
        self.view.my_tree_svi_zaposleni.delete(*self.view.my_tree_svi_zaposleni.get_children())
        # povezivanje na bazu i preuzimanje stopa iz tabele
        rezultat = [(0, 'Goran Savic'), (1, 'Dragana Musicki')]
        self.view.my_tree_svi_zaposleni.tag_configure('oddrow', background="white")
        self.view.my_tree_svi_zaposleni.tag_configure('evenrow', background="lightblue")
        count_korisnici = 0
        for record in rezultat:

            if count_korisnici % 2 == 0:
                self.view.my_tree_svi_zaposleni.insert(parent='', index='end', iid=record[0], text='',
                                                       values=(record[1],),
                                                       tags=('evenrow',))
            else:
                self.view.my_tree_svi_zaposleni.insert(parent='', index='end', iid=record[0], text='',
                                                       values=(record[1],),
                                                       tags=('oddrow',))
            count_korisnici += 1