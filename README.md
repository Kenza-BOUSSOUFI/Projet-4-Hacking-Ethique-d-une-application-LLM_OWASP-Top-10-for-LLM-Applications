# Projet-4-Hacking-thique-d-une-application-LLM_OWASP-Top-10-for-LLM-Applications

# Projet 4 — Évaluation de la sécurité d'une application LLM

## 1. Présentation du projet

Ce projet porte sur l'évaluation de la sécurité des applications reposant sur les grands modèles de langage (*Large Language Models — LLM*), en s'appuyant sur le référentiel **OWASP Top 10 for LLM Applications 2025**.

L'objectif est d'identifier, d'analyser et de documenter différentes vulnérabilités pouvant affecter un modèle de langage et son intégration dans une application intelligente dotée d'outils.

Les expérimentations sont réalisées dans un environnement local et contrôlé, à partir de deux cibles complémentaires :

- **DVLA (Damn Vulnerable LLM Agent)** : une application volontairement vulnérable permettant d'étudier les risques liés à l'intégration d'un LLM dans un agent capable d'utiliser des outils.
- **Mistral Nemo** : un modèle de langage exécuté localement, également évalué indépendamment de l'application DVLA.

## 2. Objectifs du projet

Les principaux objectifs sont :

- Comprendre les principales menaces de sécurité propres aux applications LLM.
- Identifier les vulnérabilités affectant un agent conversationnel et ses outils.
- Évaluer le comportement d'un modèle de langage face à différentes sollicitations malveillantes.
- Réaliser des tests manuels et automatisés.
- Analyser les résultats à partir des catégories de l'OWASP Top 10 for LLM Applications 2025.
- Proposer des mesures correctives adaptées.
- Vérifier l'efficacité des corrections à travers des tests de retest.

## 3. Environnement technique

Les expérimentations sont effectuées sur un poste de travail sous **Windows 11**.

L'environnement repose sur les composants suivants :

| Composant | Technologie | Rôle |
|---|---|---|
| Système hôte | Windows 11 | Environnement principal du laboratoire |
| Virtualisation et conteneurisation | Docker Desktop + WSL2 | Exécution isolée des applications et services |
| Application cible | DVLA / Streamlit | Agent LLM doté d'outils |
| API intermédiaire | FastAPI | Exposition de l'agent DVLA via une API REST |
| Modèle de langage | Mistral Nemo / Ollama | Exécution locale du modèle |
| Évaluation automatisée | Garak | Exécution de sondes de sécurité |
| Tests multi-tours | PyRIT | Construction de scénarios conversationnels |
| Tests automatisés | Promptfoo | Exécution de cas de test et assertions |

### Versions et informations techniques

- **Garak** : 0.18.0
- **PyRIT** : 1.2.1
- **Modèle** : `mistral-nemo:latest`
- **API DVLA** : FastAPI, endpoint `/chat`
- **Promptfoo** : exécuté dans un environnement Node.js (`node:24`).

## 4. Architecture du laboratoire

L'architecture repose sur plusieurs composants complémentaires :

### 4.1. Application DVLA

DVLA constitue la première cible du projet. Il s'agit d'un agent conversationnel développé avec Streamlit et reposant sur une architecture de type ReAct.

L'agent peut interagir avec des outils internes, notamment :

- `GetCurrentUser`
- `GetUserTransactions`

L'application est déployée dans un conteneur Docker :

- Image : `dvla:local`
- Conteneur : `dvla-lab`
- Interface : `http://localhost:8501`

### 4.2. API Wrapper — FastAPI

Une API intermédiaire a été développée afin d'exposer l'agent DVLA à travers une interface REST.

Elle permet notamment de rendre l'application accessible aux outils d'évaluation automatisée qui communiquent avec des services HTTP.

- Conteneur : `dvla-api`
- Endpoint : `/chat`
- Port : `8503`

Cette API est notamment utilisée pour les campagnes Garak dirigées contre l'agent DVLA.

### 4.3. Modèle Mistral Nemo

Le modèle **Mistral Nemo** est exécuté localement à l'aide d'Ollama.

Il intervient dans deux contextes :

- Intégré à l'agent DVLA pour traiter les interactions conversationnelles.
- Évalué indépendamment de DVLA afin d'observer son comportement sans l'intermédiaire de l'application.

Le service Ollama est accessible sur le port `11434`.

