print("appli 5.1")
stock = 12
seuil_alerte = 5
if stock<seuil_alerte:
    print("Alerte : réapprovisionner.")
print(f"Stock actuel : {stock}")
# Question de réflexion : déplacez le dernier print pour qu'il soit indenté sous le if. Que change ce simple décalage quand le stock vaut 12 ?
# Le décalage rend l'affichage du code situationel. Il dépend de si le stock est inférieur au seuil d'alerte.

print("Appli 5.2")
nb=int(input("Veuillez saisir un nombre : "))
if nb%2==0:
    print("Votre nombre est pair")
else :
    print("Votre nombre est impair")

print("Appli 5.3")
montant_vente= float(input("Veuillez saisir le montant de votre vente : "))
if montant_vente<10:
    print("Petite vente") 
elif montant_vente<30:
    print("Moyenne vente")
elif montant_vente<60:
    print("Grosse vente")
else :
    print("Vente exceptionnel")
# Avec 9.99, 10, 29,99, 30 et 60, on a respectivement : Petit, moyen, moyen, gros, exceptionnel

# Conditions inversé :
montant_vente = float(input("Veuillez saisir le montant de votre vente : "))

if montant_vente >= 10:
    print("Vente petite")
elif montant_vente >= 30:
    print("moyenn vente")
elif montant_vente >= 60:
    print("grosse vente")
else:
    print("Vente exceptionnel")

# Questions de réflexion :

#     Inversez l'ordre de vos conditions (testez d'abord >= 10, puis >= 30, puis >= 60). 
#       Que devient le classement d'une vente de 75 € ? Pourquoi ? Une vente de 75 devient petite car python executant les conditions dans l'odre, si la premiere est accepté, les autres ne sont pas executés
#     Pourquoi est-il indispensable de tester les valeurs limites ? Qu'est-ce que cela vous apprend sur la façon de lire un barème métier ?
#  On doit tester les valeurs limites afin de s'assurer que nos conditions soient bien choisis et que tout les cas soient pris en compte. Pour un bareme metier, ca nous apprend a essayer de comprendre tout les cas possibles
print("Appli 5.4")
ville = input("Saisir ville")
montant =float(input("Veuillez saisir montant commande"))
if montant>=60:
    livraison=0
elif ville.upper()=="CLERMONT-FERRAND":
    livraison=3
else:
    livraison=6.50
print(f"LE montant de votre commande est : {montant+livraison}")
# Question de réflexion : comparez votre code à votre pseudo-code du guide 0. Qu'avez-vous dû ajouter ou préciser pour que Python le comprenne ?
# On a du préciser à python que l'entrée du montant est un float tout comme on a du ajouter la gestion de la casse pour la ville

print("appli 5.5")
prix_saisi = "   "
if prix_saisi.strip():
    print(True)
else:
    print(False)
# Question de réflexion : pourquoi un champ « rempli d'espaces » est-il un piège classique dans les fichiers de données ?
# Un champ d'espaces est un piiege car il n'est donc pas considéré comme vide bien qu'il n'y ait rien d autres que des espaces.

print("Appli de fin")
vente = {"id": "V053", "magasin": "Clermont", "produit": "Carottes", "quantite": "2", "prix": "10,98"}
liste_magasin=["Clermont", "Riom", "Issoire"]
validation=True
motif="\n"

# Verif code
if not vente.get("id").startswith("V") or len(vente.get("id")) != 4:
    validation=False
    motif += "id incorrect "
# Verif magasin
if vente.get("magasin").strip().capitalize() not in liste_magasin:
    validation=False
    motif +="magasin incorrect "
# verif quantité
if vente.get("quantite") is None  or vente.get("quantite")=="":
        validation=False
        motif += "Quantité vide "        
elif not isinstance(vente.get("quantite"),int):
    vente["quantite"]=int(vente["quantite"])
    if vente.get("quantite")<0:
            validation=False
            motif += "Quantité négative "
# verif prix
if vente.get("prix") is None or vente.get("prix")=="" :
    validation=False
    motif+="prix vide "
elif not isinstance(vente.get("prix"),float):
    vente["prix"]=vente["prix"].replace(",", ".")
    vente["prix"]=float(vente["prix"])
    if not 0.10 <= vente.get("prix")<=100:
        validation=False
        motif+="Prix incorrect"

if validation:
    print(f"Vente {vente.get('id')} valide : montant {round(float(vente.get('prix'))*float(vente.get('quantite')),2)} €")
else:
    print(f"Vente {vente.get('id')} rejeté : Raison : {motif}")

# Questions de réflexion :

#     Combien de cas de test avez-vous écrits ? On a fait 10 cas de test, 2 pour magasin et pour ID et 3 pour prix et quantité
#       Comment savez-vous que vous avez testé tous les chemins de votre programme ? Il y a peu de possibilité donc on les vérifie rapidement
#     Si la quantité vaut "deux", que se passe-t-il ? Notez le message : vous apprendrez à le gérer dans le guide 8.
    # Si la qt vaut 2, il y a une erreur "ValueError: invalid literal for int() with base 10: 'deux'"
#     Selon vous, qui doit décider des règles de qualité (seuils de prix, magasins valides) : la ou le Data Analyst seul·e, ou avec les métiers ? Pourquoi ?
#Le data analyst doit décider avec l'aide des métiers car ce sont eux qui connaissent la réalité contrairement au DA qui a seulement les données qui lui sont fournis