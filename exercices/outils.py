# print("BIP BOP OUTILS IMPORTER")
def calculer_montant(quantite, prix):
    '''Calcul le montant payé d'un prduit en fonction de sa quantite'''
    return round(float(quantite)*float(prix),2)    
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
def top(dictionnaire, n=3, sens=True):
    '''renvoie la liste des n couples (clé, valeur) les plus élevés, triés par valeur décroissante'''
    trier =sorted(dictionnaire.items(), key=lambda couple: couple[1], reverse=sens)[:n]
    return trier
def nettoyer_texte(texte):
    texte_propre=texte.strip().capitalize()
    return texte_propre
def compter_par(dictionnaire, texte):
    count_by_categorie={}
    for l in dictionnaire:
        categorie=l[texte]
        if categorie not in count_by_categorie:
            count_by_categorie[categorie]=0
        count_by_categorie[categorie]=count_by_categorie[categorie]+1
    print(count_by_categorie)
    return(count_by_categorie)
def produit_par_origine(dictonnaire, texte):
    # 1. Construction des ensembles de produits pour chaque magasin
    # Version classique (plus longue)
    produits_par_texte = set()
    for v in dictonnaire:                     # 1. On parcourt les ventes
        if v["origine"] == texte:   # 2. On filtre
            produits_par_texte.add(v["produit"]) # 3. On ajoute le produit à la fin
    return produits_par_texte
