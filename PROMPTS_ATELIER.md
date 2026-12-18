# Prompts de l’atelier Streamlit

Chaque fiche suit les huit rubriques du cours. Le modèle actif de l’application est local ; ces prompts peuvent aussi servir à expliquer la démarche.

## Dashboard

### TASK

Améliorer le dashboard existant et sa navigation.

### CONTEXT FILES

exercise.py et retail_streamlit_1000.csv ; variables InvoiceNo, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country, latitude, longitude.

### REFERENCES

Dashboard existant et consigne du professeur.

### SUCCESS BRIEF

Code Python commenté, sept pages, filtres date/pays, KPI commandes/clients/CA, évolution mensuelle et produits/pays. Une interprétation courte par graphique.

### RULES

Utiliser uniquement les faits fournis. Ne pas inventer de variable, de démographie, de chiffre ou de résultat. Commenter le code simplement. Distinguer faits, hypothèses et propositions. Garder les données originales intactes.

### CONVERSATION

Expliquer simplement les changements. Demander une information seulement si elle est indispensable ; sinon annoncer l’hypothèse retenue.

### PLAN

Repérer les colonnes, centraliser la préparation, partager les filtres et tracer les graphiques.

### ALIGNMENT

Comparer les KPI aux calculs Pandas et vérifier une sélection vide et une sélection par pays.


## Analyse marketing

### TASK

Identifier les opportunités marketing à partir du dataset sélectionné.

### CONTEXT FILES

CSV actif et sélection date/pays ; analyse_marketing.py. Une ligne représente un article de commande.

### REFERENCES

Format Finding | Evidence | Marketing implication | Recommended action | Priority.

### SUCCESS BRIEF

Table couvrant les six thèmes du professeur, plus période et géographie si les variables sont présentes ; interprétations de deux phrases maximum.

### RULES

Utiliser uniquement les faits fournis. Ne pas inventer de variable, de démographie, de chiffre ou de résultat. Commenter le code simplement. Distinguer faits, hypothèses et propositions. Garder les données originales intactes.

### CONVERSATION

Expliquer simplement les changements. Demander une information seulement si elle est indispensable ; sinon annoncer l’hypothèse retenue.

### PLAN

Calculer fréquence, montant et récence ; décrire les produits, mois et pays ; relier chaque constat à une preuve.

### ALIGNMENT

Ne pas compter les lignes comme des commandes. Vérifier la date de référence et les exclusions, séparer association et causalité.


## Stratégies

### TASK

Proposer une stratégie argumentée pour les segments observés.

### CONTEXT FILES

Table des constats du CSV actif, sources F, et profil_portfolio.py.

### REFERENCES

Consigne : recommandations liées aux données, pas des idées générales.

### SUCCESS BRIEF

Quatre fiches courtes : preuve, cible, action, mesure, priorité. Environ 80 mots par fiche.

### RULES

Utiliser uniquement les faits fournis. Ne pas inventer de variable, de démographie, de chiffre ou de résultat. Commenter le code simplement. Distinguer faits, hypothèses et propositions. Garder les données originales intactes.

### CONVERSATION

Expliquer simplement les changements. Demander une information seulement si elle est indispensable ; sinon annoncer l’hypothèse retenue.

### PLAN

Associer segments et objectifs ; proposer un test, un groupe témoin si pertinent et les mesures à collecter.

### ALIGNMENT

Signaler les chevauchements de cibles, les données manquantes et l’absence de garantie de résultat.


## CV et projets

### TASK

Présenter le parcours et les projets dans le portfolio.

### CONTEXT FILES

CV_Riyad_Mohamed-Ali_Toybou_v2.pdf et résumé C1–C4 ; projets P1–P4.

### REFERENCES

CV fourni, style sobre déjà choisi, préférence de ne pas afficher de coordonnées privées.

### SUCCESS BRIEF

Une page synthétique : profil, formation, compétences, expériences, projets et technologies.

### RULES

Utiliser uniquement les faits fournis. Ne pas inventer de variable, de démographie, de chiffre ou de résultat. Commenter le code simplement. Distinguer faits, hypothèses et propositions. Garder les données originales intactes.

### CONVERSATION

Expliquer simplement les changements. Demander une information seulement si elle est indispensable ; sinon annoncer l’hypothèse retenue.

### PLAN

Extraire les faits déclarés, les organiser et relier les projets aux pages correspondantes.

### ALIGNMENT

Ne pas transformer une compétence déclarée en certification, ni des données simulées en résultat professionnel.


## Chatbot

### TASK

Permettre aux visiteurs d’explorer le CV, les projets et les analyses.

### CONTEXT FILES

Sources C du CV, P du portfolio, F des calculs filtrés, stratégies proposées et derniers messages ; chat_marketing.py.

### REFERENCES

Tutoriel Streamlit : https://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps ; Ollama : https://docs.ollama.com/api/chat ; Z.ai partagé en cours : https://chat.z.ai/.

### SUCCESS BRIEF

Chat avec historique, réponses de moins de 180 mots par défaut et références aux preuves.

### RULES

Utiliser uniquement les faits fournis. Ne pas inventer de variable, de démographie, de chiffre ou de résultat. Commenter le code simplement. Distinguer faits, hypothèses et propositions. Garder les données originales intactes.

### CONVERSATION

Expliquer simplement les changements. Demander une information seulement si elle est indispensable ; sinon annoncer l’hypothèse retenue.

### PLAN

Construire le contexte, relier le modèle local, afficher la réponse et conserver les échanges récents.

### ALIGNMENT

Tester une question CV, une question data, une demande hors contexte et la réinitialisation après changement de sélection.

