"""Petits utilitaires pygame partagés par Root."""

import random

import pygame


def borner_vecteur_dans_zone(vecteur, zone, marge=(0, 0)):
    """Borne un vecteur dans une zone, éventuellement agrandie par axe."""
    if isinstance(marge, (int, float)):
        marge = (marge, marge)
    marge_x, marge_y = marge
    vecteur.x = max(zone.left - marge_x, min(zone.right + marge_x, vecteur.x))
    vecteur.y = max(zone.top - marge_y, min(zone.bottom + marge_y, vecteur.y))
    return vecteur


def point_aleatoire_dans_zone(zone, marge=0):
    """Renvoie un point aléatoire dans une zone réduite par axe."""
    if isinstance(marge, (int, float)):
        marge = (marge, marge)
    marge_x, marge_y = marge
    return pygame.Vector2(
        random.uniform(zone.left + marge_x, zone.right - marge_x),
        random.uniform(zone.top + marge_y, zone.bottom - marge_y),
    )


def redimensionner_surface(surface, facteur, facteur_y=None):
    """Redimensionne une surface en conservant sa couleur clé."""
    if facteur_y is None:
        facteur_y = facteur
    taille = (
        max(1, int(surface.get_width() * facteur)),
        max(1, int(surface.get_height() * facteur_y)),
    )
    couleur_cle = surface.get_colorkey()
    resultat = pygame.transform.scale(surface, taille)
    if couleur_cle is not None:
        resultat.set_colorkey(couleur_cle)
    return resultat
