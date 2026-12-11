print("Début appli 3.1")
produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]
quantites =[6,2,3,8]
print(f"Liste produit {produits}, quantite des produits {quantites}. Longueur des deux liste {len(produits)} et {len(quantites)} ")
# Question de réflexion : le premier produit correspond à la première quantité, le deuxième à la deuxième... 
# Que se passerait-il si on supprimait un élément d'une seule des deux listes 
#   Informatiquement, il ne se passerait rien mais logiquement, une entrée de l'une des listes n aurait plus de valeur associé à la seconde.

print("Appli 3.2")
ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]
jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"]
print(f"Chiffre d'affaire du {jours[2]} : {ca_journalier[2]}")
print(f"Chiffres d'affaires du : {jours[-3:]} : {ca_journalier[-3:]}")
print(f"{jours[-1].capitalize()} : {ca_journalier[-1]} €")
# Question de réflexion : pourquoi jours[2] et ca_journalier[2] concernent-ils le même jour ?
#   Ils concernent le même jours car les deux listes ont la même longueur et sont logiquement associé. 
# Qu'est-ce que cela suppose sur la façon dont les deux listes ont été construites ?
#   Les deux listes ont été construite de manière à ce qu'elles puissent être lié

print("Appli 3.3")
rayon = ["Pommes", "Carottes", "Lentilles vertes"]
rayon.append("Miel de montagne")
print(rayon)
rayon.insert(1,"Fromage de chèvre")
print(rayon)
rayon[2] ="Carottes BIO"
print(rayon)
rayon.remove("Lentilles vertes")
print(rayon)
dernier=rayon.pop()
print(f"Produit retiré du rayon : {dernier}")
print(rayon)
# rayon.remove("Kiwi")
# À l'étape 3, comment avez-vous trouvé l'index de « Carottes » ? 
#   On trouve carottes par son index car la liste n'est pas longue et on peut donc savoir facilement qui est qui.
# Testez rayon.index("Carottes").
    # Ca nous retourne l'index a lequel se trouve carottes
# Essayez rayon.remove("Kiwi"). Que se passe-t-il ? Comment pourriez-vous l'éviter ?
#   On a une errueur car python essaie de retirer une valeur qui n'existe pas. Poru l'eviter, il faut vérifier si ce qu'on veut retirer existe dans la liste puis si c'est le cas y retirer, sinon ne rien faire

print("appli 3.4")
montants = [19.2, 4.2, 59.4, 33.6, 23.2, 7.5]
montantsTriee=sorted(montants);
print(f"Liste avant tri {montants}\nListe après tri{montantsTriee}")
montants.sort(reverse=True)
print(f"3 premiers de la liste {montants[:3]}")
# pourquoi print(ventes.sort()) affiche-t-il None ? Il affiche none car .sort ne retourne rien 
# Quelle erreur un·e débutant·e pourrait-il ou elle faire en écrivant ventes = ventes.sort() ?
#   L'erreur qui pourrait être fait serait de remplacer ventes par None et donc de perdre les données.

print("Appli 3.5")
quantites = [4, 2, 5, 2, 6, 2, 8, 1,60]
nbVente=len(quantites)
quantitesTotal=sum(quantites)
moyenne=round((quantitesTotal/nbVente),2)
maxi=max(quantites)
mini=min(quantites)
print(f"Nombre de ventes : {nbVente} quantité total {quantitesTotal} quantite moyenne {moyenne} quantite max et min {maxi} {mini}")
print(f"Nombre de 2 {quantites.count(2)}")

