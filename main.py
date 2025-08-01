from views.mainwindow import MainWindow
from views.dugmad import Dugmad
from views.pretraga import Pretraga
from views.pocetni import Pocetni
from tkinter import *

root = Tk()
# root.columnconfigure(0, weight=1)
# root.rowconfigure(2, weight=4)
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
root.rowconfigure(1, weight=1)
root.rowconfigure(2, weight=32)
# Definisan glavni prozor
main_window = MainWindow(root)

# Prvi frame naslov aplikacije
Dugmad(root)

# Drugi frame dugmad za unos podataka
Pretraga(root)

# Treci frame - glavni pregled - Ovde ide kada se otvori program: Statistika, a kada se izabere radnik iz comboboxa ide pregled podataka za tog radnika
Pocetni(root)

# Pregled(root)

root.mainloop()
