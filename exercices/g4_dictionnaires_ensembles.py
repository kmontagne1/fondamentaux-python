print("appli 4.1")
prix = {"Pommes" :3.20, "Carottes": 2.10, "Lentilles vertes" :4.20, "Miel de montagne": 9.90}
print(prix)
print(len(prix))
# Question de réflexion : comparez avec deux listes produits et prix séparées (guide 3). Quel avantage voyez-vous au dictionnaire ?
# L'avantage d'un dictionnaire est qu'on obtient l'association produit/prix en une seule variable au lieu de 2 et il suffit de demander a une clé pour avoir sa valeur

print("appli 4.2")
print(prix["Miel de montagne"])
# print(prix["Kiwi"]) L'erreur : KeyError: 'Kiwi'
print(prix.get("Kiwi", "Prix inconnu"))
print(f"Le prix de 4 kilos de pommmes ets : {prix.get("Pommes")*4}")
     

# Question de réflexion : dans un script qui traite des milliers de ventes, quand préférer get() avec une valeur par défaut ? 
#   On préfére utiliser get quand l'information manquante n'est pas indispensable
# Quand préférer que le script s'arrête avec une erreur ?
#   On préfére que le script s'arrete si il doit avoir besoin d'une donnée indispensable afin de pouvoir rapidement y corriger et éviter un traitement inutile et faux

print("Appli 4.3")
stock = {"Pommes": 40, "Carottes": 25, "Miel de montagne": 12}
stock["Jus de pomme"] = 30
stock["Pommes"]=stock["Pommes"] - 6
retirer = stock.pop("Miel de montagne")
print(retirer)
print(stock)

# Question de réflexion : que se passe-t-il si vous écrivez stock["Jus de pomme"] = 30 deux fois ? Le dictionnaire contient-il deux « Jus de pomme » ?
# Si l'on écrit 2 fois, il y a juste 2 affacetation de jus de pomme a 30 ce qui revient à le faire une seule fois

print("appli 4.4")
ca_categories = {"Crèmerie": 338.60, "Épicerie": 307.20, "Boissons": 152.70, "Fruits et légumes": 134.60}
print(list(ca_categories.keys()))
print(list(ca_categories.values()))
print(f"Total des valeur {sum(ca_categories.values()):.2f} €")
print(f"Pire catégorie {min(ca_categories, key=ca_categories.get)} €")
print(f"Meilleur catégorie {max(ca_categories, key=ca_categories.get)} €")
valueCrem=ca_categories["Crèmerie"]

print(f"La crémerie représente : {(valueCrem)/sum(ca_categories.values()):.2%} des ventes ")

