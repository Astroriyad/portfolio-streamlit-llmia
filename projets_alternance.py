"""Page des projets menés en alternance. Le nom de l'entreprise n'est pas affiché."""

# Une fonction par projet. Pour en retirer un, effacer son appel dans afficher_projets(), tout en bas.
# st.columns = colonnes côte à côte, video() et image() viennent de presentation.py.

import streamlit as st

from presentation import image, nombre, video


# Le haut de chaque projet : un trait, le titre et le statut (publié, en cours…).
def ouvrir_projet(titre, ancre, statut, premier=False):
    if not premier:
        st.markdown('<hr class="separe">', unsafe_allow_html=True)
    st.header(titre, anchor=ancre)
    st.markdown(f'<p class="statut">{statut}</p>', unsafe_allow_html=True)


# PROJET 1 : la page escalier pour l'Allemagne.
def projet_page_allemande():
    ouvrir_projet("Une page escalier repensée pour l'Allemagne", "page-allemande",
                  "Maquette terminée, pas encore en ligne · décembre 2026", premier=True)
    video("page_de_video.mp4", debut=9)
    st.caption("La vidéo d'ouverture de la page : 20 secondes en 3D, faites sous Blender.")
    gauche, droite = st.columns(2, gap="large")
    with gauche:
        st.markdown(
            "**L'objectif.** Vendre un escalier avec rangement à des Allemands, avec leurs mots et leurs habitudes d'achat.")
        st.markdown(
            "**Ce que j'ai fait.** Un audit de la page, les mots que Google propose aux Allemands, "
            "une étude des concurrents, puis une maquette complète en 12 blocs.")
    with droite:
        st.markdown(
            "**Le choix principal.** Le titre devient « Treppe mit Stauraum nach Maß », "
            "un escalier avec rangement sur mesure. Il reprend des mots que Google propose et annonce le rangement.")
        st.markdown(
            "**La suite.** Une relecture par une personne de langue allemande, puis la mise en ligne et la mesure.")
    image("page_de_apres.jpg", "Le haut de la nouvelle page.")
    gauche, droite = st.columns(2, gap="medium")
    with gauche:
        image("page_de_3d.jpg", "Un escalier à faire tourner, détail par détail.")
    with droite:
        image("page_de_modeles.jpg", "Les modèles à adapter, filtrés par usage.")


# PROJET 2 : la page Facebook allemande.
def projet_facebook_allemand():
    ouvrir_projet("Une page Facebook pour le marché allemand", "facebook-allemagne",
                  "En cours · objectif fin janvier 2027")
    gauche, droite = st.columns(2, gap="large")
    with gauche:
        st.markdown("**Le public.** Des Allemands de plus de 45 ans, donc la page vouvoie.")
        st.markdown("**Ce que j'ai fait.** La photo de couverture est posée et la description est prête à publier.")
    with droite:
        st.markdown(
            "**Le texte proposé.** « Stauraum nach Maß für Dachschräge, Nische & Treppe. "
            "Online selbst planen, millimetergenau gefertigt. »")
        st.caption("Du rangement sur mesure pour sous-pente, niche et escalier. À dessiner en ligne, fabriqué au millimètre.")
        st.markdown("**La suite.** Une page complète et 4 Reels d'ici fin janvier.")


# PROJET 3 : les deux Reels et leurs chiffres.
def projet_reels():
    ouvrir_projet("Un Reel a marché. J'ai cherché pourquoi, puis recommencé.", "reels",
                  "Publiés sur Instagram et Facebook · novembre et décembre 2026")
    texte, vinyles, jeux = st.columns([2, 1, 1], gap="medium")
    with texte:
        st.markdown(
            "**Le déclic.** Mon Reel sur les vinyles atteint 6 224 vues. Après l'accroche, 68 % des gens restent.")
        st.markdown(
            "**L'hypothèse.** Un objet connu qui ne rentre pas, une réponse dans les 3 premières secondes, "
            "et une fin qui relance le début.")
        st.markdown(
            "**Le test.** « Ça rentre pas », avec une boîte de jeu. Je le raccourcis de 15 à 10 secondes "
            "et la part regardée passe de 26 à 50 % sur Facebook.")
        st.markdown("**Le résultat.** 10 800 vues sur Instagram en 72 heures. J'en avais prévu 400.")
    with vinyles:
        video("reel_vinyles.mp4", son=True)
        st.caption("Vinyles, 17 novembre")
    with jeux:
        video("reel_ca_rentre_pas.mp4", son=True)
        st.caption("Ça rentre pas, 12 décembre")
    st.write("")
    a, b, c = st.columns(3, gap="medium")
    a.metric("Vues Instagram, « Ça rentre pas »", nombre(10800))
    a.caption("En 72 heures, pour 400 prévues.")
    b.metric("Vues Instagram, « Vinyles »", nombre(6224))
    b.caption("Relevé du 9 décembre, sortie le 17 novembre.")
    c.metric("Part regardée après le nouveau montage", "50 %")
    c.caption("Contre 26 % avant, sur Facebook.")
    st.caption("Ce sont mes deux meilleurs Reels, pas une moyenne. Le second reprend la recette du premier.")