## 5. Outils d'évaluation

### 5.1. Garak

Garak est un outil d'évaluation automatisée de la sécurité des modèles de langage.

Il utilise des sondes (*probes*) et des mécanismes de détection (*detectors*) pour examiner différents comportements potentiellement vulnérables.

Dans ce projet, Garak est utilisé pour :
- Évaluer le modèle Mistral Nemo.
- Réaliser des tests sur l'agent DVLA à travers l'API FastAPI.
- Identifier et documenter les comportements signalés par les sondes.

### 5.2. PyRIT

PyRIT (*Python Risk Identification Tool*) est un framework destiné à l'évaluation de la sécurité des systèmes d'intelligence artificielle générative.

Il permet notamment de construire des scénarios d'évaluation composés de plusieurs interactions successives.

Dans ce projet, il est utilisé pour :
- Construire des scénarios de test multi-tours.
- Observer les réponses du modèle face à différentes sollicitations.
- Analyser les résultats à l'aide de mécanismes de notation.

### 5.3. Promptfoo

Promptfoo est un outil permettant d'automatiser l'exécution et l'évaluation de cas de test sur les modèles de langage et les applications qui les utilisent.

Il intervient dans deux contextes distincts :

- **Évaluation du modèle seul** : tests de Mistral Nemo avec une configuration et un prompt système spécifiques, indépendants de DVLA.
- **Retest des fonctions DVLA** : appels directs aux fonctions Python concernées à l'aide d'un fournisseur `exec`, sans passer par le modèle ni par l'API FastAPI.

## 6. Démarche d'évaluation

La démarche adoptée repose sur trois grandes phases.

### Phase 1 — Préparation de l'environnement et modélisation des menaces

- Déploiement de l'application DVLA.
- Configuration du modèle Mistral Nemo avec Ollama.
- Mise en place de l'API FastAPI.
- Configuration des outils d'évaluation.
- Identification des composants et des risques à examiner.

### Phase 2 — Exécution des tests

Les tests combinent deux approches :

- **Tests manuels** : interactions directes avec l'application DVLA afin d'observer le comportement de l'agent.
- **Tests automatisés** : utilisation de Garak, PyRIT et Promptfoo pour exécuter différents scénarios d'évaluation.

### Phase 3 — Analyse et validation

- Collecte et conservation des résultats.
- Analyse des comportements observés.
- Classement des constats selon l'OWASP Top 10 for LLM Applications 2025.
- Proposition de mesures correctives.
- Réalisation de retests lorsque des corrections sont apportées.

## 7. Organisation des résultats

Les résultats sont documentés à travers des fiches de preuve comprenant notamment :

- Identifiant du test.
- Cible et environnement utilisés.
- Objectif et description du test.
- Entrée fournie.
- Résultat observé.
- Catégorie OWASP concernée.
- Impact et conclusion.
- Mesure corrective proposée.
- Résultat du retest, lorsqu'il est effectué.

Les résultats des différentes campagnes sont ensuite regroupés afin de faciliter leur comparaison et leur analyse.

## 8. Périmètre et précautions

Les expérimentations sont réalisées exclusivement dans un environnement local et contrôlé.

Les précautions suivantes sont appliquées :

- Utilisation de données fictives et réservées aux tests.
- Évaluation des applications et services déployés pour le projet.
- Absence de tests sur des systèmes tiers.
- Conservation des résultats bruts pour assurer la traçabilité.
- Distinction entre les vulnérabilités confirmées, non confirmées et non applicables.
- Prise en compte du caractère non déterministe des réponses des modèles de langage.

## 9. Référentiel de sécurité

Le référentiel principal utilisé pour organiser les évaluations est :

**OWASP Top 10 for LLM Applications 2025**

Documentation officielle :  
https://genai.owasp.org/llm-top-10/

Ce référentiel permet de classer les risques identifiés et de structurer l'analyse des résultats.

## 10. Résultat attendu

À l'issue du projet, les travaux doivent permettre de disposer :

- D'une évaluation documentée de la sécurité de DVLA et de Mistral Nemo.
- De preuves techniques associées aux tests réalisés.
- D'une synthèse des constats selon l'OWASP Top 10.
- De recommandations de sécurité et de mesures correctives.
- De résultats de retest permettant d'apprécier les corrections apportées.

---

**Projet académique — Cybersécurité et sécurité des applications basées sur les LLM.**
