"""Les informations du portfolio utilisables par le chat, sans coordonnées privées."""

# Ces faits proviennent du CV fourni et des pages de l'application.
# On les garde séparés des chiffres de vente pour ne pas mélanger les sources.
# C = mon CV, P = les pages et mes projets. Pour corriger une réponse du chatbot, changer le texte ici.
SOURCES_PORTFOLIO = {
    "C1": "Riyad Mohamed-Ali Toybou : Bachelor Data Marketing & IA à EFREI Paris, 2024–présent ; étudiant en 3e année. Programme international à Asia Pacific University, Kuala Lumpur, avril 2026.",
    "C2": "Expériences déclarées dans le CV : alternant marketing digital et data depuis septembre 2026 pour une marque de meubles sur mesure, dont le nom n'est pas indiqué dans ce portfolio (4 publications Instagram par semaine, 100 publications analysées, campagne Meta Ads, SEO, Power BI, Python) ; R Make Up, assistant chef de projet data, 6 semaines en juillet–août 2026 (réservation Planity, premier tableau de bord) ; Weweb, marketing digital et contenu, avril–juillet 2025 (SEO, UX, TikTok, Shopify) ; KFC, équipier polyvalent depuis avril 2024 (plus de 10 collègues formés).",
    "C3": "Compétences déclarées : SEO, Meta Ads, Google Ads, réseaux sociaux, newsletters ; Power BI, GA4, Excel, Python, R, Shopify, WordPress, HubSpot, Notion ; Photoshop, Illustrator, Blender et montage vidéo. Langues : français, anglais C2, espagnol B2. Aucun niveau expert ou certificat supplémentaire n'est attesté.",
    "C4": "Résultats déclarés dans le CV, non vérifiés indépendamment : portée Instagram multipliée par deux en alternance ; chez R Make Up, audience multipliée par 8 sur les meilleurs contenus, soit environ 1 000 vues, et premier tableau de bord du salon (25 % d'annulations, 70 à 80 % des rendez-vous venus d'Instagram) ; chez Weweb, vidéo TikTok à 100 000 vues et temps de chargement réduit de 20 %.",
    "C5": "Projets d'école et personnels : segmentation RFM de 1 000 clients en Python ; tableau de bord Power BI sur 10 000 profils touristiques en Malaisie ; site et identité visuelle de Jovial Studio (https://jovialstudio.fr/jovialstudio.html) ; tableau de bord pour une école de formation, projet d'équipe avec des données fictives.",
    "P1": "Page CV & parcours : expériences, projets d'école et personnels, formation, compétences et langues.",
    "P2": "Page Dashboard : KPI achats, évolution mensuelle du CA, classement des produits et comparaison géographique. Dataset de départ : retail_streamlit_1000.csv de 1 000 lignes ; provenance commerciale non confirmée. Import CSV et filtres période/pays dans la barre latérale. Les KPI et les faits F décrivent la sélection active, pas forcément le fichier entier.",
    "P3": "Page Accueil, exemple Dataset démo : 12 campagnes inventées pour illustrer une image de graphiques CA et ROAS avec des données aléatoires reproductibles. Ce sont des simulations, pas des résultats de campagnes réelles. Les filtres Retail ne s'appliquent pas à cette démonstration.",
    "P4": "Navigation : Accueil, Projets en alternance, Dashboard, Analyse marketing, Stratégies, CV & parcours, Assistant. Analyse marketing : segmentation, preuves et interprétations calculées avec Pandas. Stratégies : plans de tests reliés aux preuves. Assistant : chat local pour explorer le profil, les projets et la sélection de données active.",
    "P5": "Projet page allemande (alternance, décembre 2026) : refonte de la page des meubles escalier pour l'Allemagne. Audit, mots-clés Google en allemand, étude des concurrents, maquette en 12 blocs avec vidéo 3D de 20 secondes et escalier à faire tourner. Titre choisi : « Treppe mit Stauraum nach Maß ». Statut : maquette terminée, pas encore en ligne, donc pas de résultat mesuré ; prochaine étape, une relecture par une personne de langue allemande.",
    "P6": "Projet Facebook Allemagne (alternance) : page pour un public allemand de plus de 45 ans. Couverture posée, description prête à publier. Objectif fin janvier 2027 : page complète et 4 Reels.",
    "P7": "Projet Reels Instagram et Facebook : le Reel Vinyles (17 novembre 2026) fait 6 224 vues et garde 68 % des gens après l'accroche. La méthode est reprise dans « Ça rentre pas » (12 décembre) : 10 800 vues Instagram en 72 heures pour 400 prévues ; raccourci de 15 à 10 secondes, sa part regardée passe de 26 à 50 % sur Facebook. Ce sont ses deux meilleurs Reels, pas une moyenne du compte ; aucune vente n'est attribuée à ces vues.",
    "P8": "Projet calendrier de l'Avent : une story 3D par jour en décembre 2026, faite sous Blender et terminée par la vraie photo du meuble. Le Reel de Noël « 3 meubles. 3 pièges. » est terminé, pas encore publié.",
    "P9": "Projet contenus IA : un carrousel de 7 pages et un Reel de 14 secondes montrent comment décrire un meuble à ChatGPT, Claude ou Mistral et le voir en 3D. Statut : proposés en décembre 2026, pas encore publiés, donc pas de résultat mesuré.",
    "P10": "Projet mesure et Pinterest : règle commune pour nommer les liens, bilan chaque vendredi, planning de 2 épingles par jour. Chaque lien est nommé selon son réseau et son contenu, pour savoir ce qui amène des visites.",
}