print("appli 4.5")
ventes = [
    {"id": "V001", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V005", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
]
ventes.append({"id":"V013", "magasin":"Clermont","produit":"Miel de montagne", "quantite": 7,"prix": 9.90})
print(ventes[-1].get("produit"))
ventes[0]["montant"]=ventes[0].get("quantite")*ventes[0].get("prix")
print(ventes[0])

# Question de réflexion : pour calculer le montant de toutes les ventes, vous avez dû (ou vous devriez) répéter la même ligne pour chaque vente. 
# Qu'est-ce qui vous manque pour l'automatiser ? Notez votre idée : vous la verrez dans le guide 6.
#   Pour y automatiser, il nous manque une boucle tant que (while) ou FOR IN qui parcout toute la liste.

print("Appli 4.6")
clients = ["C12", "C07", "C12", "C33", "C07", "C12", "C41", "C33", "C05"]
print(f"Nombre de passages en caisse : {len(clients)}\nNombre de clients différents : {len(set(clients))}")
clients.append("C12")
clients.append("C50")
print(clients)
print(f"Nombre  post rajout de passages en caisse : {len(clients)}\nNombre de clients différents : {len(set(clients))}")
ensembleClient=set(clients)
ensembleClient.discard("C99")
# ensembleClient.remove("C99") Retirez "C99" avec discard(), puis avec remove(). Que se passe-t-il dans chaque cas ?
# Avec Remove, la valeur doit être présente sinon on nous retourne une erreur.
#     

# Question de réflexion : « nombre de lignes » et « nombre de valeurs distinctes » : pourquoi ces deux indicateurs sont-ils si souvent confondus dans les rapports ? 
# Donnez un exemple où cette confusion conduirait à une mauvaise décision.
# Ils sont confondus car une valeur distincte est forcément une nouvelle ligne et gonfle les chiffres des rapports.
# Cela pourrait porter à confusion dans un cas où l'on cherche le nombre de nouvelles commandes dans un fichier contenant également toutes les commandes. LE nombre de ligne ne serait donc pas représentatif du nombre de nouvelle commande

print("Appli 4.7")
clients_janvier = {"C05", "C07", "C12", "C33", "C41"}
clients_fevrier = {"C07", "C12", "C50", "C61"}
print(sorted(clients_janvier & clients_fevrier)) # Venu en janvier et fevrier
print(sorted(clients_janvier - clients_fevrier)) # Pas venu en fevrier
print(sorted(clients_fevrier - clients_janvier)) # nouveau de fevrier
print(len(sorted(clients_janvier | clients_fevrier))) #Combien de nouevau sur les deux mois
print(f"{(len(sorted(clients_janvier & clients_fevrier))/len(clients_fevrier)):.1%}") #Taux de fidelisation
# Question de réflexion : clients_janvier - clients_fevrier et clients_fevrier - clients_janvier donnent-ils le même résultat ? 
# Expliquez avec vos mots.
# Le résultat est différents car le - cherche ce qui est présent en A et absent de B, comme A et B sont différents, la base de l'opération change le résultat

print("Appli de fin d'activité")
stock_riom = {"Pommes": 30, "Yaourt nature": 48, "Jus de pomme": 24, "Eau gazeuse": 60}
prix = {"Pommes": 3.20, "Yaourt nature": 1.50, "Jus de pomme": 3.50, "Eau gazeuse": 0.90, "Miel de montagne": 9.90}
produits_vendus_riom = ["Yaourt nature", "Jus de pomme", "Pommes", "Eau gazeuse", "Yaourt nature",
                        "Pommes", "Jus de pomme", "Yaourt nature", "Eau gazeuse", "Pommes"]
stock_riom["Miel de montagne"] = 10
stock_riom["Yaourt nature"] = stock_riom["Yaourt nature"]-5
stock_riom["Jus de pomme"] = stock_riom["Jus de pomme"]-8
print(f"Valeur du stock de pommes : {stock_riom.get("Pommes",0)*prix.get("Pommes")}")
print(f"Valeur du stock de Miel de montagnes : {stock_riom.get("Miel de montagne", 0)*prix.get("Miel de montagne")}")
print(f"nombre de ventes : {len(produits_vendus_riom)}, produit different vendus : {len(set(produits_vendus_riom))}")
print(sorted(set(prix.keys()) - set(produits_vendus_riom))) #Jamais vendu a riom
print(sorted(set(prix.keys()) & set(produits_vendus_riom))) #En stock ET vendu
stock_final = {p: q - produits_vendus_riom.count(p) for p, q in stock_riom.items()}
print("Stock final :", stock_final)
print("Le plus stocké :", max(stock_final, key=stock_final.get))
# Questions de réflexion :

#     À l'étape 3, vous avez écrit presque la même ligne deux fois. Combien de lignes faudrait-il pour 200 produits ? (Gardez cette frustration en tête : elle sera résolue dans le guide 6.)
#       200 fois mais on fera des bocules après
#     Quelle structure de données avez-vous utilisée pour chaque étape, et pourquoi était-ce la bonne ?
#On a utilisé des dictionnaires car elle permet une association clé valeur, ici association produit stock ou produit quantité.
# Pour les produits vendus, il s'agit d'une liste car elle recoit chronologiquement les infos et accepte les doublons etant donnée que plusieurs clients peuevtn acheter le meme produit
# On a également utilisé des ensemble pour effectuer des opérations ne necessitant pas de doublons comme trouvé ce qui n'a jamais était vendu

