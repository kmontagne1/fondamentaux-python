# Guide 1 - Variables, types et opérateurs
#2 Variables Application 1.1

print("Début appli 1.1")
produit="Miel de montagne"
quantite = 3
prix_unitaire = 9.90
print(produit, quantite, prix_unitaire)
stock = 5
print("Stock avant arrivage : "+ str(stock))
stock+=12

print("Stock après arrivage : "+ str(stock))
#Pourquoi prix_unitaire = 9.90 s'affiche-t-il 9.9 ? La valeur s'affiche arrondit car python n'affiche pas les 0 inutiles
#La valeur a-t-elle changé ? Non, la valeur est identique, seul le 0 inutile a python n'est pas affiché
#Dans stock = stock + 12, que fait Python en premier : le calcul à droite ou le rangement à gauche ?
#   Dans un premie temps, python effectue le calcul puis ensuite fait le rangement en remplacant l'ancienne valeur.

#3. Les types de base
#Application 1.2

print("Début appli 1.2")
ville = "Issoire"
nb_clients = 54
panier_moyen = 17.28
objectif_atteint = False
code_postal = "63500"

print(type(ville))
print(type(nb_clients))
print(type(panier_moyen))
print(type(objectif_atteint))
print(type(code_postal))
#Questions de réflexion :
#Pourquoi est-il préférable de ranger un code postal dans une chaîne plutôt que dans un entier ? (Pensez au code postal de l'Ain : 01000.)
#   Il est préférable d'utiliser une chaine car python risque de supprimer des 0 essentiels à un code postal à l'affichage des valeurs
#Quel type choisiriez-vous pour un numéro de téléphone ? Pour un âge ? Pour une note sur 20 ?
#   Pour un numéro de téléphone, il vaudrait mieux utiliser une chaine car c'est une suite de numéro et non un chiffre a utiliser. Pour un âge, un entier suffit tandis que pour une note, il vaut mieux un float pour pouvoir avoir les notes avec un ,5

