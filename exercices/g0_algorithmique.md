## 1. Un algorithme, c'est quoi ?

# Algorythme de préparation de thé :
    - 0 Prendre une boite de thé
    - 1 Sortir le sachet de thé
    - 2 Prendre un contenant
    - 3 Remplir le contenant d'eau chaude.
    - 4 Mettre le sachet de thé dans l'eau
    - 5 Laissez infuser durant plusieurs minutes 
    - 6 Retirer le sachet de thé et sucrer au besoin
    - 7 Déguster !

Échangez votre algorithme avec votre voisin·e : peut-il ou peut-elle le suivre à la lettre sans rien deviner ? Quelle étape était ambiguë ?

Que se passe-t-il si on inverse deux étapes (par exemple « verser l'eau » et « faire bouillir l'eau ») ?
    Si l'on inverse deux étapes l'algorithme ne devrait plus fonctionner généralement s'il s'agit d'étapes critiques. Ici par exemple, inverser l'étape 1 et 2 ne pose aucun problème tandis qu'inverse la 5 et 6 empêche le thé de se faire car l'étape 5 est critique.

Votre algorithme fonctionne-t-il s'il n'y a plus de sachet de thé ? Qu'ajouteriez-vous ?
    L'algorithme ne fonctionne pas  s'il n'y a pas de sachet de thé car il est indispensable à sa réalisation. Il faut donc une étape obligatoire qui demande d'en prendre un.

## 2. Entrées, traitement, sorties

| Entrées | Traitement | Sorties |
|---|---|---|
| Prix hors taxe | Multiplication par la tva  | Prix avec TVA |
| Toutes les ventes de la semaines | Tri des produits suivant la quantité vendu | Produit le plus vendu |
| Liste des magasins, objectifs du mois, chiffres réels | Comparaison objectif du mois avec chiffre réel  | Atteinte de l'objectif ou non |


Question de réflexion : dans le besoin n° 2, de quelle information avez-vous besoin pour chaque vente ? Qu'est-ce qui pourrait poser problème dans les données réelles ?
    Dans le besoin n°2, nous avons besoin de la quantité de produit vendu dans chaque vente en plus du nombre de ventes. Dans des données réels, il pourrait y avoir différents produits dans chaque commande en plus de quantité de données beaucoup plus longue à traiter (Par exemple, 1 millions de commandes par semaine.).

## 3. Écrire vos premiers pseudo-codes
 1 : Le prix TTC : lire un prix hors taxe, calculer et afficher le prix TTC (TVA 5,5 %)
``` 
DÉBUT
    LIRE prix_ht
    prix_ttc ← prix_ht*1,055
    AFFICHER prix_ttc
FIN
```
Le nombre de grosses ventes : à partir d'une liste de montants, compter combien de ventes dépassent 20 €.
```
DEBUT
    compteur ← 0
    LIRE montant
    AFFICHER "Saisir 0 pour stopper la saisie"
    TANT QUE montant =! 0 FAIRE 
        SI montant > 20 ALORS
            compteur ← compteur + 1
        FIN SI
        LIRE montant
    FIN TANT QUE
    AFFICHER compteur
FIN
```

La vente la plus élevée : à partir d'une liste de montants, trouver le montant maximum sans utiliser de fonction toute faite. Indice : gardez dans une variable « le plus grand vu jusqu'ici ».
```
DEBUT
    LIRE montant
    montant_max ← montant
    AFFICHER "Saisir 0 pour stopper la saisie"
    TANT QUE montant =! 0 FAIRE 
        SI montant > montant_max ALORS
            montant_max ← montant
        FIN SI
        LIRE montant
    FIN TANT QUE
    AFFICHER montant_max
FIN
```

Questions de réflexion :

Dans l'algorithme n° 3, par quelle valeur avez-vous initialisé votre variable « maximum » ? 
    Le montant à était initialisé par la première valeur de la liste. 
    Que se passerait-il si toutes les ventes étaient négatives (des remboursements) et que vous l'aviez initialisée à 0 ? 
        Si toutes les ventes étaient négative, avec une initialisation à 0, la valeur resterait 0 malgré que 0 ne soit pas un montant réel.

Quelle brique (séquence, variable, condition, répétition) avez-vous utilisée dans chaque algorithme ? 
        Dans le premier algo, on a simplement utiliser une variable qu'on a multiplié par un nombre puis afficher
        Pour le second, nous avons également utiliser des variables mais plusieurs pour le compteur combiner a une répétition pour lire la totalité des montant ainsi qu'une condition qui s'active seulement si le montant est supérieur a 20€ pour au final afficher le compteur qui a retenu le nombre de commande supérieur a 20.
        Pour le troisieme algorithme, il est similaire au 2nd a la seule différence que la condition si compare la plus gros montant en mémoire a celui qui est actuellement en lecture pour garder seulement le plus gros des deux en mémoire. Egalement, le compteur est initialisé par la première valeur fourni qui est obligatoirement la plus grande au début.

## 4. Dessiner un logigramme

```
DEBUT
    LIRE montant_commande
    AFFICHER "Saisir lieu de livraison"
    LIRE lieu_livraison
    SI montant_commande >= 60 ALORS
        livraison ← 0
    SINON SI lieu_livraison = "Clermont-Ferrand" ALORS
        livraison  ← 3
    SINON 
        livraison ← 6,50
    FIN SI
    AFFICHER montant_commande+livraison
FIN
```

```mermaid
flowchart TD
    A[Calcul des frais de livraison] --> B{Montant de la commande >= 60 € ?}
    B -- Oui --> C[Livraison gratuite : 0 €]
    B -- Non --> D{Habite à Clermont-Ferrand ?}
    D -- Oui --> E[Livraison : 3 €]
    D -- Non --> F[Livraison : 6,50 €]
```

