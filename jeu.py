"""Les règles du jeu, communes au joueur humain (jalon 1) et à l'agent (jalon 2)."""
import time

from personnage import Personnage
from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, MUR, POTION


def combat(heros: Personnage, monstre: Personnage) -> bool:
    """Combat automatique au tour par tour : le héros frappe, puis le monstre riposte
    s'il est encore vivant, jusqu'à ce que l'un des deux meure. On affiche chaque coup.
    Retourne True si le héros a gagné.
    Pour un Guerrier, affichez le calcul de l'armure, par exemple :
        Gobelin inflige 3 dégâts - 2 bloqués par l'armure = 1 PV perdus -> Conan (39/40 PV)
    (isinstance(heros, Guerrier) dit si le héros est un Guerrier ; get_armure() donne son armure)."""
    print(f"*** {heros} affronte {monstre} ! ***")
    while heros.est_vivant() and monstre.est_vivant():
        degats = heros.attaquer() monstre.subir_degats(degats)
        def combat(heros: Personnage, monstre: Personnage) -> bool:
    print(f"*** {heros} affronte {monstre} ! ***")      # déjà écrit
    while heros.est_vivant() and monstre.est_vivant():
        # ---- 1. le héros frappe ----
        degats = heros.attaquer()
        monstre.subir_degats(degats)
        texte = f"  {heros.get_nom()} inflige {degats} dégâts -> {monstre}"
        if not monstre.est_vivant():
            texte = texte + " mort !"
        print(texte)

        # ---- 2. le monstre riposte, seulement s'il est encore vivant ----
        if monstre.est_vivant():
            degats = monstre.attaquer()
            if isinstance(heros, Guerrier):
                bloques = min(degats, heros.get_armure())
                perdus =    degats - bloques                 # dégâts - points bloqués
                heros.subir_degats(degats)
                texte = (f"  {monstre.get_nom()} inflige {degats} dégâts - {bloques} bloqués "
                         f"par l'armure = {perdus} PV perdus -> {heros}")
            else:
                heros.subir_degats(degats)
                texte = f"  {monstre.get_nom()} inflige {degats} dégâts -> {heros}"
            if not heros.est_vivant():
                texte = texte + " mort !"
            print(texte)
    return heros.est_vivant()


def entrer_case(heros: Personnage, labyrinthe: Labyrinthe, position: tuple[int, int]) -> bool:
    """Le héros veut entrer dans la case `position`. Applique les règles et retourne True
    s'il est entré dans la case :
    - mur : afficher « Aïe, un mur ! », il n'entre pas ;
    - monstre (symbole dans BESTIAIRE => créer le montre) : combat ; s'il gagne, la case est vidée et il entre ;
    - potion : il la boit, la case est vidée, il entre ;
    - sinon (couloir, sortie) : il entre."""
    l, c = position
    case = labyrinthe.get_case(l, c)
    def entrer_case(heros, labyrinthe, position) -> bool:
    l, c = position                                  # déjà écrit
    case = labyrinthe.get_case(l, c)                 # déjà écrit

    if case == MUR:                                  # un mur
        print("Aïe, un mur !")
        return False

    if case in BESTIAIRE:                            # un monstre : G, K ou D
        monstre = creer_monstre()
        if combat(heros, monstre):
            labyrinthe.vider_case(l, c)          # le monstre vaincu disparaît
            return True
        return False                                 # le héros est mort : il n'entre pas

    if case == POTION:                                  # une potion
        print("Vous buvez une potion !")
        heros.boire_potion()
        labyrinthe.vider_case(l, c)
        return True

    return True                                      # couloir ou sortie
