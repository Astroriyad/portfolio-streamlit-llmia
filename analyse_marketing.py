# LES CALCULS : ce fichier nettoie le CSV et calcule les constats avec Pandas.
# Aucune IA ici : chaque chiffre vient du fichier.

import math
import pandas as pd

from presentation import nombre


def preparer_achats(donnees):
    """Même préparation pour le dashboard et l'analyse : les chiffres restent cohérents."""
    # Les colonnes obligatoires. S'il en manque une, on s'arrête avec un message clair.
    requis = {"CustomerID", "InvoiceNo", "InvoiceDate", "Quantity", "UnitPrice", "Description"}
    manquantes = requis - set(donnees.columns)
    if manquantes:
        raise ValueError("Colonnes nécessaires : " + ", ".join(sorted(manquantes)))

    # On travaille sur une copie : le CSV d'origine reste intact.
    achats = donnees.copy()
    # On transforme les cases vides, les dates et les nombres en valeurs que Pandas comprend.
    # errors="coerce" : une valeur illisible devient vide.
    for colonne in ["CustomerID", "InvoiceNo"]:
        achats[colonne] = achats[colonne].replace(r"^\s*$", pd.NA, regex=True)
    achats["InvoiceDate"] = pd.to_datetime(achats["InvoiceDate"], errors="coerce", utc=True)
    for colonne in ["Quantity", "UnitPrice"]:
        achats[colonne] = pd.to_numeric(achats[colonne], errors="coerce")
        achats[colonne] = achats[colonne].replace([float("inf"), -float("inf")], float("nan"))
    # On enlève les lignes incomplètes.
    achats = achats.dropna(subset=["CustomerID", "InvoiceNo", "InvoiceDate", "Quantity", "UnitPrice"])
    # On enlève les quantités ou prix à zéro, et les factures annulées (leur numéro commence par C).
    achats = achats[
        (achats["Quantity"] > 0) & (achats["UnitPrice"] > 0)
        & ~achats["InvoiceNo"].astype(str).str.upper().str.startswith("C")
    ].copy()
    if achats.empty:
        raise ValueError("Aucun achat exploitable : vérifier les dates, les clients et les montants.")
    # CA (chiffre d'affaires) d'une ligne = quantité x prix.
    achats["CA"] = achats["Quantity"] * achats["UnitPrice"]
    return achats


