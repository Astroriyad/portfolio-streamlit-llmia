# FICHIER PRINCIPAL : c'est lui qu'on lance avec « streamlit run exercise.py ».
# Streamlit relit ce fichier de haut en bas à chaque clic.
# Ordre : 1) imports  2) fonctions  3) menu et filtres  4) affichage de la page choisie.

# --- 1) IMPORTS : les outils Python, puis mes propres fichiers ---
import hashlib
from io import BytesIO
from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

# Mes autres fichiers : chacun a un seul rôle (calculs, chat, affichage, textes, projets).
from analyse_marketing import analyser_clients, preparer_achats
from chat_marketing import afficher_chat
from presentation import BLEU, DISCRET, ENCRE, afficher_graphique, barres_horizontales, charger_style, grand_resultat, image, nombre, video
from profil_portfolio import proposer_strategies
from projets_alternance import afficher_projets

# Le dossier du projet, pour retrouver le CSV et les images.
DOSSIER = Path(__file__).parent
# Colle ici l'adresse de ton profil LinkedIn entre les guillemets : le lien apparaît alors dans le CV.
LINKEDIN = ""
# Les noms du menu de gauche. PAGES_DONNEES = celles qui utilisent le CSV.
PAGES = ["Accueil", "Projets en alternance", "Dashboard", "Analyse marketing", "Stratégies", "CV & parcours", "Assistant"]
PAGES_DONNEES = ["Dashboard", "Analyse marketing", "Stratégies", "Assistant"]
# Titre de l'onglet du navigateur et page en pleine largeur.
st.set_page_config(page_title="Riyad Mohamed-Ali Toybou, data et marketing", layout="wide")
# Le logo de l'école, en haut à gauche de toutes les pages. Un clic ouvre le site de l'EFREI.
st.logo(str(DOSSIER / "assets" / "logo-efrei.png"), link="https://www.efrei.fr/")
# Le style et les mini animations (assets/style.css). Le numéro de page relance l'animation à chaque page.
# L'écran d'ouverture ne passe qu'une fois : « deja_ouvert » s'en souvient. Recharger la page le relance.
charger_style(PAGES.index(st.session_state.get("navigation", "Accueil")), ouverture="deja_ouvert" not in st.session_state)
st.session_state.deja_ouvert = True


# --- 2) FONCTIONS : des blocs de code qu'on appelle plus bas ---
def aller_a(nom):
    # Les boutons de l'accueil ouvrent une page comme le menu de gauche.
    st.session_state.navigation = nom


