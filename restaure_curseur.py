"""Secours : restaure les curseurs Windows par défaut.

À lancer si Root a planté en laissant le curseur mangé :  py restaure_curseur.py
(Équivalent : Paramètres > Bluetooth et appareils > Souris > Paramètres souris supplémentaires.)
"""

import ctypes
import sys
from ctypes import wintypes

SPI_SETCURSORS = 0x0057
user32 = ctypes.WinDLL("user32", use_last_error=True)
user32.SystemParametersInfoW.restype = wintypes.BOOL
user32.SystemParametersInfoW.argtypes = (
    wintypes.UINT, wintypes.UINT, ctypes.c_void_p, wintypes.UINT,
)
if not user32.SystemParametersInfoW(SPI_SETCURSORS, 0, None, 0):
    erreur = ctypes.WinError(ctypes.get_last_error())
    print(
        f"Échec de la restauration des curseurs : {erreur}\n"
        "Utilisez Paramètres Windows > Souris > Paramètres souris supplémentaires "
        "> Pointeurs > OK.",
        file=sys.stderr,
    )
    raise SystemExit(1)
print("Curseurs Windows restaurés.")
