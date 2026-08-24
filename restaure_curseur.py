"""Secours : restaure les curseurs Windows par défaut.

À lancer si Root a planté en laissant le curseur mangé :  py restaure_curseur.py
(Équivalent : Paramètres > Bluetooth et appareils > Souris > Paramètres souris supplémentaires.)
"""

import wincursor as wc

wc.restaurer_curseurs()
print("Curseurs Windows restaurés.")
