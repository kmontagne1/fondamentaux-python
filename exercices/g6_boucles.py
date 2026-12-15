'''Appli de boucles'''
def appli_1():
    """Function deroule l'appli 1."""
    print("Appli 6.1")
    produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]
    for produit in produits:
        print(f"{produit.upper()}")
    for l in "VOLCANS":
        print(f"{l}")
    prix = [3.20, 2.10, 9.90, 3.50]
    for i, produit in enumerate(produits):
        print(f"{produit} coute {round((prix[i] * 1.055), 2)} TTC")
    # Question de réflexion : ajoutez un cinquième prix
    # à la liste. Combien de lignes de code avez-vous dû modifier ?
    # On a seulement modifier la liste de prix.
    # Comparez avec la méthode « une ligne par produit ». 
    # Cette méthode nous économise l'écriture d'une ligne par item de la liste

def appli_2():
    """Function deroule l'appli 2."""
    top_produits = ["Fromage de chèvre", "Miel de montagne", "Jus de pomme"]
    for i in range(0,11):
        print(f"{i} pots de miels : {round((9.90*i),2)}€")
    for rang, produit in enumerate(top_produits, start=1):
        print(f"{rang}. {produit}")

def appli_3():
    """Function deroule l'appli 3."""
    quantites = [6, 2, 8, 3, 8, 1]
    prix = [3.20, 2.10, 1.50, 4.20, 3.50, 9.90]
    montant=0
    quantite_min=quantites[0]
    for quantite_indiv in quantites:
        montant+=quantite_indiv
        if quantite_indiv<quantite_min:
            quantite_min=quantite_indiv
    print(f"Quantite total : {montant}")
    # print(sum(quantites))
    montant=0
    for i in range(len(quantites)):
        montant+= (quantites[i]*prix[i])
    print(f"CA total : {montant}")
    print(f"LA quantité minimale est {quantite_min}")
    # Question de réflexion : dans la question 2,
    # Que se passerait-il si la liste prix avait un élément de moins que quantites ?
    # Il yy aura une erreur car la dernire quantité n a pas de prix associés
    # Testez et notez l'erreur.
    # IndexError: list index out of range.

def appli_4():
    '''Codde de l'appli numero 4'''
    quantites = ["6", "", "8", "deux", "3", "-5", "4"]
    compteur = 0
    quantites_valides=[]
    for q in quantites:
        if q.strip() == "":
            compteur += 1
    print(f"il ya {compteur} élément vide ")
    for quantite in quantites:
        if quantite.isdigit():
            quantites_valides.append(quantite)
    print(quantites_valides)
    print(f"{(len(quantites)-len(quantites_valides))} rejet avec"
           f"un taux de rejet de {(len(quantites)-len(quantites_valides))/len(quantites):.1%}")
    # Questions de réflexion :

    # Le taux de rejet est élevé. Que feriez-vous en entreprise avant de supprimer ces lignes de l'analyse ?
    # On chercherait l'origine de ces rejets pour en comprendre la cause
    # isdigit() refuse "-5" mais aussi "3.0". Est-ce un problème ? Notez votre avis : le guide 8 propose une solution plus souple.
    # Oui c'est un problème car 3.0 devrait être valide mais ne l'est pas car c'est un float

def appli_5():
    """Function deroule l'appli 5."""
    stock = {"Pommes":34, "Carottes":3, "Miel de montagne":12, "Jus de pomme":0, "Yaourt nature":4}
    stock_commander=[]
    for produit, quantite in stock.items():
        if quantite==0:
            quantite="RUPTURE"
            stock_commander.append(produit)
        elif quantite <= 5:
            quantite = "À COMMANDER"
            stock_commander.append(produit)
        print(f"{produit} : {quantite}")
    print(f"Liste des produits a commander : {stock_commander}")