def afficher_demo():
    # Petit jeu de données inventé pour montrer une analyse de campagne marketing.
    # Le seed rend l'exemple stable: les chiffres ne changent pas à chaque relance.
    rng = np.random.default_rng(14)
    # 4 canaux avec 3 campagnes chacun = 12 lignes. Tous les chiffres qui suivent sont tirés au hasard.
    canaux = np.repeat(["Instagram", "TikTok", "Google Ads", "E-mail"], 3)
    budgets = rng.integers(100, 400, size=len(canaux))
    clics = (budgets * rng.uniform(5, 14, size=len(canaux))).astype(int)
    taux_conversion = rng.uniform(0.02, 0.075, size=len(canaux))
    conversions = rng.binomial(clics, taux_conversion)
    panier_moyen = rng.uniform(28, 95, size=len(canaux))

    # Un DataFrame est un tableau, comme une feuille Excel.
    campagnes = pd.DataFrame(
        {
            "Canal": canaux,
            "Budget (€)": budgets,
            "Clics": clics,
            "Conversions": conversions,
            "Chiffre d'affaires (€)": (conversions * panier_moyen).round(2),
        }
    )
    # ROAS = argent gagné pour 1 € de pub. Conversion = part des clics qui deviennent un achat.
    campagnes["ROAS"] = campagnes["Chiffre d'affaires (€)"] / campagnes["Budget (€)"]
    campagnes["Conversion (%)"] = campagnes["Conversions"] / campagnes["Clics"] * 100
    # groupby regroupe les 12 campagnes par canal et additionne leurs chiffres.
    resume_campagnes = campagnes.groupby("Canal", as_index=False).agg(
        Budget=("Budget (€)", "sum"),
        Clics=("Clics", "sum"),
        Conversions=("Conversions", "sum"),
        CA=("Chiffre d'affaires (€)", "sum"),
    )
    resume_campagnes["ROAS"] = resume_campagnes["CA"] / resume_campagnes["Budget"]
    resume_campagnes["Conversion (%)"] = resume_campagnes["Conversions"] / resume_campagnes["Clics"] * 100

    st.subheader("Mini analyse marketing")
    st.caption("Exemple pédagogique : campagnes simulées, chiffres générés au hasard et reproductibles.")

    # idxmax donne la ligne qui a le plus grand ROAS.
    meilleur = resume_campagnes.loc[resume_campagnes["ROAS"].idxmax()]
    # Trois colonnes, avec un grand chiffre dans chacune.
    a, b, c = st.columns(3)
    a.metric("Dépense simulée", nombre(campagnes["Budget (€)"].sum()) + " €")
    b.metric("Conversions simulées", nombre(campagnes["Conversions"].sum()))
    c.metric("Meilleur ROAS simulé", meilleur["Canal"])

    # Cette image met côte à côte le chiffre d'affaires et le ROAS par canal.
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.8))
    for ax, colonne, titre, decimales, unite in [
        (axes[0], "CA", "Chiffre d'affaires simulé", 0, " €"),
        (axes[1], "ROAS", "ROAS simulé (CA / budget)", 1, " x"),
    ]:
        barres = ax.bar(resume_campagnes["Canal"], resume_campagnes[colonne], color=BLEU, width=0.5)
        # La valeur est écrite sur la barre, donc pas besoin d'axe vertical.
        ax.bar_label(barres, [nombre(v, decimales).replace("\u202f", " ") + unite for v in resume_campagnes[colonne]],
                     padding=4, color=ENCRE, fontsize=10)
        ax.set_title(titre, loc="left", color=ENCRE, fontsize=12, pad=14)
        ax.set_yticks([])
        ax.tick_params(colors=DISCRET, length=0, labelsize=10)
        for bord in ax.spines.values():
            bord.set_visible(False)
    fig.tight_layout(pad=1.5, w_pad=4)
    st.pyplot(fig)
    plt.close(fig)

    st.write("**Lecture rapide :** le ROAS compare le chiffre d'affaires au budget dépensé. "
             "Dans un vrai cas, il faut aussi vérifier les marges, la période et l'attribution des ventes.")
    # Je laisse seulement les colonnes utiles pour que le tableau reste lisible.
    tableau_demo = resume_campagnes[["Canal", "Budget", "CA", "ROAS"]].rename(
        columns={"Budget": "Budget (€)", "CA": "Chiffre d'affaires (€)"}
    )
    st.dataframe(
        tableau_demo.style.format(
            {"Budget (€)": nombre, "Chiffre d'affaires (€)": nombre, "ROAS": lambda v: nombre(v, 2) + " x"}
        ),
        use_container_width=True,
        hide_index=True,
    )