def analyser_clients(donnees):
    """Retourne des constats calculés, sans appeler une IA ni inventer de profils."""
    achats = preparer_achats(donnees)

    # La récence part de la dernière date du fichier, pas de la date d'aujourd'hui.
    reference = achats["InvoiceDate"].max()
    # Une ligne par client : nombre de commandes, total dépensé, date du dernier achat.
    # C'est la méthode RFM : récence, fréquence, montant.
    clients = achats.groupby("CustomerID").agg(
        commandes=("InvoiceNo", "nunique"), ca=("CA", "sum"), derniere=("InvoiceDate", "max")
    )
    clients["recence"] = (reference - clients["derniere"]).dt.days
    total = len(clients)
    ca = achats["CA"].sum()
    # Les clients qui ont commandé au moins deux fois.
    repetent = int((clients["commandes"] >= 2).sum())
    commandes = achats.groupby(["CustomerID", "InvoiceNo"])["CA"].sum()
    # « vip » = les 20 % de clients qui ont le plus dépensé.
    vip = clients.nlargest(max(1, math.ceil(total * 0.2)), "ca")
    seuil = 90  # Hypothèse de travail : 90 jours sans achat, à adapter au métier.
    inactifs = clients[clients["recence"] >= seuil]
    lignes = []

    # Petit raccourci : ajoute une ligne au tableau final.
    # Ici commencent les constats. Chacun a : constat, preuve, conséquence, action, priorité.
    def ajouter(constat, preuve, implication, action, priorite):
        lignes.append([constat, preuve, implication, action, priorite])

    ajouter(
        "Segments selon les achats observés",
        f"{repetent}/{total} clients ont au moins 2 commandes ; {total - repetent} en ont une seule.",
        "Les parcours de fidélisation peuvent tenir compte de la fréquence observée.",
        "Tester un parcours deuxième achat pour les clients à commande unique et un parcours fidélité pour les autres.",
        "Haute",
    )
    ajouter(
        "Comportement d'achat",
        f"{len(commandes)} commandes ; panier moyen {nombre(commandes.mean(), 2)}, médian {nombre(commandes.median(), 2)} (devise du fichier).",
        "Ces paniers donnent une base de comparaison pour les futurs essais.",
        "Tester une offre groupée ; comparer panier et marge à un groupe témoin avant de la généraliser.",
        "Moyenne",
    )
    ajouter(
        "Clients à forte valeur observée",
        f"Les {len(vip)} clients aux montants les plus élevés (environ 20 %) représentent {nombre(100 * vip.ca.sum() / ca, 1)} % du CA d'achats retenu.",
        "Le chiffre d'affaires est concentré à ce niveau ; il ne mesure pas la rentabilité ni la valeur future.",
        "Tester un suivi fidélité dédié à ce groupe et mesurer son réachat.",
        "Haute",
    )
    ajouter(
        "Indicateur d'inactivité : hypothèse de 90 jours",
        f"{len(inactifs)}/{total} clients sans achat depuis au moins 90 jours au {reference:%d/%m/%Y}.",
        "Ce seuil signale une inactivité dans l'échantillon, pas un abandon confirmé.",
        "Vérifier la couverture historique et le cycle d'achat avant de tester une relance." if len(inactifs) else "Étendre l'historique avant de conclure sur le churn ; aucun client ne dépasse ce seuil ici.",
        "À valider",
    )
    # Le produit le plus vendu, en nombre d'unités.
    produits = achats.groupby("Description").agg(unites=("Quantity", "sum"), ca=("CA", "sum"))
    if not produits.empty:
        produit = produits["unites"].idxmax()
        ajouter(
            "Produit le plus acheté en volume",
            f"{produit} : {produits.loc[produit, 'unites']:g} unités, soit {nombre(100 * produits.loc[produit, 'unites'] / achats.Quantity.sum(), 1)} % des unités retenues.",
            "Les ventes observées suggèrent un intérêt ; elles ne prouvent pas une préférence individuelle.",
            "Tester la mise en avant de ce produit et suivre conversion, stock et marge.",
            "Moyenne",
        )
    # Un client à forte valeur devenu inactif est une cible possible, pas une garantie de conversion.
    cible = vip[vip["recence"] >= seuil]
    ajouter(
        "Opportunité de campagne de réactivation",
        f"{len(cible)} clients cumulent appartenance au groupe forte valeur et au moins 90 jours sans achat.",
        "Ce croisement permet de délimiter un test de réactivation." if len(cible) else "L'échantillon ne fournit aucune cible pour ce test précis.",
        "Tester une relance sur les contacts éligibles, avec un groupe témoin ; mesurer le réachat incrémental." if len(cible) else "Privilégier le test de deuxième achat et recueillir davantage d'historique.",
        "À valider" if len(cible) else "Basse",
    )
    # Une hausse observée ne prouve pas l'effet d'une campagne : on décrit seulement le fichier.
    mensuel = achats.groupby(achats["InvoiceDate"].dt.strftime("%Y-%m"))["CA"].sum()
    mois = mensuel.idxmax()
    ajouter("Mois au CA observé le plus élevé",
            f"{mois} : {nombre(mensuel.loc[mois], 2)} de CA d'achats (devise du fichier), sur {len(mensuel)} mois avec des achats.",
            "Le volume observé varie selon les mois ; leur couverture peut être partielle.",
            "Comparer des périodes complètes avant de planifier le calendrier marketing.", "Moyenne")
    # Le pays qui rapporte le plus, si la colonne existe.
    if "Country" in achats and achats["Country"].notna().any():
        pays = achats.dropna(subset=["Country"]).groupby("Country")["CA"].sum()
        premier = pays.idxmax()
        ajouter("Répartition géographique des achats",
                f"{premier} représente {nombre(pays.loc[premier], 2)}, soit {nombre(100 * pays.loc[premier] / ca, 1)} % du CA retenu.",
                "Country décrit une localisation liée à la transaction, pas une nationalité ni une préférence culturelle.",
                "Vérifier le marché desservi et les coûts avant de tester une campagne localisée.", "À valider")
    # Les titres du tableau restent en anglais : c'est le format demandé par le cours.
    tableau = pd.DataFrame(lignes, columns=["Finding", "Evidence", "Marketing implication", "Recommended action", "Priority"])
    # Les chiffres clés, réutilisés par le dashboard et le chatbot.
    contexte = {
        "lignes_retenues": len(achats), "lignes_exclues": len(donnees) - len(achats),
        "clients": total, "debut": achats["InvoiceDate"].min(), "fin": reference,
        "commandes": len(commandes), "ca": float(ca), "repetent": repetent,
        "inactifs": len(inactifs), "vip": len(vip), "vip_inactifs": len(cible),
        # Les totaux du dashboard, pour que le chatbot puisse en parler. Aucun client n'y figure.
        "unites_par_produit": {str(nom): float(v) for nom, v in produits["unites"].nlargest(10).items()},
        "ca_par_mois": {nom: round(float(v), 2) for nom, v in mensuel.items()},
        "ca_par_pays": {},
    }
    if "Country" in achats:
        pays = achats.groupby("Country")["CA"].sum().nlargest(10)
        contexte["ca_par_pays"] = {str(nom): round(float(v), 2) for nom, v in pays.items()}
    return tableau, contexte