def appli_6():
    """Function deroule l'appli 6"""
    ventes = [
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 6, "prix": 3.20},
    {"produit": "Miel de montagne", "categorie": "Épicerie", "quantite": 3, "prix": 9.90},
    {"produit": "Carottes", "categorie": "Fruits et légumes", "quantite": 2, "prix": 2.10},
    {"produit": "Lentilles vertes", "categorie": "Épicerie", "quantite": 8, "prix": 4.20},
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 4, "prix": 3.20},
    ]
    nb_ventes_categorie={}
    qte_vendu_produit={}
    ca_categorie={}
    for vente in ventes:
        categorie=vente["categorie"]
        if categorie not in nb_ventes_categorie:
            nb_ventes_categorie[categorie]=0
        nb_ventes_categorie[categorie]=nb_ventes_categorie[categorie]+1
    print(nb_ventes_categorie)
    for vente in ventes:
        produit=vente["produit"]
        if produit not in qte_vendu_produit:
            qte_vendu_produit[produit]=0
        qte_vendu_produit[produit]=qte_vendu_produit[produit]+vente["quantite"]
    print(qte_vendu_produit)
    for vente in ventes:
        categorie=vente["categorie"]
        if categorie not in ca_categorie:
            ca_categorie[categorie]=0
        ca_categorie[categorie]=round(ca_categorie[categorie]+(vente["quantite"]*vente["prix"]),2)
    print(ca_categorie)
    print(f"Meilleure catégorie {max(ca_categorie, key=ca_categorie.get)}")

    # Questions de réflexion :

    # Écrivez en une phrase la différence entre ce que vous avez fait en 1, 2 et 3. 
    # Qu'est-ce qui change d'un regroupement à l'autre ? Qu'est-ce qui reste identique ? Ce qui change  c'est la clé a laquelle on accède et ou on stock sa valeur. La boucle reste identique
    # Si vous connaissez Excel ou SQL : à quoi correspond ce motif ? Ca correspond à un groupe by en SQL

def appli_7():
    """Function deroule l'appli 7"""
    argent_riom=0
    objectif=480
    semaine=0
    while argent_riom<objectif:
        print(f"A la semaine {semaine}, on a économisé {argent_riom} sur les {objectif} necessaire")
        semaine+=1
        argent_riom+=35
    print(f"Il nous as fallu {semaine} semaines pour atteindre {argent_riom} € alors qu'il fallait {objectif}")
    while not input("Taper quelques chose (nomrbe entier poru quitter : ").isdigit():
        print("Wayoubaga")
    # Question de réflexion : pourquoi un for ne convient-il pas bien à la question 1 ? Car on ne sait pas quand ca va s'arreter

def appli_8():
    """Function deroule l'appli 8"""
    montants = [19.2, 4.2, 59.4, 33.6, 73.2, 7.5]
    grosse_vente=False
    for i, montant in enumerate(montants):
        if montant>50:
            print(f"Grosse vente de {montant} en {i+1}")
            grosse_vente=True
            break
    if  not grosse_vente:
        print("Aucune grosse vente")
    # Question de réflexion : pourquoi arrêter la boucle dès qu'on a trouvé ? Sur un fichier d'un million de lignes, qu'est-ce que cela change ?
    # On arrête dès que l'on trouve car on n'a pas besoin de contninuer si on trouve un vu qu'on veut juste savoir laprésence ou non d'une grosse vente.
    #Sur un fichier d'un million de ligne, on économise ainsi du temps d'execution inutile si on trouve dès le début