Questions de réflexion :

Combien de losanges (décisions) contient votre logigramme ? Pourquoi ce nombre ?
    Mon logigramme contient deux losanges car il y a deux décision à prendre, la premiere sur le prix de la commande et la seconde si la livraison est a Clermont-Ferrand ou non.
    
Testez votre algorithme avec trois cas : 75 € à Riom, 40 € à Clermont-Ferrand, 40 € à Issoire. Obtenez-vous 75 €, 43 € et 46,50 € ?
Résultat des 3 cas de test

| Cas | Montant de la commande | Lieu de livraison | Frais de livraison | Total affiché |
|---|---|---|---|---|
| **Cas 1** | 75 € | Riom | 0 € | 75 € |
| **Cas 2** | 40 € | Clermont-Ferrand | 3 € | 43 € |
| **Cas 3** | 40 € | Issoire | 6,50 € | 46,50 € |

Que se passe-t-il si la ville est écrite « clermont-ferrand » en minuscules ? Est-ce un problème d'algorithme ou de données ?
Si la ville n'est pas écrite correctement, la condition n'est pas vérifié car c'est sensible a la case. C'est un problème d'algo qui peut être réglé en forcant la valeur a être en majuscules/minusucles avec des fonctions.

## 5. Vérifier un algorithme avec un tableau de suivi

Tableau de trace :
| Tour | `q` | Condition (`q > 0`) | `compteur` | `somme` |
|---|---|---|---|---|
| **Initialisation** | — | — | `0` | `0` |
| **1** | `5` | Vrai | `1` | `5` |
| **2** | `0` | Faux | `1` | `5` |
| **3** | `12` | Vrai | `2` | `17` |
| **4** | `3` | Vrai | `3` | `20` |
| **5** | `0` | Faux | `3` | `20` |
| **6** | `7` | Vrai | `4` | `27` |

Questions de réflexion : en une phrase, que calcule cet algorithme ? Pourquoi le SI q > 0 est-il important pour une ou un Data Analyst ? Que se passerait-il si toutes les quantités valaient 0 ?
Cet algorithme calcule la moyenne des valeurs de la liste qui sont strictement positives.
La gestion du 0 est importante pour un data analyste car elle permet de gerer le cas de valeur nul, mal saisie ou sans intêret dans le jeu de données actuel tout en evitant les calculs avec un 0 qui fausserait les résultats. Si tout valait 0, à la fin, l'algorithme se retrouverait à essayer de faire un 0 diviser par 0 qui est impossible et provoquerait un plantage du programme.

## 6. Exercice de validation des acquis
# Validation
Partie A : Vrai ou faux.
    1 : Un algorithme peut contenir une boucle qui ne s'arrête jamais mais c'est à éviter à tout prix.
    2 : Dans un logigrame, une décision est un losange et non un rectangle
    3 : total ← total + 1 augmente de 1 la valeur de total car on ajoute un dans le total initial.
    4 : L'ordre des instructions à une importance capitale étant donnée qu'un algorithme executes les instructions à la suites. Même si toutes les instructions sont bonnes, elles doivent être ordonnée pour que l'algo fonctionne.

Partie B :
```
    DÉBUT
    LIRE liste_montants_semaine
    LIRE objectif
    total ← 0
    nb_vente ← 0 
    POUR chaque montant DE liste_montants_montant FAIRE
        total ← total + montant
        nb_vente ← nb_vente + 1
    FIN POUR
    SI total >= objectif ALORS
        AFFICHER "Objectif atteint avec un total de " + total + "euros réalisé avec" +nb_ventes + "ventes"
    SINON 
        AFFICHER "Objectif non atteint il manque " + objectif-total + "euros malgré les " +nb_ventes + "ventes et les " + total + "de chiffre d'affaire"
    FIN SI
    AFFICHER total
FIN
```

```mermaid
flowchart TD
    A([Début]) --> B[/Lire liste_montants_semaine/]
    B --> C[total = 0]
    C --> D{Reste-t-il un montant ?}
    D -- Oui --> E[Prendre le montant suivant]
    E --> F[total = total + montant]
    F --> D
    D -- Non --> G[/Lire Objectif/]
    G --> H{Total supérieur ou égal a objectif ?}
    H -- Oui --> I[Objectif accompli]
    H -- Non --> J[Objectif non atteints]
    I --> K[Affiche total + liste_montants_semaine]
    J --> K[Affiche total + liste_montants_semaine]
    K --> L[(Fin)]
```

Tableau de trace :

| Tour | `montant` | Condition (`total > objectif`) | `objectif` | `total` | `nb_ventes` | 
|---|---|---|---|---|---|
| **Initialisation** | — | — | `0` | `0` | `0` |
| **1** | — | — | `300` | `0` | `0` |
| **2** | `45` | Faux | `300` | `45` | `1` |
| **3** | `120` | Faux | `300` | `165` | `2` |
| **4** | `30` | Faux | `300` | `195` | `3` |
| **5** | `80` | Faux | `300` | `275` | `4` |
| **Fin de la boucle** | — | Faux | `300` | `275` | `4` |

Le message qui s'affiche est : Objectif non atteint il manque 25 euros malgré les 4 ventes et les 275 de chiffre d'affaire"

|**Je sais**|**0 à 3**|
|---|---|
|identifier entrées, traitement et sorties|3|
|écrire un pseudo-code avec une condition|3|
|écrire un pseudo-code avec une boucle|3|
|dessiner un logigramme|2|
|faire la trace d'un algorithme|3|