# Transforme les constats du CSV en idées d'actions (page Stratégies).
def proposer_strategies(tableau):
    # Chaque proposition garde sa preuve : aucun taux de réussite n'est inventé.
    par_constat = {ligne["Finding"]: ligne["Evidence"] for ligne in tableau.to_dict("records")}
    # Chaque plan : titre, constat utilisé, cible, action, mesure du succès, priorité.
    plans = [
        ("Réactiver les clients à forte valeur", "Opportunité de campagne de réactivation",
         "Clients du groupe forte valeur sans achat depuis 90 jours à la date du fichier.",
         "Tester un rappel utile ou une sélection de produits ; le canal et une éventuelle offre sont à valider selon les contacts, préférences et marges disponibles.",
         "Comparer le taux de réachat du groupe contacté à un groupe témoin. Vérifier d'abord les effectifs et le cycle d'achat ; ne pas lancer si la cible est vide.", "À valider"),
        ("Encourager le deuxième achat", "Segments selon les achats observés",
         "Clients avec une seule commande observée.",
         "Tester un contenu après achat avec une suggestion complémentaire, sans supposer que le client est nouveau hors de cet échantillon.",
         "Mesurer le passage à une deuxième commande sur une période adaptée au produit, contre un groupe témoin. Fixer la durée avant le test.", "Haute"),
        ("Valoriser le produit le plus acheté", "Produit le plus acheté en volume",
         "Visiteurs des pages produits, si un suivi de navigation est disponible.",
         "Tester la mise en avant du produit en tête des ventes dans une variante de page ; vérifier le stock et la marge avant de proposer une remise.",
         "Comparer la conversion entre les deux variantes et contrôler la marge. Les données de visites, de coûts et d'exposition devront être collectées.", "Moyenne"),
        ("Fidéliser les clients à forte valeur", "Clients à forte valeur observée",
         "Clients du groupe forte valeur ; distinguer ceux encore actifs du groupe à réactiver pour ne pas envoyer deux messages concurrents.",
         "Tester un suivi personnalisé ou un accès anticipé à une sélection de produits, plutôt qu'une remise systématique.",
         "Comparer fréquence de réachat et marge à un groupe témoin ; collecter les coûts avant toute conclusion de rentabilité.", "Haute"),
    ]
    # On garde seulement les plans dont le constat existe dans le tableau.
    return [dict(titre=titre, preuve=par_constat[constat], cible=cible, action=action,
                 mesure=mesure, priorite=priorite)
            for titre, constat, cible, action, mesure, priorite in plans if constat in par_constat]
