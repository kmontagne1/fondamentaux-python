'''Appli de fonctions'''

def appli_1():
    def appliquer_remise(montant, taux=10):
        return round(montant*(1-(taux/100)),2)
    montant=float(input("Saisir montant : "))
    taux=input("saisir taux reduc entre 0 et 100 : (laisser vide pour 10) ")
    if taux=="":
        print(appliquer_remise(montant))
    else:
        print(appliquer_remise(montant,float(taux)))
    def nettoyer_texte(texte):
        print(texte.strip().capitalize())
    nettoyer_texte(input("Saisir texte a nettoyer : "))
    def evolution(avant, apres):
        print(f"{((apres-avant)/avant):.1%}")
    evolution(float(input("Saisir premier nombre : ")), float(input("Saisir deuxieme nomrbre : ")))

    print("\nFin appli 1")

    # Question de réflexion : reprenez votre code de l'activité du guide 2 ou du guide 5. 
    # Quelles lignes auriez-vous pu remplacer par l'appel d'une de ces fonctions 
    # La vérification  de certains valeur de vente aurait pu etre fait par fonction

def appli_2():
    def statut_objectif(ca, objectif):
        completion = (ca/objectif)*100
        if 90 <= completion < 100 :
            return "Presque Atteint"
        elif completion >= 100:
            return "Atteint"
        else : return "non atteint"
    i=0
    nbMAgasin = int(input("Saisir nombre de magasin a verifier : "))
    nbReussite = 0
    while i < nbMAgasin:
        nomMagasin = input("Saisir nom du magasin : ")
        ca=float(input("saisir ca du magasin : "))
        oobjectifs=float(input("saisir objectif : "))
        resultat =statut_objectif(ca,oobjectifs)
        print(f"Le magasin {nomMagasin} avait pour objectif {oobjectifs} et a réalisé {ca}, l'objectif est donc : {resultat}")
        if resultat=="Atteint":
            nbReussite+=1
        i+=1
    print(f"Le nombre de magasin ayant réussi est de {nbReussite}")
    print("Fin appli 2")
    # Questions de réflexion :

    # Remplacez return par print dans statut_objectif. La question 3 fonctionne-t-elle encore ? Expliquez pourquoi avec vos mots.
    #Ca ne fonctionne plu car sans return, on ne peut pas savoir en dehors de la fonction si un magasin a reussi ou non.
    # Une fonction qui « renvoie » et une fonction qui « affiche » : laquelle est la plus réutilisable ? Pourquoi ?
    # La fonction la plus réutilisable des deux est la fonction qui renvoie car on peut utiliser son résultat à nouveau et ca autant que necessaire.

def appli_3():
    TVA = 5.5
    total=0
    def prix_ttc(prix_ht):
        montant_tva = prix_ht * TVA / 100
        return prix_ht + montant_tva
    print(prix_ttc(20))
    print(TVA)
    def changeTotal(valeur):
        total = int(valeur)
    changeTotal(input("saisir nombre"))
    print(total) #Total ne change pas
    print("\nFin appli 3") 

    # print(montant_tva) Error: Undefined variable 'montant_tva'
    # Question de réflexion : en quoi le fait qu'une fonction ne puisse pas modifier « par accident » les variables du reste du programme est-il une protection ?
    # C'est une protection car une fonction ne peut donc pas intéragir en dehors d'elle même et se prtege donc les unes des autres
    
def appli_4():
    def compter_par(ventes, cle):
        """Renvoie un dictionnaire {groupe: chiffre d'affaires} regroupé selon la colonne cle."""
        resultat = {}
        for vente in ventes:
            groupe = vente[cle]
            resultat[groupe] = resultat.get(groupe, 0) + 1
        return resultat

    def valeurs_distinctes(ventes, cle):
        resultat=set()
        for v in ventes:
            resultat.add(v[cle])
        return resultat
    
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
    print(compter_par(ventes,input("saisir ce que vous vouler compter : ")))
    print(valeurs_distinctes(ventes,input("Saisir ce que vous voulez en valeur distinct: ")))
    print("\nFin appli 4")

    # Question de réflexion : combien de lignes vous a coûté le calcul « par jour » une fois la fonction écrite ? Comparez avec le guide 6.
    # Une fois la fonction écrite, c'est seulement une ligne pour l'appel et l'affichage alors que sur le guide 6 il faut tout faire soit une dizaine de ligne.

