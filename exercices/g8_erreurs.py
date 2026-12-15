def appli_1():
        print(chiffre_affaires) 
    #       File "C:\Users\Utilisateur\projets\fondamentaux-python\exercices\g8_erreurs.py", line 2, in appli_1
    #     print(chiffre_affaires)
    #           ^^^^^^^^^^^^^^^^
    # # NameError: name 'chiffre_affaires' is not defined
        int("deux")
    #       File "C:\Users\Utilisateur\projets\fondamentaux-python\exercices\g8_erreurs.py", line 7, in appli_1
    #     int("deux")
    #     ~~~^^^^^^^^
    # # ValueError: invalid literal for int() with base 10: 'deux'
        "Total : " + 12
    #       File "C:\Users\Utilisateur\projets\fondamentaux-python\exercices\g8_erreurs.py", line 12, in appli_1
    #     "Total : " + 12
    #     ~~~~~~~~~~~^~~~
    # # TypeError: can only concatenate str (not "int") to str
        ["Riom", "Issoire"][5]
    #       File "C:\Users\Utilisateur\projets\fondamentaux-python\exercices\g8_erreurs.py", line 17, in appli_1
    #     ["Riom", "Issoire"][5]
    #     ~~~~~~~~~~~~~~~~~~~^^^
    # # IndexError: list index out of range
        {"Riom": 279.1}["Clermont"]
    #       File "C:\Users\Utilisateur\projets\fondamentaux-python\exercices\g8_erreurs.py", line 22, in appli_1
    #     {"Riom": 279.1}["Clermont"]
    #     ~~~~~~~~~~~~~~~^^^^^^^^^^^^
    # # KeyError: 'Clermont'
        open("donnees/inexistant.csv")
    #       File "C:\Users\Utilisateur\projets\fondamentaux-python\exercices\g8_erreurs.py", line 27, in appli_1
    #     open("donnees/inexistant.csv")
    #     ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
    # # FileNotFoundError: [Errno 2] No such file or directory: 'donnees/inexistant.csv'
    # Question de réflexion : pour chacune, la cause vient-elle du code ou des données ? Qu'est-ce que cela change dans la façon de la corriger ?
    # Pour les erreur 1,3 , c'ets erreur de code. Pour erreur 2,4,5 et 6 c'est données.
    # Pour les corriger, les erreurs de codes corrigés sont définitives tandis que les erreurs de données peuvent changer régulierement
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

def appli_2():
    while True:
        prix=input("Je vous prie de bien vouloir saisir un prix : ").replace(",",".")
        try:
            prix=float(prix)
            break
        except ValueError:
            print("Ce n'est pas un prix valide, recommencez")
    # Question de réflexion : comparez avec l'application 6.7 du guide 6 qui utilisait isdigit(). 
    # Quelle solution accepte le plus de saisies correctes ? Laquelle est la plus simple à lire ?
    # Le try except accepte le plus de saisie correct car isidgit() regarde seulement si il n y a que des chiffres donc les negatifs ne fonctionne pas par exemple.
    # La plus simple a lire reste isidgit car il n y a aucune gestion d'erreur a faire, simplement l'appel de la fonction.

def appli_fin():
    def valider_prix(texte):
        """Convertit un prix en entier positif, ou lève une ValueError avec la raison."""
        if texte.strip() == "":
            raise ValueError("prix manquant")
        prix = float(texte.strip().replace(",","."))
        if prix <= 0:
            raise ValueError("quantité négative ou nulle")
        return prix
    def valider_quantite(texte):
        """Convertit une quantité en entier positif, ou lève une ValueError avec la raison."""
        if texte.strip() == "":
            raise ValueError("quantité manquante")
        try:
            quantite = int(texte)
        except ValueError:
            raise ValueError("quantité pas un nombre")
        if quantite <= 0:
            raise ValueError("quantité négative ou nulle")
        return quantite
    def nettoyer_ligne(ligne):
        dico_propre=[]
        rejet=[]
        for l in ligne:
            try:
                ligne_propre=l
                ligne_propre["quantite"]=valider_quantite(ligne_propre["quantite"])
                ligne_propre["prix"]=valider_prix(ligne_propre["prix"])
                ligne_propre["montant"]=round(ligne_propre["quantite"]*ligne_propre["prix"],2)
                dico_propre.append(ligne_propre)

            except (ValueError, TypeError) as erreur:
                id_ligne = l.get("id", "Inconnu")
                # On stocke le tuple (id, message d'erreur de l'exception)
                rejet.append((id_ligne, str(erreur)))
        return dico_propre, rejet

    lignes = [
    {"id": "V010", "quantite": "5", "prix": "0.90"},
    {"id": "V012", "quantite": "", "prix": "3.50"},
    {"id": "V027", "quantite": "deux", "prix": "1.50"},
    {"id": "V036", "quantite": "6", "prix": "5,80"},
    {"id": "V040", "quantite": "3", "prix": ""},
    {"id": "V053", "quantite": "-5", "prix": "2.10"},
    {"id": "V058", "quantite": "5", "prix": "5.80"},
    ]
    dico_propre, ligne_rejete = nettoyer_ligne(lignes)
    print(f"Nombre de ligne valide : {len(dico_propre)} sur {len(lignes)}")
    montantCA=0
    for i in dico_propre:
        montantCA+=i["montant"]
    print("CA des lignes valides : ",montantCA)
    for i in ligne_rejete:
        print(f"- Rejet de la ligne {i[0]} | Motifs : {i[1]}")
    # Questions de réflexion :

    # La ligne V036 ("5,80") a été corrigée et non rejetée. Quelle est la différence entre corriger une donnée et la rejeter ? 
    # La différence entre corriger et rejeter et qu'une donnée corrigé est valide mais possède une leger erreur qu'on corrige pour s'en servir contrairement a un rejeté qui est inutilisable
    # Qui devrait décider de la règle ? Ca devrait être décidé entre le metier et le DA. Le métier choisis les lignes a garder et le DA décide de si c'est possible ou non.
    # Pourquoi est-il important de compter et d'afficher les rejets plutôt que de les ignorer silencieusement ? Il ets important d'afficher les données rejeté car elle peuvent malgré tout transmettre des informatins, notamment par l'origine de leur rejet.
    # Racontez en trois phrases la dernière erreur qui vous a bloqué·e aujourd'hui, et comment vous l'avez résolue. Ajoutez-la dans l'onglet « Questions et blocages » du suivi.

    


               
appli = input("saisir numéro appli de 1 a 2  ou fin "
                  "pour appli de fin (laissez vide pour quitter): ")
while appli !="":
    if appli == "1":
        appli_1()
    elif appli == "2":
        appli_2()
    elif appli == "fin":
        appli_fin()
    appli=input("\nSaisir numéro appli de 1 a 2 ou fin "
                  "pour appli de fin (laissez vide pour quitter): ")
print("Finalité...")
