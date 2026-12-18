"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from magicien import Magicien
from archer import Archer 
from monstre import Monstre, creer_monstre 
from jeu import combat
from jeu import combat, entrer_case
from labyrinthe import Labyrinthe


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
print("avec Robin")
robin = Archer("Robin", 40, 1.0, 2)        # dextérité 1 : il touche toujours
if robin.attaquer() != 10:
    print("KO")
if robin.get_fleches() != 1:
    print("KO")
robin.attaquer()                            # il n'a plus de flèche
if robin.attaquer() != 2:                   # coup de dague
    print("KO")
if str(robin) != "Robin (40/40 PV) [0 flèches]":
    print("KO")
    
print("avec Monstre")
gobelin = creer_monstre("G")
if gobelin.get_degats_max() != 4:
    print("KO")



conan2 = Guerrier("Conan", 40, 6)
if combat(conan2, creer_monstre("G")) != True:
    print("KO")
if not 38 <= conan2.get_pv() <= 40:   # le gobelin riposte une seule fois, 0 à 2 PV perdus
    print("KO")
faible = Guerrier("Faible", 1, 1)
if combat(faible, creer_monstre("D")) != False:   # le dragon tue un héros à 1 PV
    print("KO")



for _ in range(50):
    degats = gobelin.attaquer()
    if degats < 1 or degats > 4:
        print("KO")
        
squelette = creer_monstre("K") 
if squelette.get_degats_max() !=6:
    print("KO")
for _ in range(50):
    degats = squelette.attaquer()
    if degats < 2 or degats > 6:
        print("KO")
        
        
dragon = creer_monstre("D")        
if dragon.get_degats_max() != 9:
    print("KO")
for _ in range(50):
    degats = dragon.attaquer()
    if degats < 4 or degats > 9:
        print("KO")
print("avec le labyrinthe de test")
laby = Labyrinthe("niveaux/test.txt")
if laby.get_depart() != (1, 1):
    print("KO : le départ doit être (1, 1)")
if laby.get_case(1, 1) != ".":
    print("KO : le H doit être remplacé par un couloir")
if laby.get_case(1, 3) != "G" or laby.get_case(2, 2) != "P" or laby.get_case(2, 4) != "D":
    print("KO : G, P ou D mal placés")
if laby.get_case(3, 6) != "S":
    print("KO : la sortie doit être en (3, 6)")
if laby.get_case(-1, 0) != "#" or laby.get_case(0, 100) != "#" or laby.get_case(100, 0) != "#":
    print("KO : hors de la grille, c'est un mur")
laby.vider_case(1, 3)
if laby.get_case(1, 3) != ".":
    print("KO : vider_case ne marche pas")
laby.vider_case(0, 0)                  # ne doit pas planter
laby.vider_case(100, 100)              # ne doit pas planter non plus    
        
print("avec voisins")
laby2 = Labyrinthe("niveaux/test.txt")
if sorted(laby2.voisins((1, 1))) != [(1, 2), (2, 1)]:   # est et sud seulement
    print("KO : voisins du départ")
if laby2.voisins((0, 0)) != []:                         # coin entouré de murs
    print("KO : voisins d'un coin")  

print("avec Noeud")
from noeud import Noeud
racine = Noeud((1, 1))
fils = Noeud((1, 2), racine)
racine.ajouter_enfant(fils)
petit_fils = Noeud((1, 3), fils)
fils.ajouter_enfant(petit_fils)
if racine.profondeur() != 0 or petit_fils.profondeur() != 2:
    print("KO : profondeur")
if petit_fils.get_parent() is not fils or racine.get_parent() is not None:
    print("KO : parent")
if racine.get_enfants() != [fils]:
    print("KO : enfants")
# Jalon 2 : enlever les # devant  les lignes suivantes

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
