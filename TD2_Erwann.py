## Ex1 : Soit le dictionnaire suivant : 
# dico_notes={"math":14,"programmation":12,"anglais":16,"biologie":10,"sport":19}
# Calculer la moyenne de ses notes de deux manières différentes, calculez a nouveau la moyenne sans la note de biologie.
dico_notes={"math":14,"programmation":12,"anglais":16,"biologie":10,"sport":19}
moyenne=sum(dico_notes.values())/len(dico_notes)
sum_notes=0
nbr_notes=0
for i in dico_notes:
    sum_notes+=dico_notes[i]
    nbr_notes+=1
    moyenne1=sum_notes/nbr_notes
print(f"La moyenne est de : {moyenne1}")

print(f"La moyenne est de : {moyenne}")
del dico_notes["biologie"]
moyenne2=sum(dico_notes.values())/len(dico_notes)
print(f"La moyenne sans la note de biologie est de : {moyenne2}")


## Ex2 : A partir de la lste de tuples suivante :
# [("chien",3),("chat",4),("souris",16)]
# Affichez chaque animal et son nombre en utilisant qu'une seule boucle for. Attention pour l'exercice il est interdit d'utiliser des indices.
liste_tuples=[("chien",3),("chat",4),("souris",16)]
for animal, nombre in liste_tuples:
    print(f"L'animal est un {animal} et son nombre est de {nombre}")

## Ex3 : Soit le dictionnnaire suivant donnant les notes d'étudiants :
# etudiants={"Alice":{"math":(15,4),"info":(18,4),"anglais":(12,2)},
#            "Bob":{"math":(14,4),"info":(16,4),"anglais":(11,2)},
#            "Chloé":{"math":(17,4),"info":(19,4),"anglais":(15,2)},
#            "David":{"math":(8,4),"info":(9,4),"anglais":(10,2)}}
# 1. Calcule la moyenne pondérée de chaque étudiant
# 2. Trouve le meilleur étudiant
# 3. Calcule la moyenne pondérée globale du groupe
# 4. Ne garde que les étudiants ayant une moyenne supérieure ou égale à 12
# 5. Trie ces étudiants par ordre décroissant de moyenne
etudiants={"Alice":{"math":(15,4),"info":(18,4),"anglais":(12,2)},
           "Bob":{"math":(14,4),"info":(16,4),"anglais":(11,2)},
           "Chloé":{"math":(17,4),"info":(19,4),"anglais":(15,2)},
           "David":{"math":(8,4),"info":(9,4),"anglais":(10,2)}}
#1.

moyennes={}
for etudiant in etudiants:
    somme_notes=0
    somme_coeffs=0
    for matiere in etudiants[etudiant]:
        note, coeff=etudiants[etudiant][matiere]
        print(note,coeff)
        somme_notes+=note*coeff
        print(somme_notes)
        somme_coeffs+=coeff
        print(somme_coeffs)
    moyenne_ponderee=somme_notes/somme_coeffs
    moyennes[etudiant]=moyenne_ponderee
    print(f"La moyenne pondérée de {etudiant} est de {moyenne_ponderee:.2f}")

#2.
meilleur_etudiant=max(moyennes, key=moyennes.get) # En utilisant la fonction max() avec l'argument key pour obtenir la clé (étudiant) ayant la valeur maximale (moyenne). (On s'aide du 1.)
print(f"Le meilleur étudiant est {meilleur_etudiant} avec une moyenne de {moyennes[meilleur_etudiant]:.2f}")

#3.
moyenne_globale=sum(moyennes.values())/len(moyennes)
print(f"La moyenne pondérée globale du groupe est de {moyenne_globale:.2f}")

#4.
etudiants_sup_12={etudiant: moyenne for etudiant, moyenne in moyennes.items() if moyenne>=12}
print("Étudiants avec une moyenne supérieure ou égale à 12 :", etudiants_sup_12)

#5.
etudiants_tries=sorted(etudiants_sup_12.items(), key=lambda x: x[1], reverse=True) #Sa veut dire quoi key)lambda x: x[1] ? -> On trie par la valeur de la moyenne (x[1]) plutot que par le nom de l'étudiant (x[0])
# reverse=True pour ordre décroissant
print("Étudiants triés par ordre décroissant de moyenne :", etudiants_tries )


## Ex4 :