def afficher_cv():
    # Les faits viennent du CV, sans coordonnées privées.
    st.markdown(
        '<p class="intro">Étudiant en 3e année de Data Marketing & IA à l\'EFREI Paris, en alternance en marketing digital et data. '
        "Je relie le contenu, l'acquisition et l'analyse pour proposer des actions que l'on peut mesurer.</p>",
        unsafe_allow_html=True)

    # Les trois chiffres en haut du CV.
    a, b, c = st.columns(3)
    a.metric("Portée Instagram en alternance", "× 2")
    b.metric("Vues d'une vidéo TikTok chez Weweb", nombre(100000))
    c.metric("Audience chez R Make Up", "× 8")

    st.header("Expériences", anchor=False)
    # Chaque expérience = un poste, des dates et une liste de faits. La boucle les affiche une par une.
    # Pour ajouter une expérience, copier un bloc de la liste et changer le texte.
    for poste, dates, faits in [
        ("Alternant marketing digital et data, marque de meubles sur mesure", "Depuis septembre 2026", [
            "Portée Instagram doublée avec 4 publications par semaine, dont une en 3D.",
            "100 publications analysées pour trouver où le public décroche.",
            "Une campagne Meta Ads, des articles SEO, des suivis sous Power BI et Python.",
        ]),
        ("R Make Up, assistant chef de projet data", "Juillet et août 2026, 6 semaines", [
            "Réservation en ligne mise en place avec Planity.",
            "Premier tableau de bord du salon : 25 % d'annulations, 70 à 80 % des rendez-vous venus d'Instagram.",
            "Deux recommandations chiffrées et une audience multipliée par 8 sur les meilleurs contenus, soit environ 1 000 vues.",
        ]),
        ("Weweb, marketing digital et contenu", "Avril à juillet 2025, 4 mois", [
            "Temps de chargement réduit de 20 %, SEO et parcours du site.",
            "Une vidéo TikTok à 100 000 vues et 100 abonnés gagnés sur un compte client.",
            "Une page Shopify avec ventes complémentaires.",
        ]),
        ("KFC, équipier polyvalent", "Depuis avril 2024", [
            "Plus de 10 nouveaux collègues formés avec des supports que j'ai créés.",
        ]),
    ]:
        gauche, droite = st.columns([1, 2.6], gap="large")
        gauche.caption(dates)
        droite.markdown(f"**{poste}**\n" + "".join(f"\n- {fait}" for fait in faits))

    st.header("Projets d'école et personnels", anchor=False)
    gauche, droite = st.columns(2, gap="large")
    with gauche:
        image("jovial_studio.jpg")
        st.markdown("**Jovial Studio.** Le site et l'identité visuelle, en HTML et CSS. "
                    "[Voir le site](https://jovialstudio.fr/jovialstudio.html)")
    with droite:
        # Le tableau est long : on montre le haut, la mention « données fictives » reste visible.
        image("dashboard_ecole.jpg")
        st.markdown("**Tableau de bord pour une école de formation.** Projet d'équipe sur l'année, je tiens la partie data : "
                    "entonnoir, coût par canal et demandes à rappeler. Les chiffres de l'image sont fictifs.")
    gauche, droite = st.columns(2, gap="large")
    gauche.markdown("**Segmentation de clients.** 1 000 clients classés en Python selon la date, la fréquence et le montant "
                    "de leurs achats (méthode RFM). 20 % ont un fort potentiel de réachat.")
    droite.markdown("**Tourisme en Malaisie.** Un tableau de bord Power BI sur 10 000 profils de voyageurs, "
                    "fait pendant mon semestre à Kuala Lumpur.")

    st.header("Formation et compétences", anchor=False)
    # Même principe : une ligne par rubrique.
    for nom, detail in [
        ("Formation", "EFREI Paris, Bachelor Data Marketing & IA, depuis 2024. Asia Pacific University à Kuala Lumpur, programme international, avril 2026."),
        ("Marketing", "SEO, Meta Ads, Google Ads, newsletters, Instagram, TikTok, Pinterest."),
        ("Data", "Power BI, GA4, Excel, Python, R, Shopify, WordPress, HubSpot, Notion."),
        ("Création", "Photoshop, Illustrator, Blender, montage vidéo."),
        ("Langues", "Français, anglais C2, espagnol B2."),
        ("À côté", "Basket, économie, cinéma."),
    ]:
        gauche, droite = st.columns([1, 2.6], gap="large")
        gauche.markdown(f"**{nom}**")
        droite.write(detail)
    st.header("Contact", anchor=False)
    # Pas d'e-mail ni de téléphone ici : seulement des liens publics.
    liens = ["[Jovial Studio, mon site](https://jovialstudio.fr/jovialstudio.html)"]
    if LINKEDIN:
        liens.append(f"[LinkedIn]({LINKEDIN})")
    st.markdown(" · ".join(liens))
    st.caption("Résultats professionnels déclarés dans mon CV. Ce portfolio est fait avec Python, Pandas, Plotly, Matplotlib, Streamlit et Ollama.")