def appli_fin():
    """Function deroule l'appli de fin de guide"""
    ventes = [
    {"id": "V001", "jour": "lundi", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V002", "jour": "lundi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 3, "prix": 9.90},
    {"id": "V005", "jour": "lundi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "jour": "lundi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
    {"id": "V013", "jour": "mardi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90},
    {"id": "V016", "jour": "mardi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V019", "jour": "mardi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 8, "prix": 5.80},
    {"id": "V021", "jour": "mercredi", "magasin": "Clermont", "produit": "Pommes", "quantite": 7, "prix": 3.20},
    {"id": "V026", "jour": "mercredi", "magasin": "Riom", "produit": "Fromage de chèvre", "quantite": 2, "prix": 5.80},
    {"id": "V030", "jour": "mercredi", "magasin": "Issoire", "produit": "Carottes", "quantite": 4, "prix": 2.10},
    ]
    ca_total=0
    for vente in ventes:
        vente["montant"]=round(vente["quantite"]*vente["prix"],2)
    for i, vente in enumerate(ventes):
        ca_total+=round(vente["montant"],2)
    print(f"CA total = {round(ca_total,2)} et ca moyen {round(ca_total/len(ventes),2)}")

    ca_magasin_jour = {}
    for vente in ventes:
        magasin = vente["magasin"]
        jour = vente["jour"]
        montant = vente["montant"]
        if magasin not in ca_magasin_jour:
            ca_magasin_jour[magasin] = {}
        if jour not in ca_magasin_jour[magasin]:
            ca_magasin_jour[magasin][jour] = 0
        ca_magasin_jour[magasin][jour] += montant
    print(ca_magasin_jour,"\n")

    # 1. Construction des ensembles de produits pour chaque magasin
    # Version classique (plus longue)
    produits_magasin_clermont = set()
    for v in ventes:                     # 1. On parcourt les ventes
        if v["magasin"] == "Clermont":   # 2. On filtre
            produits_magasin_clermont.add(v["produit"]) # 3. On ajoute le produit à la fin

    produits_magasin_issoire = {v["produit"] for v in ventes if v["magasin"] == "Issoire"}

    produits_communs = produits_magasin_clermont & produits_magasin_issoire
    print("Produits du magasin Clermont :", produits_magasin_clermont)
    print("Produits du magasin issoire :", produits_magasin_issoire)
    print("Produits vendus dans les deux magasins :", produits_communs, "\n")

    id_vente=""
    montant_max=-1.0
    for vente in ventes:
        if id_vente=="":
            id_vente=vente['id']
            montant_max=vente['montant']
        elif montant_max<=vente["montant"]:
            id_vente=vente['id']
            montant_max=vente['montant']
    print(f"La plus grosse vente est la {id_vente} pour {montant_max}\n")

    ca_magasin = {}
    for vente in ventes:
        magasin = vente["magasin"]
        if magasin not in ca_magasin:
            ca_magasin[magasin] = 0
        ca_magasin[magasin] = ca_magasin[magasin] + vente["montant"]
    classement = sorted(ca_magasin.items(), key=lambda couple: couple[1], reverse=True)
    print(classement)

    # Questions de réflexion :

    # Quels motifs (accumuler, compter, filtrer, regrouper) avez-vous utilisés à chaque étape ?
    # Pour l'étape 1, on a utilisé accumulé, pour la 2 compter, pour la 3 compter, pour la 4 regrouper, pour la 5 filtrer et pour la 6 filtrer
    # Votre programme fonctionnerait-il sans modification avec 10 000 ventes ? Qu'est-ce qui le rend « général » (guide 0) ?
    # Oui, il fonctionnerait car la boucle fonctionne en fonction du nombre de ligne. Ce qui rend général c'est l'utilisation de boucle
    # Quelle partie de votre code avez-vous écrite plusieurs fois avec de petites variations ? 
    # Notez-la : le guide 7 vous apprendra à l'écrire une seule fois.
    # La création d'une nouvelle liste contenant 2 element, par exemple le ca de chaque magasin


appli = input("saisir numéro appli de 1 a 8 ou fin "
                  "pour appli de fin (laissez vide pour quitter): ")
while appli !="":
    if appli == "1":
        appli_1()
    elif appli == "2":
        appli_2()
    elif appli == "3":
        appli_3()
    elif appli == "4":
        appli_4()
    elif appli == "5":
        appli_5()
    elif appli == "6":
        appli_6()
    elif appli == "7":
        appli_7()
    elif appli == "8":
        appli_8()
    elif appli == "fin":
        appli_fin()
    appli=input("saisir numéro appli de 1 a 8 ou fin "
                  "pour appli de fin (laissez vide pour quitter): ")
print("Finalité...")
