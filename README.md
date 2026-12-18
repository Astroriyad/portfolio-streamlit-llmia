# Portfolio interactif Data & Marketing

Riyad Mohamed-Ali Toybou, EFREI, Bachelor 3 Data Marketing & IA, 2026-2027.
Module : LLMs & IA au service du marketing. Professeur : Mano Joseph MATHEW.

- Application en ligne / Live app : https://astroriyad-portfolio-streamlit-llmia-exercise-xrrtjn.streamlit.app
- Code source / Source code : https://github.com/Astroriyad/portfolio-streamlit-llmia
- En ligne, le chatbot tourne en « Mode sans IA » (pas d'Ollama sur Streamlit Cloud). En local avec Ollama et `gemma3:4b`, il utilise le LLM.

## Installer et lancer / Install and run

Il faut Python 3.10, 3.11 ou 3.12. Ouvrir un terminal dans le dossier du projet (celui qui contient `exercise.py`).
*Python 3.10 to 3.12 is required. Open a terminal in the project folder (the one with `exercise.py`).*

Mac ou Linux :

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run exercise.py
```

Windows :

```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run exercise.py
```

Le site s’ouvre sur http://localhost:8501.

IA du chatbot, facultative / *optional AI chatbot* : installer Ollama (https://ollama.com), lancer `ollama pull gemma3:4b` (3,3 Go), puis recharger la page. *Without it, the chatbot still works: it quotes the portfolio passages instead of writing an answer.*

### Assistant avec ou sans IA

L’assistant utilise `gemma3:4b`, une IA de 3,3 Go qui tourne sur l’ordinateur avec Ollama, sans Internet. Pour l’installer ailleurs : ouvrir Ollama, puis `ollama pull gemma3:4b`. Sans modèle ou si Ollama est fermé, l’assistant passe en « Mode sans IA » : il recopie les passages numérotés du portfolio les plus proches de la question. Aucune clé API n’est requise.

## Parcours

1. **Accueil** : écran d’ouverture animé (recharger la page pour le revoir), présentation, deux vidéos, trois chiffres clés, résultat d’un Reel animé au défilement, démonstration sur des campagnes simulées et prompts du cours.
2. **Projets en alternance** : page allemande, page Facebook allemande, Reels, calendrier de l’Avent en 3D, contenus sur l’IA, mesure et Pinterest.
3. **Dashboard** : CA des achats, commandes, clients, panier moyen, ventes mensuelles, produits et pays.
4. **Analyse marketing** : segments par fréquence, forte valeur, récence, produits, période et géographie ; tableau avec preuves et interprétations.
5. **Stratégies** : quatre propositions de tests, avec cible, preuve, action, mesure et priorité.
6. **CV & parcours** : expériences, projets d’école et personnels, formation et compétences.
7. **Assistant** : conversation sur le CV, les projets et les données sélectionnées.

## Source et filtres

L’import CSV et les filtres date/pays sont dans la barre latérale. Ils alimentent le dashboard, les analyses, les stratégies et le contexte du chatbot. Le fichier source est conservé intact. La démonstration fictive de l’accueil reste indépendante de ces filtres.

Colonnes obligatoires : CustomerID, InvoiceNo, InvoiceDate, Quantity, UnitPrice, Description. Country et latitude/longitude sont facultatives. Les champs de contact name, email, phone et linkedin sont détectés et masqués dans l’aperçu.

Les dates Retail sont au format année-mois-jour. Les lignes sans champs nécessaires, les valeurs numériques invalides, les annulations, les prix et quantités non positifs sont exclus ; le nombre est affiché. Les doublons exacts sont signalés, mais pas supprimés automatiquement. Le CA retenu n’est donc pas un CA net de retours, ni une marge. Sa devise n’est pas documentée.

## Méthode

Une commande est identifiée par le couple client/numéro de commande. La forte valeur correspond à environ 20 % des clients classés par CA, recalculés dans la sélection. La récence part de la dernière date du fichier filtré ; 90 jours sans achat est une hypothèse d’inactivité, pas un churn confirmé. Filtrer réduit l’historique observé et peut modifier les segments. La provenance et la représentativité du dataset restent à documenter.

Le LLM reçoit seulement les passages les plus proches de la question (quatre au maximum), avec leur numéro : C1 à C5 pour les faits du CV déclaré, P1 à P10 pour les projets, D pour les totaux du dashboard, F pour les observations du CSV filtré, S pour les stratégies proposées. Il ne reçoit ni coordonnées privées ni identifiants clients. Les derniers échanges servent aux questions de suivi ; un changement de sélection ou de modèle remet l’historique à zéro. L’historique n’est pas enregistré sur disque. Le chat reste disponible sur le CV même si la sélection de données est vide.

## Fichiers

- exercise.py : interface et navigation.
- projets_alternance.py : page des projets en alternance.
- presentation.py : couleurs, format des nombres, graphiques, images et vidéos.
- assets/style.css et assets/projets/ : style, images et vidéos.
- analyse_marketing.py : préparation commune et calculs Pandas.
- profil_portfolio.py : faits du CV, projets et plans marketing.
- chat_marketing.py : contexte structuré, historique et connexion Ollama.
- retail_streamlit_1000.csv : données existantes.
- PROMPT_PROJET.md : cadrage global.
- PROMPTS_ATELIER.md : cinq prompts de référence suivant les huit rubriques du professeur.
- requirements.txt : dépendances Python.
- .streamlit/config.toml : couleurs communes de l'interface.

## Vérifications réalisées

Les sept pages ont été exécutées avec Streamlit AppTest. Les totaux sans filtre sont cohérents avec 175 clients et 289 commandes. Le filtre France a été comparé au calcul Pandas sur ce pays. La sélection vide, la disponibilité du chat CV et la remise à zéro de l’historique ont été vérifiées. Les réponses d’un LLM doivent toujours être comparées aux sources : ces contrôles ne garantissent pas toutes ses réponses futures.

## Avant de mettre en ligne

Le nom, les logos et les prix de l’entreprise d’alternance sont retirés. La page montre encore une maquette et des contenus pas publiés : demander son accord avant toute diffusion hors du cours.

## Références

- https://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps
- https://docs.ollama.com/api/chat
- https://chat.z.ai/ (ressource partagée en cours ; l’application utilise Ollama localement)