def appli_fin():
    def calculer_montant(quantite, prix):
        '''Calcul le montant payé d'un prduit en fonction de sa quantite'''
        return round(float(quantite)*float(prix),2)
    def ajouter_montants(ventes):
        '''Ajoute le montant de chque produit au dictionnaire de vente'''
        for v in ventes:
            v["montant"]=calculer_montant(v["quantite"],v["prix"])
        return ventes
    def ca_total(ventes):
        """Renvoie la somme des montants d'une liste de ventes."""
        total = 0
        for vente in ventes:
            total = total+vente["montant"]
        return round(total, 2)
    def ca_par(ventes, cle):
        """Renvoie un dictionnaire {groupe: chiffre d'affaires} regroupé selon la colonne cle."""
        resultat = {}
        for vente in ventes:
            groupe = vente[cle]
            resultat[groupe] = resultat.get(groupe, 0) + vente["montant"]
        return resultat
    def top(dictionnaire, n=3):
        '''renvoie la liste des n couples (clé, valeur) les plus élevés, triés par valeur décroissante'''
        trier =sorted(dictionnaire.items(), key=lambda couple: couple[1], reverse=True)[:n]
        return trier
    def statut_objectif(ca, objectif):
        '''renvoie si l'objectif à été rempli ou non '''
        completion = (float(ca)/float(objectif))*100
        if 90 <= completion < 100 :
            return "Presque Atteint"
        elif completion >= 100:
            return "Atteint"
        else : return "non atteint"

    def afficher_rapport(ventes, objectifs):
        '''Affiche le rapport détaillé des ventes avec le CA total, CA magasin et top produits'''
        ventes_bon=ajouter_montants(ventes)
        print(f"Le CA total est de : {ca_total(ventes_bon)}")
        for v, ca in ca_par(ventes_bon,"magasin").items():
            print(f"Le magasin {v} a pour CA : {ca}. (Objectif {statut_objectif(ca,objectifs[v])})")
        for i,v in enumerate(top(ca_par(ventes_bon,"produit"))):
            print(f"Le top {i+1} produit est : {v[0]} avec  {v[1]}€ de CA")


    def main():
        '''Fonction principales de l'appli de fin'''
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
        objectifs = {"Clermont": 120, "Riom": 28, "Issoire": 80}
        afficher_rapport(ventes,objectifs)
    main()
    # Questions de réflexion :

    # Dessinez (sur papier ou en commentaire) quelle fonction appelle quelle autre fonction. : ajouter_montants appelle calculer_montant
    # afficher_rapport appelle ajouter_montants ca_par, ca_total, top et statut_objectif
    # Ce schéma ressemble-t-il à un algorithme du guide 0 ? Ca y ressemble mais en plus complexe
    # Si demain la direction veut le chiffre d'affaires par catégorie, combien de lignes devez-vous ajouter ? 2 lignes : 1 pour le for avec ca_par et l'autre l'affichage
    # Quelle fonction de votre boîte à outils vous semble la plus utile pour un futur projet ? Pourquoi ?
    # La fonction la plus utile est ca_par car elle permet d'avoir un ca groupé par n'importe quel clé passé en parametres

    print("\nFin appli de fin")
    

appli = input("saisir numéro appli de 1 a 4 ou fin "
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
    elif appli == "fin":
        appli_fin()
    appli=input("\nSaisir numéro appli de 1 a 4 ou fin "
                  "pour appli de fin (laissez vide pour quitter): ")
print("Finalité...")
