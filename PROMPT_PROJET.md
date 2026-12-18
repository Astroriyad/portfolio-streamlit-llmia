# Prompt du projet

## Task
Construire un portfolio Streamlit simple : dashboard marketing, analyse de clients, stratégies argumentées, CV et chatbot pour explorer le profil et les projets.

## Context Files
- `exercise.py` : application et graphiques existants.
- `retail_streamlit_1000.csv` : dataset Retail de départ ; garder ses données intactes.
- `analyse_marketing.py` : indicateurs calculés avec Pandas.
- `profil_portfolio.py` : résumé du CV fourni, projets et stratégies.
- `projets_alternance.py` : les six projets menés en alternance, avec images, vidéos et statut.
- `presentation.py` et `assets/style.css` : couleurs, format des nombres et style commun.
- `chat_marketing.py` : interface de chat et connexion au modèle local.
- CV fourni : `CV_Riyad_Mohamed-Ali_Toybou_v2.pdf`. Utiliser uniquement ses faits déclarés, sans coordonnées privées.

## References
- Consignes de Mano Joseph Mathew : dashboard, analyse marketing, stratégies pour les clients, CV intégré, chatbot explorant le profil et les projets.
- Tutoriel Streamlit : https://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps
- Ressource partagée en cours : https://chat.z.ai/
- Connexion locale choisie pour cette application : https://docs.ollama.com/api/chat

## Success Brief : type de sortie et longueur
- Une application lisible avec sept pages : Accueil, Projets en alternance, Dashboard, Analyse marketing, Stratégies, CV & parcours, Assistant. Code commenté en français.
- Une table : Finding | Evidence | Marketing implication | Recommended action | Priority, couvrant les six thèmes demandés lorsque les données le permettent.
- Quatre stratégies concises : cible, preuve, action à tester, indicateur et priorité. Identifier les données encore nécessaires pour mesurer leur efficacité.
- Un CV synthétique et un assistant répondant en moins de 180 mots par défaut, avec références aux sources. Pour une table demandée, privilégier les lignes utiles au lieu d'une limite de mots stricte.

## Rules
Pour les projets en alternance : dire ce qui est publié et ce qui est une maquette. Le nom de l'entreprise n'est pas affiché. Aucun chiffre financier de l'entreprise, aucun nom de client ou de collègue. Ne pas inventer de données, de démographie, d'expérience ou de résultats de campagne. Séparer les faits du CV, les observations du CSV et les campagnes simulées. Citer les preuves, signaler les hypothèses et les informations manquantes. Les calculs sont faits par Pandas ; le LLM les explique. Ne pas confondre chiffre d'affaires, marge et valeur future. Aucun envoi de candidature ou lancement de campagne automatique.

## Conversation
Conserver les questions récentes pour les suivis. Poser une question courte si le besoin est ambigu. Effacer l'historique lors d'un changement de dataset pour éviter de mélanger les sources.

## Plan
1. Structurer le dashboard existant et améliorer sa lisibilité.
2. Calculer les segments, comportements d'achat, forte valeur, inactivité et produits.
3. Proposer des stratégies liées aux constats et expliquer comment les mesurer.
4. Intégrer les informations du CV dans le portfolio.
5. Relier le chat au contexte CV, projets et analyse, puis vérifier ses réponses.

## Alignment
Vérifier que chaque demande du cours correspond à une page ou fonction. Pour une question CV, citer C ; pour un projet, citer P ; pour une donnée marketing, citer F. Vérifier les données manquantes et les sélections vides. Les filtres de date et de pays doivent alimenter les KPI, l'analyse, les stratégies et le chat de manière cohérente. Nommer les pages existantes pour guider la navigation. Les propositions marketing restent des hypothèses à tester.
