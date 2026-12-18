"""Petits outils d'affichage partagés par toutes les pages."""

import inspect
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st

DOSSIER = Path(__file__).parent
IMAGES = DOSSIER / "assets" / "projets"

# Les couleurs du site, écrites une seule fois. Changer BLEU change les graphiques.
BLEU = "#1d5fc4"
GRIS = "#b9b6b0"  # Barres de comparaison : elles restent derrière le résultat à lire.
ENCRE = "#1c1a17"
DISCRET = "#6b6761"
POLICE = '-apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif'


def nombre(valeur, decimales=0):
    # Écriture française : 12 345,60 au lieu de 12,345.60.
    texte = f"{valeur:,.{decimales}f}"
    return texte.replace(",", "\u202f").replace(".", ",")


# Applique le fichier de style assets/style.css.
def charger_style(numero_page=0, ouverture=False):
    css = (DOSSIER / "assets" / "style.css").read_text(encoding="utf-8")
    # Un nom d'animation différent par page : le navigateur la rejoue quand on change de page.
    css = css.replace("-PAGE", f"-{numero_page}")
    # Grosse animation 1 : l'écran d'ouverture, ajouté seulement au premier chargement.
    rideau = ('\n\n<div class="ouverture" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i>'
              '<div class="ouverture-nom"><span><b>Riyad</b></span><span><b>Mohamed-Ali Toybou</b></span>'
              '<span class="petit"><b>Data, marketing et IA</b></span></div></div>') if ouverture else ""
    st.markdown(f"<style>{css}</style>{rideau}", unsafe_allow_html=True)


def grand_resultat():
    # Grosse animation 2 : le compteur monte et la barre grandit pendant qu'on descend dans la page.
    # Les deux barres sont à la même échelle : 400 / 10 800 = 3,7 % de la largeur.
    # Les valeurs se changent ici (texte) et dans assets/style.css (--vues et .barre-prevue).
    st.markdown(
        '<div class="resultat"><div class="resultat-titre">J\'avais prévu 400 vues. Ce Reel en a fait 10\u202f800 en 72 heures.</div>'
        '<div class="compteur" aria-hidden="true"></div>'
        '<div class="barre-nom">Vues obtenues</div><div class="barre barre-obtenue"></div>'
        '<div class="barre-nom">Vues prévues</div><div class="barre barre-prevue"></div></div>',
        unsafe_allow_html=True)


def afficher_graphique(figure, hauteur=360):
    # Même présentation pour tous les graphiques : une couleur, une grille légère.
    # Le titre est un texte normal au-dessus du graphique : il passe à la ligne sur téléphone.
    if figure.layout.title.text:
        st.markdown(f"**{figure.layout.title.text}**")
    figure.update_layout(
        margin=dict(l=10, r=30, t=10, b=10), height=hauteur - 42, colorway=[BLEU],
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=DISCRET, size=13, family=POLICE), showlegend=False, separators=", ",
        title=dict(text=""),
        hoverlabel=dict(bgcolor="#fff", font=dict(color=ENCRE)), bargap=0.38,
    )
    figure.update_xaxes(gridcolor="#eceae6", zeroline=False)
    figure.update_yaxes(gridcolor="#eceae6", zeroline=False)
    st.plotly_chart(figure, use_container_width=True, config={"displayModeBar": False})


# Un graphique en barres, réutilisé par plusieurs pages.
def barres_horizontales(tableau, valeur, nom, titre, couleurs=BLEU, textes=None, hauteur=360):
    # La valeur est écrite au bout de chaque barre : l'axe des chiffres devient inutile.
    textes = textes or [nombre(v) for v in tableau[valeur]]
    figure = go.Figure(go.Bar(
        x=tableau[valeur], y=tableau[nom], orientation="h", marker_color=couleurs,
        text=textes, textposition="outside", cliponaxis=False, textfont=dict(color=ENCRE),
        hovertemplate="%{y} : %{text}<extra></extra>",
    ))
    figure.update_layout(title=titre)
    figure.update_xaxes(visible=False, range=[0, float(tableau[valeur].max()) * 1.18])
    figure.update_yaxes(showgrid=False, ticksuffix="  ", automargin=True)
    afficher_graphique(figure, hauteur)


def video(nom, son=False, debut=0):
    # Les boucles muettes démarrent seules ; les Reels avec du son attendent un clic.
    # Le début choisi évite un écran blanc quand la vidéo est à l'arrêt.
    st.video(str(IMAGES / nom), start_time=debut, loop=True, autoplay=not son, muted=not son)


def image(nom, legende=None):
    # Le nom de ce réglage a changé entre les versions de Streamlit : on prend celui qui existe.
    reglages = inspect.signature(st.image).parameters
    largeur = "use_container_width" if "use_container_width" in reglages else "use_column_width"
    st.image(str(IMAGES / nom), caption=legende, **{largeur: True})
