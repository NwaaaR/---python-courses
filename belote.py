## On condidère un jeu de belote avec la variante sans-aout ou chaque carte vaut un certain nombre de points quelle que soit sa couleur (trefle, carreau, coeur, pique)
#Un dictionnaire permet de mettre la correspondance entre chaque carte et son nombre de points : Nombre de points de chaque carte (V=valet, D=dame, R=roi, #d=10, A=as)
# dico_points_sans_atout={"7":0,"8":0,"9":0,"V":2,"D":3,"R":4,"d":10,"A":11}
# Par ailleurs on peut representer le jeu en 32 cartes :
# jeu_cartes=["7","8","9","V","D","R","d","A"]*4
# Créez un programme qui tire huit cartes au hasard sans remise et qui affiche le nombre de points correspondant. Pour cela vous pouvez utiliser la fonction random.sample() qui permet de tirer au hasard dans une liste sans remise, et on argument par mot-clé k=nombre d'éléments à tirer. On veut une sortie du style :
# la main est : ['8', 'A', '7', 'R', 'D', '9', 'd', 'V'].
# 7 --> 0 points
# A--> 11 points
# 8 --> 0 points
# A --> 11 points
# R --> 4 points
# D --> 3 points
# 9 --> 0 points
# d --> 10 points
# Le nombre total de points est de : 39 points

import random
dico_points_sans_atout={"7":0,"8":0,"9":0,"V":2,"D":3,"R":4,"d":10,"A":11}
jeu_cartes=["7","8","9","V","D","R","d","A"]*4
main=random.sample(jeu_cartes,k=8)
print(f"La main est : {main}")
tot_points=0
for carte in main:
    points=dico_points_sans_atout[carte]
    tot_points+=points
    print(f"{carte} --> {points} points")
print(f"Le nombre total de points est de : {tot_points} points")