# PROJET 4 : les stories 3D de l'Avent.
def projet_calendrier():
    ouvrir_projet("Un calendrier de l'Avent en stories 3D", "calendrier",
                  "En cours · une story par jour en décembre 2026")
    texte, j10, j12, noel = st.columns([1.5, 1, 1, 1], gap="medium")
    with texte:
        st.markdown(
            "**L'idée.** Chaque jour, un vrai meuble sur mesure est reconstruit en 3D. "
            "La story se termine sur la vraie photo du meuble, dans sa pièce.")
        st.markdown(
            "**Ce que j'ai fait.** Le scénario, les scènes sous Blender, le montage et le format vertical.")
    with j10:
        video("story_avent_j10.mp4", debut=4)
        st.caption("Jour 10, la bibliothèque")
    with j12:
        video("story_avent_j12.mp4")
        st.caption("Jour 12, l'atelier")
    with noel:
        image("reel_noel.jpg")
        st.caption("Reel de Noël « 3 meubles. 3 pièges. », terminé, pas encore publié")


# PROJET 5 : le carrousel sur l'IA.
def projet_ia():
    ouvrir_projet("Décrire son meuble à une IA, et le voir en 3D", "contenus-ia",
                  "Proposés en décembre 2026, pas encore publiés")
    gauche, droite = st.columns([1, 1.9], gap="large")
    with gauche:
        st.markdown(
            "**Le sujet.** Le configurateur de la marque se branche à ChatGPT, Claude et Mistral. "
            "On décrit son meuble, il apparaît en 3D.")
        st.markdown(
            "**Ce que j'ai fait.** Un carrousel de 7 pages et un Reel de 14 secondes. "
            "Le mot technique n'apparaît jamais : on voit une phrase, puis un meuble.")
    with droite:
        for colonne, page in zip(st.columns(3, gap="small"), (1, 3, 5)):
            with colonne:
                image(f"carrousel_ia_{page}.jpg")
        st.caption("Trois pages du carrousel. Les passages « extrait réel » viennent de vraies conversations.")


# PROJET 6 : le suivi des visites et Pinterest.
def projet_mesure():
    ouvrir_projet("Savoir d'où viennent les visites", "mesure",
                  "En place · un point chaque vendredi")
    gauche, droite = st.columns([1, 1.25], gap="large")
    with gauche:
        st.markdown(
            "**Le problème.** Sans lien marqué, une visite depuis Instagram ressemble à toutes les autres.")
        st.markdown(
            "**Ce que j'ai fait.** Une même règle pour nommer tous les liens, un bilan par semaine, "
            "et un planning Pinterest de 2 épingles par jour.")
        st.markdown(
            "**Ce que ça change.** Chaque lien est nommé selon son réseau et son contenu, pour savoir ce qui amène des visites.")
    with droite:
        for colonne, nom in zip(st.columns(3, gap="small"), ("epingle_escalier", "epingle_placard", "epingle_claustra")):
            with colonne:
                image(nom + ".jpg")
        st.caption("Trois épingles Pinterest préparées en décembre.")


# La page complète : le titre, puis les six projets dans l'ordre.
def afficher_projets():
    st.title("Mes projets en alternance")
    st.markdown(
        '<p class="intro">Alternant en marketing digital et data depuis septembre 2026, pour une marque de meubles sur mesure '
        "que le client dessine en ligne. Voici six projets, de l'idée au résultat.</p>",
        unsafe_allow_html=True)
    st.markdown(
        "[Page allemande](#page-allemande) · [Facebook Allemagne](#facebook-allemagne) · [Reels](#reels) · "
        "[Calendrier 3D](#calendrier) · [Contenus IA](#contenus-ia) · [Mesure](#mesure)")
    projet_page_allemande()
    projet_facebook_allemand()
    projet_reels()
    projet_calendrier()
    projet_ia()
    projet_mesure()
    st.markdown('<hr class="separe">', unsafe_allow_html=True)
    st.subheader("Ma façon de travailler avec l'IA", anchor=False)
    st.write("Je choisis l'angle, j'écris le brief et je décide de ce qui sort. Des agents IA m'aident à coder les maquettes "
             "et à piloter Blender. Je relis les chiffres à la source avant de les utiliser.")
