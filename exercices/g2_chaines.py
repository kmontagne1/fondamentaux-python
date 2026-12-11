print("Début appli 2.1")
produit = "Fromage de chèvre"
print(produit[0], produit[-1], produit[8])
# Question de réflexion : comptez les caractères à la main. L'espace est-il un caractère ? Quel index a le « d » de « de » ?
# Il y a 15 caractères et 17 avec espace.L'espace est un caractère. le d de de est à la 9 eme position mais 8eme index car ils commencent a 0
#  

print("Début appli 2.2")
code="CLE-2026-02-04-V021"
cle=code[:3]
date=code[4:14]
numV=code[-4:]
mois=date[5:7]
print(cle+"\n", date+"\n", numV+"\n", mois)
# Questions de réflexion :

#     Pourquoi la règle « début inclus, fin exclu » est-elle pratique ? (Indice : que vaut fin - debut ?)
#   La rège est pratique car elle permet de ne pas réfléchir en devant prendre le 0 qui est le début de l'index en compte
#     Cette méthode fonctionnerait-elle si un magasin avait un code de 4 lettres ? Quel est le risque du slicing par position sur des données réelles ?
#   Ca fonctionnerait sur un code a 4 lettres mais il faudrait le savoir avant de coder. Avec le code actuelle ca ne marcherait pas. Le risque avec des donénes réels est l'evolution imprévisible de la longueur des chaines.

print("Début appli 2.3")
libelle = "Jus de pomme bio 1L"
print(len(libelle))
print("bio" in libelle)
print("Bio" in libelle)
print(libelle.endswith("1L"))
print(libelle.startswith("Jus"))


print("Début appli 2.4")
m1 = "ISSOIRE"
m2 = " issoire"
m3 = "Issoire  "
print(m1==m2)#On obtient false
print(f"[{m1}] devient [{m1.capitalize()}] [{m2}] devient [{m2.strip().capitalize()}] [{m3}] devient [{m3.strip()}]")
m1=m1.capitalize()
m2=m2.strip().capitalize()
m3=m3.strip()
print(m1==m2, m2==m3)
# Questions de réflexion :
#     Dans quel ordre faut-il appeler strip() et capitalize() ? Testez " issoire".capitalize().strip() : le résultat est-il le même ? Pourquoi ?
#   Le résultat n'est pas le même car le premier caractère diffère entre les deux.
#     Pourquoi utiliser capitalize() plutôt que title() pour "lentilles vertes" ?
#   On utiliserait plutot capitalize car on ne veut pas que chaque mot obtiennent une majuscule mais juste le premier

print("Début appli 2.5")
prix_brut = "9,90"
prix_brut=prix_brut.replace(",",".")
prix_brut=float(prix_brut)#ValueError: could not convert string to float: '9,90'
print(f"Le prix de 3 pots de miel est : {prix_brut*3}")
# Question de réflexion : d'où viennent les virgules dans les fichiers de données en France ? Citez un logiciel qui en produit.
#En france, les virgules dans les fichiers de données proviennent des standards anglo-saxons qui fonctionne à l'inverse de nous.
#PAr exemple, google sheets en produits lors d'un export en csv
print("Début appli 2.6")
date_vente = "2026-02-04"
morceau=date_vente.split("-")
print(f"Date {morceau[2]}/{morceau[1]}/{morceau[0]}")

# Question de réflexion : comparez avec l'application 2.2. Quelle méthode (slicing ou split) est la plus robuste si le format change un peu, et pourquoi ?
#La meilleure méthode est le split car il fonctionne en charchant un séparateur précis contrairement au slice qui fonctionne sur les index d'une chaine

print("Activité de fin")
ligne = "V047;  riom ;  JUS DE POMME ;8;3,50"
morceau=ligne.split(";")
id_vente=morceau[0]
magasin=morceau[1]
produit=morceau[2]
quantite=morceau[3]
prix_unitaire=morceau[4]
magasin=magasin.strip().capitalize()
produit=produit.strip().capitalize()
quantite=int(quantite)
prix_unitaire=float(prix_unitaire.replace(",","."))
print(f"{id_vente}\n{magasin}\n{produit}\n{quantite}\n{prix_unitaire}\n")
montant_vente= round((prix_unitaire*quantite),2)
verif_id= id_vente.startswith("V")
print(f"Vente {id_vente} | {magasin} | {produit} | {quantite} x {prix_unitaire}€ = {montant_vente} €\n Identification valide :{verif_id}")

# Questions de réflexion :

#     Combien de transformations avez-vous appliquées pour passer de la ligne brute au résumé ?
#          Il y a eu 5 transformation en prenant le split en compte et sans prendre l'affectation en coompte
#     Lesquelles étaient invisibles à l'oeil nu ?
#           Les transformations invisible à l'oeil sont les conversions vers des entier ou des floats
#     Si vous deviez traiter 10 000 lignes comme celle-ci, que faudrait-il que Python sache faire en plus ? (Vous le verrez dans le guide 6.)
#           Pour 10 000 lignes, python devrait être capable de pouvoir passer d'une ligne à l'autre en lisant les données du csv et avec des boucles.
