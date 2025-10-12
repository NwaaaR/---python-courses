# Améliorez le script compte_lignes.py qui est :
#import sys
#Vérifie qu'un seul argument est passé
#if len(sys.argv) != 2:
#    sys.exit("ERREUR: il faut exactement un argument")
# Récupère le nom du fichier passé en argument
#nom_fichier = sys.argv[1]
#Compte le nombre de lignes du fichier
#with open(nom_fichier, 'r') as f_in:
#    taille=len(f_in.readlines())
#print(f"{nom_fichier} contient {taille} lignes")

# De façon à ce qu'il renvoie un message d'erreur si le fichier n'existe pas. Par exemple, si les fichiers animaux1.txt et animaux2.txt  sont bien dans le répertoire courant, mais pas animaux3.txt :
# $ python compte_lignes.py animaux1.txt
# animaux1.txt contient 4 lignes
# $ python compte_lignes.py animaux2.txt
# animaux2.txt contient 3 lignes
# $ python compte_lignes.py animaux3.txt
# ERREUR: le fichier animaux3.txt n'existe pas

## Réponse à l'exercice :
import os
import sys
if len(sys.argv) != 2: # Comment ça marche sys.argv ? C'est une liste qui contient les arguments passés en ligne de commande. Le premier élément (index 0) est toujours le nom du script lui-même. Les éléments suivants (index 1, 2, etc.) sont les arguments passés au script.
    sys.exit("ERREUR: il faut exactement un argument")
nom_fichier = sys.argv[1]

# Avec l'import os, on ajoute la partie ou on va verifier le path du fichier voir si il est bien là.
# Si non, on renvoie un message d'erreur.
if not os.path.isfile(nom_fichier):
    sys.exit(f"ERREUR: le fichier {nom_fichier} n'existe pas")
with open(nom_fichier, 'r') as f_in:
    taille=len(f_in.readlines())
print(f"{nom_fichier} contient {taille} lignes")