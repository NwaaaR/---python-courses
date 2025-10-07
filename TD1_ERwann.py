# EX 1 : Constituez une liste semaine contenant le nom des sept jours de la semaine. En utilisant une boucle, écrivez chaque jour de la semaine ainsi que les messages suivants.
jours=["Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi","Dimanche"]
for i in range(len(jours)):
    if 0<=i<=3:
        print("On est au taff")
    elif i==4:
        print("On est vendredi super...")
    else:
        print("On est weekend naz")

# EX 2 : La fonction min() de python renvoie l'élément le plus petit d'une liste constituée de valeurs numériques ou de chaînes de caractères. Sans utiliser cette fonction, créez un script qui détermine le plus petit élément de la liste [8,4,6,1,5]

liste = [8, 4, 6, 1, 5]
smallest = liste[0]
for element in liste:
    if element < smallest:
        smallest = element
print(smallest)

# EX 3 : Voici les notes d'un étudiant : 14,9,13,15 et 12, créer un scrupt qui affiche la note max, et la note min, et qui calcule la moyenne des notes, avec deux décimales, et donner mention si entre 10 et 12, 12 exclus de moyenne, entre 12 et 14, 14 exclus, + de 14, "bien"

liste_notes = [14, 9, 13, 15, 12]
max_note = max(liste_notes)
min_note = min(liste_notes)
moyenne = sum(liste_notes) / len(liste_notes)
print(f"Note max: {max_note}, Note min: {min_note}, Moyenne: {moyenne:.2f}") # :.2f pour 2 décimales
if 10 <= moyenne < 12:
    print("Mention: Passable")
elif 12 <= moyenne < 14:
    print("Mention: Assez bien")
elif moyenne >= 14:
    print("Mention: Bien")

# EX 4 : Construisez une boucle qui parcourt les nombres de 0 à 20 et qui affiche les nombres pairs inférieurs ou égaux à 10 d'une part, et les nombres impairs strictement supérieurs à 10 d'autre part. pour cet exercice, bous pourrez utiliser l'opérateur modulo qui renvoie le reste de la division entière de deux nombres. Par exemple, 5 % 2 renvoie 1, car 5 = 2*2 + 1.

for i in range(21):
    if i%2==0 and i<=10:
        print(f"{i} est pair et inférieur ou égal à 10")
    elif i%2!=0 and i>10: # Si resultat de modulo !=0 alors impair sinon pair.
        print(f"{i} est impair et supérieur à 10")

# EX 5 : Imaginons que l'on souhaite parcourir tous les éléments d'une matrice carrée, c'est a dire d'une matrice qui est constituée d'autant de lignes que de colonnes. Créez un script qui parcourt chaque élément de la matrice et qui affiche le numéro de ligne et de colonne uniquement avec des boucles for. commencer par la matrice de dimensions 2*2.

def ex5(Matrice):
    for i in range(len(Matrice)):
        for j in range(len(Matrice)):
            print(f"Le nombre aux coordonées, Ligne {i}, Colonne {j}, est {Matrice[i][j]}")
ex5([[1,2],[3,4]])


# EX 6 : Créer un script qui dessine une triangle comme celui-ci :

for i in range(1,11):
    print('*'*i)

# EX 7 : On imagine une puce qui se déplace aléatoirement sur une ligne en avnat ou en arriere par pas de 1 ou de -1, par exemple si elle est a l'emplacement 0 elle peut sauter en 1 ou -1 si elle est en emplacement 2, elle peut sauter à l'emplacement 3 ou 1, ETC...

# Avec une boucle while simulez les mouvement de cette puce de l'emplacement initial 0 a l'emplacement final 5. COmbien de sauts sont nécessaires pour réaliser ce parcours ? Relancez plusieurs fois le programme, et Trouvez vous le meme nombre de saut a chaque fois ?.

# Conseil : Uilisez l'instruction random.choice() pour choisir aléatoirement entre -1 et 1

import random
position=0
sauts=0
while position!=5:
    saut=random.choice([-1,1])
    position+=saut
    sauts+=1
print(f"Nombre de sauts pour atteindre la position 5 : {sauts}")