# Une source et des filtres communs : dashboard, analyse, stratégies et chat restent alignés.
# --- 3) MENU ET FILTRES : la barre de gauche ---
st.sidebar.markdown("**Riyad Mohamed-Ali Toybou**  \nData, marketing et IA")
# « page » contient le nom de la page choisie dans le menu.
page = st.sidebar.radio("Navigation", PAGES, key="navigation", label_visibility="collapsed")
# Le module et le professeur, demandés pour le rendu.
st.sidebar.caption("Module : LLMs & IA au service du marketing  \nProfesseur : Mano Joseph MATHEW  \nEFREI, Bachelor 3, 2026-2027")
st.sidebar.divider()
# Les filtres restent toujours actifs, mais ils ne s'ouvrent que sur les pages qui s'en servent.
panneau = st.sidebar.expander("Données Retail et filtres", expanded=page in PAGES_DONNEES)
# On peut importer son propre CSV. Sinon, on prend le dataset d'exemple retail_streamlit_1000.csv.
fichier = panneau.file_uploader("Importer un CSV (facultatif)", type=["csv"])
nom_source = fichier.name if fichier else "retail_streamlit_1000.csv"
# « brut » = le CSV tel quel. « vue » = les achats après les filtres.
vue = pd.DataFrame()
brut = pd.DataFrame()
resultats, contexte, empreinte = None, {}, "selection-indisponible"
erreur_donnees = None
# try / except : si le CSV a un problème, on affiche un message au lieu de planter.
try:
    contenu = fichier.getvalue() if fichier else (DOSSIER / nom_source).read_bytes()
    source_id = hashlib.sha256(contenu).hexdigest()[:12]
    brut = pd.read_csv(BytesIO(contenu), sep=None, engine="python", encoding="utf-8-sig")
    brut.columns = brut.columns.str.strip()
    # On nettoie le CSV (fonction écrite dans analyse_marketing.py).
    achats = preparer_achats(brut)
    exclus = len(brut) - len(achats)
    panneau.caption(f"{nom_source} · {len(brut)} lignes")
    panneau.caption(f"{exclus} lignes non exploitables ou annulées exclues des calculs.")
    debut, fin = achats.InvoiceDate.min().date(), achats.InvoiceDate.max().date()
    periode = panneau.date_input("Période des achats", (debut, fin), min_value=debut, max_value=fin,
                                   format="DD/MM/YYYY", key="periode_" + source_id)
    if len(periode) != 2:
        raise ValueError("Choisis une date de début et une date de fin.")
    # Filtre 1 : on garde seulement les achats entre les deux dates.
    vue = achats[achats.InvoiceDate.dt.date.between(periode[0], periode[1])].copy()
    pays_choisis = []
    # Filtre 2 : on garde seulement les pays choisis.
    if "Country" in achats:
        achats["Country"] = achats["Country"].fillna("Non renseigné").astype(str)
        vue["Country"] = vue["Country"].fillna("Non renseigné").astype(str)
        pays = sorted(achats.Country.unique())
        pays_choisis = panneau.multiselect("Pays", pays, default=pays, key="pays_" + source_id)
        vue = vue[vue.Country.isin(pays_choisis)]
    if vue.empty:
        raise ValueError("Aucun achat dans cette sélection. Élargis la période ou sélectionne un pays.")
    # Les calculs : « resultats » = le tableau de constats, « contexte » = les chiffres clés.
    resultats, contexte = analyser_clients(vue)
    contexte["source"] = nom_source
    contexte["filtres"] = {"debut": str(periode[0]), "fin": str(periode[1]), "pays": pays_choisis}
    # Une empreinte identifie la sélection : si elle change, le chat repart de zéro.
    empreinte = hashlib.sha256((nom_source + vue.to_csv(index=False)).encode()).hexdigest()