#Application 1.3
print("Début appli 1.3")
prix_fromage_chevre=5.80
prix_ht = 12
print(prix_fromage_chevre*4)
print(prix_ht*1.055)
print(50//6,50%6)
print(round(((377.50+279.10+276.50)/3),2))
#Questions de réflexion :
#À quoi sert concrètement % dans le calcul des cartons ? Le% permet de récupérer le reste de la division euclidienne
#Comment l'utiliseriez-vous pour savoir si un nombre est pair ? Pour savoir si un nombre est pair on regarde si le reste de sa division par 2 est nul et donc que son % = 0
#Votre moyenne : avez-vous mis des parenthèses ? Que donne le calcul sans parenthèses, et pourquoi ?
#J'ai directement mis les parenthese. Sans les parenthèse, le resultat est 748.77 car python applique les priorités de calcul et commence par la division

#Appli 1.4
print("Début appli 1.4")
ca_riom = 279.10 
objectif_riom = 300
print(ca_riom>objectif_riom)
print(ca_riom!=0)
print((12 % 6 == 0) == (12 == 2 * 6))

#Appli 1.5
print("Début appli 1.5")
quantite = 8
prix_unitaire = 5.80 
categorie = "Crèmerie"
total_vente =quantite*prix_unitaire
print(total_vente>40 and categorie == "Crèmerie")
print(quantite<=0 or quantite>100)
print(not (categorie == "Boissons"))

#Questions de réflexion :
#Dans la question 2, pourquoi utilise-t-on or et pas and ? Une quantité peut-elle être à la fois inférieure à 0 et supérieure à 100 ?
# #On utilise or car une quantité ne peut pas être à la fois inférieure à 0 et supérieure à 100. Il faut donc vérifier si l'une des deux conditions est vraie pour que le résultat soit vrai.
# 8 est-il un nombre pair ?
print(8%2==0)
# Quel est le reste de la division de 45 par 7 ?
print(45%7)
# Combien vaut 3 à la puissance 5 ?
print(3**5)
# La somme de 12, 15 et 7 est-elle supérieure à 30 ?
print(12+15+7>30)
# 25 divisé par 5 est-il supérieur ou égal à 6 ?
print(25/5>=6)
# 4 multiplié par 5 est-il égal à 20 ?
print(4*5==20)
# La somme de 6 et 9 est-elle inférieure à la différence entre 20 et 10 ?
print(6+9<20-10)
# 10 est-il supérieur à 5 et 2 est-il inférieur à 3 ?
print(10>5 and 2<3)
# 2 fois 3 est-il supérieur à 5 ou 20 divisé par 4 est-il inférieur à 6 ?
print(2*3>5 or 20/4<6)
# Le carré de 4 est-il différent du double de 8 ?
print(4**2!=2*8)


#Appli 1.6
print("Début appli 1.6")
magasin = "Issoire"
ca = 276.5
nb_ventes = 16
print(f"Magasin :{magasin} \nChiffres d'affaires : {ca:.2f} \nMontant moyen par vente : {ca/nb_ventes:.2f} euros")
# Question de réflexion : pourquoi un rapport destiné à un ou une responsable de magasin doit-il afficher 276.50 € plutôt que 276.5 ?
#Ca fait plus pros et ca décrit parfaitement la valeur sans arrondit

#Appli 1.7
print("Début appli 1.7")
print(round((float(input("Quel est le prix hors taxes")))*1.055,2))

prix = input("Quel est le prix hors taxes")
prix=prix*2
print(prix)

# Questions de réflexion :
#     Qu'avez-vous obtenu à la question 2 avant la correction ? Pourquoi Python n'a-t-il pas signalé d'erreur ?
#       A la question 2, si l'on ne  convertit pas la valeur, python se contente d'ajouter le nombre à la suite de celle-ci car c'est une chaine de caractère. Il n'y a pas d'erreur car python comprend le *2 sur une chaine de caracteres en doublé la chaine, c'est a dire que le caractère "5" doublé devient "55"
#     Essayez int("3.5"). Que se passe-t-il ? Comment obtenir 3 à partir du texte "3.5" ?
#       Avec int(3.5), python renvoie une erreur car il doit avoir un nombre et ce retrouve avec une chaine de caractère. On peut obtenir 3 en convertissant d'abord le texte en float puis en int 
#     Pourquoi, selon vous, input() renvoie-t-il toujours du texte ?
#       Input renvoie toujours du texte car de cette manière, il peut comprendre tout ce qui lui est mis en entrée.

# --- Activité de fin de guide ---
print("Début activité de fin")
nom_produit=input("Saisir nom produit")
qte=int(input("Saisir quantité"))
prix_unitaire=round((float(input("Saisir prix unitaire"))),2)
montant_hors_remise = round((qte*prix_unitaire),2)
print(f"Pour le produit {nom_produit}, vous payerez {montant_hors_remise} pour {qte} pièce avec un prix unitaire de {prix_unitaire}.")
remise = montant_hors_remise >=50
print(f"Remise appliqué : {remise}")
if remise : 
    montant = round((0.9*montant_hors_remise),2)
else :
    montant=montant_hors_remise
print(f"Le prix final à payé est de {montant} euros.")
caDay=round((float(input("Quel est le CA de la journée"))),2)
print(f"Le nouveau CA de la journée est : {caDay+montant}")


# Questions de réflexion :

#     Quelles sont les entrées, le traitement et les sorties de votre programme ?
#         Les entrées de mon programme sont le nom produit, la quantité, le prix unitaire ainsi que le CA, le traitement est tout les calculs effectué donc les montant, montant sans remise, l'application ou non de la remise et la CA final
#           Les sorties sont tout les messages affiché donc tout les prints
#     Quelle est la ligne qui vous a demandé le plus de réflexion ? Pourquoi ?
#         La ligne la plus demandante à était la boucle IF car j'avais oublié sa structure en python.
#     Que se passe-t-il si on tape une quantité négative ? Le programme devrait-il l'accepter ?
#       Si la quantité est négative, le montant final le sera aussi comme si ca simulait un remboursement. Le programme devrait l'accepter mais pas dans ces conditions car ce n'est actuellement pas pris en compte et le remboursement n'est pas prévu.
