animaux=["a","b","c","d"]
print(animaux[2:4])
ab=["alla","apzapzaop"]
animaux.extend(ab) ## Extend prend 1 seul argument (Peut rajouter une liste dedant) mais un happend ne marche pas   
print(animaux)

#Si on met dans l'argument reverse=True alors on met en ordre decroissant
animaux.sort(reverse=True)
print(animaux)

## Pour faire des modifications sur la Liste 2 qui est une copy de la liste 1 il faudrait faire :
animaux2=animaux.copy()

animaux2.pop()
print(animaux2)
print(animaux)

# Maintenant avec des listes dans des listes

list1=[1,2]
list2=[3,4]
list3=[list1,list2] # [[1, -17], [3, 4]]
list4=list3.copy()
list1[1]= -17
print(list3,list4)

## Donc copy marche bien en dimension 1 mais en dim 2 ça marche pas, (Voir plus tard deepcopy)

## gestion de fichier avec with c'est une methode recommandée pour ouvrir et manipuler des fichiers en python. Il permet de fermer sans utiliser .close (la methode pour fermer le ficher) dès qu'on finit le fichier ferme.  Il permet la fermeture automatique et donne un code plus sur et plus propre

with open("README.md",'r') as filin:
    lignes=filin.readlines()
    for ligne in lignes:
        print(ligne)

# Methode de lecture .read()
# Pros : Simple a lire pour les contenue de petit fichiers
# Cons: Peut consommer bcp de mémoire pour très grand fichiers.

# Pour ecrire ou modifier on utilise write

with open("README.md",'w') as filout:
    for animal in animaux2:
        filout.write(animal)

# ça écrase le contenue déjà présent. en utilisant le "w" pour l'ajouter il faut utiliser "a" -> de .append  ->  \n <- retour a la ligne.