except (ValueError, pd.errors.ParserError, UnicodeError, OSError) as erreur:
    erreur_donnees = str(erreur)
    resultats, contexte, empreinte = None, {}, "selection-indisponible"
    panneau.warning(erreur_donnees)

# Le grand titre affiché en haut de chaque page.
TITRES = {
    "Dashboard": "Les ventes en un regard",
    "Analyse marketing": "Ce que disent les achats",
    "Stratégies": "Des tests à mener, avec leur preuve",
    "CV & parcours": "Riyad Mohamed-Ali Toybou",
    "Assistant": "Poser une question au portfolio",
}
if page in TITRES:
    st.title(TITRES[page])
if contexte and page in PAGES_DONNEES:
    st.caption(f"{nom_source} · {nombre(len(vue))} lignes · achats du {contexte['debut']:%d/%m/%Y} au {contexte['fin']:%d/%m/%Y}")

# --- 4) AFFICHAGE : if / elif montre une seule page, celle du menu ---

# PAGE ACCUEIL
if page == "Accueil":
    st.title("Je crée du contenu, je mesure ce qu'il fait, et je garde ce qui marche.")
    st.markdown(
        '<p class="intro">Je suis Riyad, étudiant en 3e année de Data Marketing & IA à l\'EFREI et alternant en marketing digital '
        "pour une marque de meubles sur mesure.</p>", unsafe_allow_html=True)
    gauche, droite, _ = st.columns([1.2, 1.2, 1.6])
    gauche.button("Voir mes projets", type="primary", use_container_width=True, on_click=aller_a, args=("Projets en alternance",))
    droite.button("Lire mon parcours", use_container_width=True, on_click=aller_a, args=("CV & parcours",))

    st.write("")
    grand, petit = st.columns([2.75, 1], gap="medium")
    with grand:
        video("page_de_video.mp4", debut=7)
        st.caption("Page escalier pour l'Allemagne, maquette de décembre 2026")
    with petit:
        video("story_avent_j10.mp4")
        st.caption("Story du calendrier de l'Avent")

    st.write("")
    # Mes trois chiffres clés. Pour en changer un, modifier le texte ou le nombre ici.
    a, b, c = st.columns(3, gap="medium")
    a.metric("Vues Instagram d'un Reel en 72 heures", nombre(10800))
    a.caption("J'en avais prévu 400.")
    b.metric("Portée Instagram en alternance", "× 2")
    b.caption("Avec 4 publications par semaine.")
    c.metric("Vues d'une vidéo TikTok", nombre(100000))
    c.caption("Pour un compte client de Weweb.")

    st.write("")
    grand_resultat()
    st.markdown('<hr class="separe">', unsafe_allow_html=True)
    st.header("Une analyse à essayer en direct", anchor=False)
    st.write("Le reste du portfolio est un exercice complet sur 1 000 lignes de ventes. On filtre par date et par pays, "
             "puis les chiffres, les constats, les stratégies et l'assistant suivent le même choix.")
    for colonne, nom in zip(st.columns(4), PAGES_DONNEES):
        colonne.button(nom, use_container_width=True, on_click=aller_a, args=(nom,), key="ouvrir_" + nom)
    st.caption("Fichier pédagogique dont l'origine n'est pas documentée. Les recommandations sont des tests à mener.")
    # Un expander est un bloc qu'on ouvre en cliquant.
    with st.expander("Dataset démo, une analyse en image"):
        afficher_demo()
    with st.expander("Consignes et prompts du projet"):
        st.markdown((DOSSIER / "PROMPT_PROJET.md").read_text(encoding="utf-8"))
        st.download_button("Télécharger les prompts", (DOSSIER / "PROMPTS_ATELIER.md").read_text(encoding="utf-8"), "PROMPTS_ATELIER.md", "text/markdown")

