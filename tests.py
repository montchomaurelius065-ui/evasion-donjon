"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from magicien import Magicien
from archer import Archer 
from monstre import Monstre 


print("avec Conan")
conan = Guerrier("Conan", 40, 6)
conan.subir_degats(5)
if conan.get_pv() != 37 :       # l'armure a absorbé 2 dégâts
    print("KO")
conan.subir_degats(1)
if conan.get_pv() != 37 :       # l'armure a tout absorbé 
    print("KO")
conan.subir_degats(100)
if conan.get_pv() != 0 :        # pas de PV négatifs
    print("KO")
if conan.attaquer() != 6 :
    print("KO")

print("avec Merlin")
merlin = Magicien("Merlin", 30, 12)
if merlin.attaquer() != 12: # mana 12>-7
    print("KO")
if merlin.attaquer() !=12:# mana 7>-2
    print("KO") 
if merlin.attaquer() != 2:  # mana 7>-2  plus assez de mana : coup de bâton
    print("KO")
merlin.boire_potion()
if merlin.get_mana() != 12:
    print("KO")

# À COMPLÉTER : des tests pour Archer, Monstre, Labyrinthe...
# ...
print("avec Amane")
amane = Archer("Amane", 40, 0.85 , 15 )
if amane.attaquer() != 15:
    print("KO")
if amane.attaquer() != 2: # sans flèches
    print("KO") 
if amane.get_fleches() != 15:
    print("KO") 
    
print("avec Gobelin")
gobelin = Monstre("Gobelin",10 ,1 ,4 )
if 0 < gobelin.attaquer() >= 4:
    print("K0")

from jeu import combat
from monstre import creer_monstre
conan2 = Guerrier("Conan", 40, 6)
if combat(conan2, creer_monstre("G")) != True:
    print("KO")
if not 38 <= conan2.get_pv() <= 40:   # le gobelin riposte une seule fois, 0 à 2 PV perdus
    print("KO")
faible = Guerrier("Faible", 1, 1)
if combat(faible, creer_monstre("D")) != False:   # le dragon tue un héros à 1 PV
    print("KO")

# Jalon 2 : enlever les # devant les lignes suivantes
# print("Jalon 2")
# from labyrinthe import Labyrinthe
# from agent import Agent
# agent = Agent(Guerrier("Agent", 40, 6), Labyrinthe("niveaux/niveau2.txt"))
# if agent.pertes_au_pire("D") != 35:
#     print("KO")
# sortie = agent.chercher_sortie(agent.construire_arbre())
# if sortie is None or sortie.profondeur() != 20:   # la sortie est à 20 pas de la racine
#     print("KO")
# if len(agent.plus_court_chemin()) - 1 != 20:      # 20 pas
#     print("KO")

print("Fin des tests. Se sont-ils tous bien passés ???")
