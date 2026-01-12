"""
Rakenduse käivitusfail.

See fail on programmi sisenemispunkt. Siin luuakse geomeetriliste kujundite GUI-rakendus
ja käivitatakse Tkinteri sündmuste tsükkel.

Faili otsesel importimisel rakendust ei käivitata, rakendus käivitatakse ainult siis, kui see fail
käivitatakse peaprogrammina.
"""
from app.gui import GeometryApp

if __name__ == "__main__":
    app = GeometryApp()
    app.mainloop()