
class DimenzijeProzora:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height

    # PROZORI DUGMAD
    def odredi_sirinu_prozori_dugmad(self):
        sirina = self.screen_width * 25/100
        return self.screen_width - int(sirina)

    # Visina prozora
    def odredi_visinu_prozori_dugmad(self):
        visina = self.screen_width * 25 / 100
        return self.screen_height - int(visina)

    # PROZOR UNOS NOVOG ZAPOSLENOG
    def odredi_sirinu_prozori_zaposleni(self):
        sirina = self.screen_width * 60/100
        return self.screen_width - int(sirina)

    # Visina prozora
    def odredi_visinu_prozori_zaposleni(self):
        visina = self.screen_width * 10 / 100
        return self.screen_height - int(visina)

    # PROZOR UNOS RADNOG STAZA
    def odredi_sirinu_prozor_radni_staz(self):
        sirina = self.screen_width * 40 / 100
        return self.screen_width - int(sirina)

    # Visina prozora
    def odredi_visinu_prozor_radni_staz(self):
        visina = self.screen_width * 25 / 100
        return self.screen_height - int(visina)

    # PROZOR OBRACUN RADNOG STAZA NA ODREDJENI DATUM
    def odredi_sirinu_prozor_radni_staz_datum(self):
        sirina = self.screen_width * 60 / 100
        return self.screen_width - int(sirina)

    # Visina prozora
    def odredi_visinu_prozor_radni_staz_datum(self):
        visina = self.screen_width * 40 / 100
        return self.screen_height - int(visina)
