"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from magicien import Magicien
from archer import Archer 
from monstre import Monstre, creer_monstre 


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
        
        
    
# Jalon 2 : enlever les # devant  les lignes suivantes
>>>>>>> 737aaf7b3a7fa3c86f7f04e4b3081655ee27ab97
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