#Calcul médiane
quantiteTrie=sorted(quantites)
longueurQte = len(quantiteTrie)
if longueurQte%2 != 0:
    mediane =quantiteTrie[longueurQte//2]
else :
    milieu = quantiteTrie[(longueurQte//2)]
    milieu2 = quantiteTrie[(longueurQte//2)-1]
    mediane = (milieu2+milieu)/2
print(f"La médiane de la liste {quantiteTrie} est {mediane}")
# Questions de réflexion :

#     La moyenne et la médiane sont-elles proches ? La médiane et la moyenne sont relativement proche avec un ecart de 0.75. 
#     Ajoutez une vente exceptionnelle de 60 articles et recalculez les deux. Laquelle a le plus bougé ?
#       Avec une vente de 60 en plus, la moyenne s'envole aors que la médiane reste stable
#     Pour décrire « une vente typique » au responsable, laquelle des deux utiliseriez-vous, et pourquoi ?
#       Pour une vente typique, il vaut mieux utiliser la moyenne car elle nous donne une répresentation sans être influencé par des valeurs extremes.

print("appli 3.6")
arrivage_lundi = ["Pommes", "Carottes"] 
arrivage_mardi = ["Miel de montagne", "Pommes"]
arrivages = arrivage_lundi+arrivage_mardi
print(" , ".join(arrivages))
print(f"Pomme est affiché {arrivages.count("Pommes")} fois car il est présent dans les deux listes initiales.")

print("appli 3.7")
magasin = ("Issoire", "63500", 2019)
ville, cp, annee =magasin
print (f"Ville : {ville} code postal {cp} annee {annee}")
# magasin[2]=2003
#TypeError: 'tuple' object does not support item assignment
scores_satisfaction = (4, 5, 3, 4, 5, 4, 2)
print(f"la note 4 apparait {scores_satisfaction.count(4)} fois")
print(f"le premier 5 apparait a la position {scores_satisfaction.index(5)}")
print(f"la moyenne est de {round((sum(scores_satisfaction) / len(scores_satisfaction)),2)}")

# Questions de réflexion :

#     Dans quelle situation l'erreur de l'étape 2 est-elle utile plutôt que gênante ?
#       L'erreur est utile dans le cas ou on essairait de modifier involontairement une valeur du tuple
#     Le déballage de l'étape 1 fonctionnerait-il avec deux variables seulement ? Testez et notez ce que vous observez.
# ville2, cpo =magasin
# On obtient une erreur car on se retrouve avec une valeur du tuple innassignée

print("Activité de fin")
semaine_1 = (62.5, 48.0, 71.2, 55.9, 80.3, 59.6)
semaine_2 = (58.4, 52.1, 69.8, 61.0, 91.7, 64.2)
jours = ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi")
total1=sum(semaine_1)
total2=sum(semaine_2)
print(f"{(total2 - total1) / total1:.1%}")
print(f"Le meilleur jour de la semaine 2 est le {semaine_2.index(max(semaine_2))+1}eme jours qui est un {jours[semaine_2.index(max(semaine_2))]} et qui a pour valeur {max(semaine_2)}")
analyse=list(semaine_2)
analyse[jours.index("jeudi")]=66.0
analyse.append(35.5)
print(analyse)
analyse.pop(analyse.index(min(analyse)))
print(f"Moyenne de analyse : {sum(analyse)/len(analyse)}")
analyse.sort(reverse=True)
print(analyse[:3])
print('-'.join(jours))

# Questions de réflexion :

#     Pourquoi a-t-on fait la correction de l'étape 3 dans une copie et non dans le tuple d'origine ? Quel est l'intérêt de garder la donnée brute ?
#       On fait la correction dans une copie car on ne peut pas travailler sur un tuple. L'interet de garder la donnée brute est de pouvoir retravailler dessus en cas de besoin.
#     À l'étape 5, supprimer la plus petite valeur avant de calculer une moyenne : dans quel cas réel est-ce justifié ? Dans quel cas est-ce une manipulation trompeuse ?
#       C'est justifié dans le cas ou la valeur est incohérente avec par exemple une erreur de saisie. C'est une manipulation trompeuse dans les cas où la valeur aurait totalement sa place et est légitime afin de cacher la réalité
