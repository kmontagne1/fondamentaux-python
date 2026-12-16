import statistics as st
import math
from datetime import date, datetime
import random
import csv
import outils
def appli_1():
    ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]
    print(f"Moyenne : {st.mean(ca_journalier)}, médiane : {st.median(ca_journalier)}, ecart-type : {st.stdev(ca_journalier)}")
    print(f"Combien de cartons de 12 pots faut-il pour livrer 70 pots de miel ? {math.ceil(70/12)}")
    jour = datetime.strptime("2026-02-07", "%Y-%m-%d").date()
    jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
    print(jour.strftime("%d/%m/%Y"))
    print(jours[(jour.weekday())])
    random.seed(6)
    magasins = ["Clermont", "Riom", "Issoire"]
    print(random.choice(magasins)) #Le résultat ne change pas car la seed garantit "la même aléatoire" sur ce tirage
    # Question de réflexion : dans le guide 3, vous avez calculé une médiane « à la main ». 
    # Quels sont les avantages d'utiliser statistics.median() ? C'est bien plus rapide d'utiliser le module qui s'utile en une seule petite ligne et il y a normalement pas d'erreur dessus
    # Et l'intérêt d'avoir su le faire vous-même . L'intêret est en cas de problème sur le module, nous sommes capable de le coder nous même pour l'utiliser

def appli_2():
    with open("donnees/catalogue_produits.csv", encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier)
        produits = list(lecteur)
    print(f"Nombre de produit = {len(produits)}")
    moyene=0
    origine= set()
    for p in produits:
        p["prix_unitaire"]=float(p["prix_unitaire"])
        print(p["produit"],p["prix_unitaire"])
        moyene+=p["prix_unitaire"]
        origine.add(p["origine"])
    print(f"Moyenne : {moyene/len(produits)}")
    print(f"Ensemble des origines : {origine}")
    # Question de réflexion : dans quel dossier devez-vous être quand vous lancez le script pour que le chemin "donnees/catalogue_produits.csv" fonctionne ? 
    # On doit y lancer depuis la racine car python cherche depuis le dossier de lancement du scriptt
    # Que se passe-t-il si vous lancez le script depuis le dossier exercices
    # Si on lance depuis le dossier exercices, il faudrait que donnees/cataloguqe.csv soit dans le dossier exercice pour que ça fonctionne ou donner le chemin direct

def appli_3():
    texte =input("Saisir du texte a nettoyer")
    print(f"Texte nettoyer : {outils.nettoyer_texte(texte)}")

def appli_fin():
    liste_prix={}
    produits = []
    try:
        with open("donnees/catalogue_produits.csv", encoding="utf-8", newline="") as fichier:
            lecteur = csv.DictReader(fichier)
            produits = list(lecteur)
    except FileNotFoundError:
        print("Erreur, le fichier est introuvable")
    if produits:
        for p in produits:
            p["prix_unitaire"]=float(p["prix_unitaire"])
            liste_prix[p["produit"]]=p["prix_unitaire"]
        date_du_jour = date.today().strftime("%d/%m/%Y")
        lignes_rapport = [
        f"Synthèse du catalogue au {date_du_jour}\n",
        f"Le nombre de produit est de : {len(produits)}\n",
        f"Le prix moyen est : {st.mean(liste_prix.values())} €\n",
        f"Le prix médian est: {st.median(liste_prix.values())} €\n",
        f"Le produit le plus cher : {outils.top(liste_prix,1)}\n",
        f"Le produit le moins cher : {outils.top(liste_prix,1,False)}\n",
        f"Produit par catégorie {outils.compter_par(produits,"categorie")}\n",
        f"Produit par origine {outils.compter_par(produits,"origine")}\n",
        f"Liste des produits d'Auvergne {outils.produit_par_origine(produits,"Auvergne")}\n"
        ]
        with open("rapport_catalogue.txt", "w", encoding="utf-8") as fichier:
            for ligne in lignes_rapport:
                fichier.write(ligne)
    # Questions de réflexion :

    # Combien de modules avez-vous importés ? Pour chacun, quelle ligne de code vous a-t-il évité d'écrire ?
    #Pour les modules et bibliotheques, j'en ai importé un total de 6. Ca m'a notamment eviter d'ecrire le code de math pour moyenne par exemple.
    # Ca m'a également permis d'utiliser les outils csv et aussi d'utiliser d'anciennes fonctions grace a mon outils.py
    # 
    # Votre script fonctionnerait-il sur un catalogue de 5 000 produits ? Qu'est-ce qui le rend réutilisable ? Oui, le script fonctionnerait parfaitement car il travaille sur les colonnes et les données independemment de leur taille.
    # Faites le bilan des deux jours : listez les notions (guides 0 à 9) que vous avez utilisées dans cette seule activité.
    # Dans cette activité, nous avons réutiliser presque tout les guides. Nous avons fait de la gestion d'erreur, des fonction avec notre module outils, des boucles pour la lecture du CSV,
    # également des liste, dictionnaire, etc... Pour le travail sur le CSV ainsi que des conditions dans nos outils.
    # Globalement, ces guides m'auront permis une remise à niveau sur python que je n'avais pas utilisé depuis longtemps ainsi qu'un approfondissement de celui-ci.

appli = input("saisir numéro appli de 1 a 3  ou fin "
                  "pour appli de fin (laissez vide pour quitter): ")
while appli !="":
    if appli == "1":
        appli_1()
    elif appli == "2":
        appli_2()
    elif appli == "3":
        appli_3()
    elif appli == "fin":
        appli_fin()
    appli=input("\nSaisir numéro appli de 1 a 3 ou fin "
                  "pour appli de fin (laissez vide pour quitter): ")
print("Finalité...")