# Si le CSV est vide ou illisible, ces trois pages affichent un message.
elif page in ["Dashboard", "Analyse marketing", "Stratégies"] and resultats is None:
    st.info(erreur_donnees or "Charge un CSV compatible pour afficher les résultats.")
    st.caption("Colonnes nécessaires : CustomerID, InvoiceNo, InvoiceDate, Quantity, UnitPrice, Description. Country est facultative.")

# PAGE DASHBOARD : les chiffres et les graphiques des ventes.
elif page == "Dashboard":
    a, b, c, d = st.columns(4)
    a.metric("CA des achats", nombre(contexte["ca"]))
    b.metric("Commandes", nombre(contexte["commandes"]))
    c.metric("Clients", nombre(contexte["clients"]))
    d.metric("Panier moyen", nombre(contexte["ca"] / contexte["commandes"], 2))
    st.caption("Montants dans la devise du fichier, non précisée. CA des achats retenus : les retours exclus ne sont pas déduits. Une commande peut avoir plusieurs lignes.")
    # Courbe : on additionne les ventes (CA) de chaque mois.
    mensuel = vue.groupby(vue.InvoiceDate.dt.strftime("%Y-%m"))["CA"].sum().reset_index()
    sommet = mensuel.loc[mensuel["CA"].idxmax()]
    courbe = px.line(mensuel, x="InvoiceDate", y="CA", markers=True,
                     title=f"CA par mois : le plus haut est {sommet['InvoiceDate'][5:]}/{sommet['InvoiceDate'][:4]}, avec {nombre(sommet['CA'])}",
                     labels={"InvoiceDate": "", "CA": "CA des achats"})
    courbe.update_traces(line=dict(width=2, color=BLEU), marker=dict(size=8), hovertemplate="%{x|%m/%Y} : %{y:,.0f}<extra></extra>")
    courbe.update_xaxes(type="date", tickformat="%m/%Y", showgrid=False)
    courbe.update_yaxes(rangemode="tozero", tickformat=",.0f")
    afficher_graphique(courbe)
    st.caption("Les mois sans ligne ne sont pas représentés. Les mois en bord de sélection peuvent être incomplets ; cela ne démontre pas une saisonnalité.")
    gauche, droite = st.columns(2, gap="large")
    with gauche:
        # nlargest(10) garde les 10 premiers.
        produits = vue.groupby("Description")["Quantity"].sum().nlargest(10).sort_values().reset_index()
        if not produits.empty:
            barres_horizontales(produits, "Quantity", "Description", "Produits les plus achetés, en unités")
    with droite:
        if "Country" in vue:
            pays = vue.groupby("Country")["CA"].sum().nlargest(10).sort_values().reset_index()
            barres_horizontales(pays, "CA", "Country", "CA par pays")
        else:
            st.info("La colonne Country est absente : aucune répartition géographique n'est déduite.")
    # La carte s'affiche seulement si le CSV contient des coordonnées.
    if {"latitude", "longitude"}.issubset(vue.columns):
        with st.expander("Carte des localisations présentes dans le fichier"):
            positions = vue[["latitude", "longitude"]].apply(pd.to_numeric, errors="coerce").dropna().drop_duplicates()
            positions = positions[positions.latitude.between(-90,90) & positions.longitude.between(-180,180)]
            if not positions.empty:
                st.map(positions)
            st.caption("Points géographiques du fichier ; ils ne représentent pas des adresses individuelles ni des volumes.")
    with st.expander("Aperçu et qualité du CSV"):
        contacts = [c for c in brut.columns if c.lower() in {"name", "email", "phone", "linkedin"}]
        st.write("Colonnes de contact détectées : " + (", ".join(contacts) if contacts else "aucune"))
        st.dataframe(vue.drop(columns=contacts, errors="ignore").head(10), use_container_width=True, hide_index=True)
        st.caption(f"{int(brut.duplicated().sum())} doublons exacts dans le fichier brut, conservés car leur statut métier n'est pas établi. Les coordonnées de contact sont masquées.")

# PAGE ANALYSE : les types de clients et le tableau de constats demandé par le cours.
elif page == "Analyse marketing":
    a, b, c = st.columns(3)
    a.metric("Clients à une commande", contexte["clients"] - contexte["repetent"])
    b.metric("Clients à plusieurs commandes", contexte["repetent"])
    c.metric("Inactifs selon le seuil", contexte["inactifs"])
    st.caption("Fréquence et récence sur la sélection. Inactivité : 90 jours sans achat à la dernière date observée, pas un abandon confirmé.")
    segments = pd.DataFrame({"Segment": ["Une commande", "Au moins deux commandes"],
                             "Clients": [contexte["clients"] - contexte["repetent"], contexte["repetent"]]})
    part = contexte["repetent"] / contexte["clients"]
    barres_horizontales(segments, "Clients", "Segment", f"{nombre(part * 100)} % des clients ont commandé au moins deux fois", hauteur=220)
    st.dataframe(resultats, use_container_width=True, hide_index=True)
    # Chaque constat a un numéro (F1, F2…). Le chatbot cite ces mêmes numéros.
    for i, ligne in enumerate(resultats.to_dict("records")):
        with st.expander(f"[F{i + 1}] {ligne['Finding']}"):
            st.write("**Preuve :** " + ligne["Evidence"])
            st.write("**Interprétation :** " + ligne["Marketing implication"])
            st.write("**Action à tester :** " + ligne["Recommended action"])
    st.caption("Forte valeur = environ 20 % des clients classés par CA. Les profils démographiques, marges, causes des variations et préférences individuelles ne sont pas établis par ces données.")
    st.download_button("Télécharger l'analyse", resultats.to_csv(index=False).encode("utf-8-sig"), "analyse_marketing.csv", "text/csv")

# PAGE STRATÉGIES : des idées d'actions, chacune reliée à un constat.
elif page == "Stratégies":
    st.caption("Les segments peuvent se recouper. Dédupliquer les cibles avant tout test ; aucun canal de contact, budget ou gain attendu n'est supposé disponible.")
    for strategie in proposer_strategies(resultats):
        with st.expander(strategie["titre"], expanded=True):
            st.write("**Preuve :** " + strategie["preuve"])
            st.write("**Cible proposée :** " + strategie["cible"])
            st.write("**Action :** " + strategie["action"])
            st.write("**Mesure du succès :** " + strategie["mesure"])
            st.caption("Priorité proposée : " + strategie["priorite"])
    plans = pd.DataFrame(proposer_strategies(resultats))
    st.download_button("Télécharger les stratégies", plans.to_csv(index=False).encode("utf-8-sig"), "strategies_marketing.csv", "text/csv")

# PAGE PROJETS : tout le contenu est dans projets_alternance.py.
elif page == "Projets en alternance":
    afficher_projets()

# PAGE CV : la fonction est définie plus haut dans ce fichier.
elif page == "CV & parcours":
    afficher_cv()

# PAGE ASSISTANT : le chatbot, écrit dans chat_marketing.py.
elif page == "Assistant":
    if resultats is None:
        st.info("L'analyse du CSV est indisponible pour cette sélection. Le chat peut toujours présenter mon CV et mes projets.")
    afficher_chat(resultats, contexte, empreinte)
    with st.expander("Le prompt du projet, méthode du cours"):
        st.markdown((DOSSIER / "PROMPT_PROJET.md").read_text(encoding="utf-8"))
        st.download_button("Télécharger les prompts de l'atelier", (DOSSIER / "PROMPTS_ATELIER.md").read_text(encoding="utf-8"), "PROMPTS_ATELIER.md", "text/markdown")
