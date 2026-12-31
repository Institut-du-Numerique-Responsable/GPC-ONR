# Journal des modifications

Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/). Ce projet suit le [versionnement sémantique](https://semver.org/lang/fr/).

## [Non publié]

### Ajouté

- Versions anglaise et allemande de la grille vierge et de l'exemple rempli, dans `langues/`. `scripts/build_langues.py` les génère à partir des classeurs français et des traductions de `langues/en.json` et `langues/de.json` : formules, graphiques et mises en forme sont identiques.
- README en allemand (`README.de.md`).
- Site de documentation en anglais et en allemand, avec un sélecteur de langue. Les adresses des pages françaises ne changent pas. Les versions sectorielles et la page de présentation restent en français.
- Référencement : titre et description propres à chaque page, liens `hreflang` complets entre les trois langues.
- Crédits : élèves de l'EIGSI La Rochelle qui ont créé la grille, contributeurs de l'aNTIC Pays Basque et travaux d'origine (GPC-ODD).

### Corrigé

- Page de présentation : `uploadDate` de la vidéo au format ISO 8601 complet avec fuseau horaire (`2026-10-14T00:00:00+02:00`), comme le demande la Search Console.

## [1.4.0] - 2026-11-11

### Ajouté

- Couverture des ODD : `data/onr-odd.csv` relie chaque cible à des cibles ODD (lien principal ou contributif, avec justification). `scripts/couverture_odd.py` calcule les indicateurs structurels (S1 à S6) et d'évaluation (E1 à E4). Nouvelle page `docs/couverture-odd.md`.
- Versions alternatives proposées par LaNum Pays Basque, pour les publics qu'elle accompagne dans le projet européen NÉONUM, et co-éditées avec l'INR : collectivités territoriales et enseignement supérieur et recherche. Chacune contient les 32 cibles reformulées et des cibles métier (8 pour les collectivités, dont loi REEN, civic tech, accessibilité et IA ; 5 pour l'enseignement supérieur), un classeur avec une feuille « Cibles métier », ses données CSV et une page de documentation, rangées dans `secteurs/` et générées par `scripts/build_secteurs.py`. Les classeurs INR restent à la racine : leurs liens de téléchargement ne changent pas.
- Page de présentation : logo officiel de l'INR, données structurées schema.org (organisation, logiciel, vidéo), balises de partage complètes avec une image JPEG 1200 × 630, matrice en HTML statique lisible par les robots sans JavaScript.
- `presentation.html` dans `sitemap.xml` (hook MkDocs `hooks/sitemap_pages_html.py`) et dans `llms.txt`, dont les liens pointent désormais vers le site public.
- Méthodologie : échelle des compétences nécessaires, lecture bloc par bloc de l'onglet `Résultats synthèse` et déroulé d'atelier sur une demi-journée.
- FAQ : comparer deux passages, retrouver les libellés de la charte, réutiliser la grille.
- Page de présentation dans le menu du site ; captures d'écran sur l'accueil et dans la méthodologie.
- `echelle_competences` dans `data/matrice-priorisation.json`.

### Modifié

- Échelles alignées sur les classeurs dans la documentation, la page de présentation et `data/matrice-priorisation.json` : importance 0 « non applicable », niveau actuel « pas du tout atteinte », « atteinte en partie », « en voie d'être atteinte », « atteinte ».
- Menu du site : « Les 32 cibles » au lieu de « Les 28 cibles ».
- Durée d'un premier passage harmonisée : deux à trois heures seul, une demi-journée en atelier.
- **Licences ouvertes européennes** à la place de la licence MIT : CC BY 4.0, licence de réutilisation de la Commission européenne, pour les classeurs, les données, la documentation, la vidéo et les captures ; EUPL-1.2 pour les scripts, les workflows et la page de présentation. Les deux licences permettent l'usage commercial ; CC BY 4.0 demande de citer l'INR, l'EUPL-1.2 demande de redistribuer sous la même licence les scripts modifiés. Les versions jusqu'à la 1.3.0 restent disponibles sous MIT (`LICENSES/MIT-historique.txt`).

### Corrigé

- Feuille `Résultats détaillés` des classeurs INR (grille vierge et exemple) : 127 cellules mal rangées portaient les formules partagées et faisaient afficher `#VALEUR!` dans la synthèse sous OnlyOffice. Les formules sont désormais simples et identiques sur chaque ligne ; la grille remplie compte bien 32 cibles évaluées.
- Logos repositionnés dans les classeurs ; bandeaux de logos des versions sectorielles placés hors du texte.

## [1.3.0] - 2026-10-18

### Ajouté

- **Page de présentation** (`presentation.html`) : la vidéo de démonstration d'une minute, une matrice interactive importance × niveau actuel, les étapes d'une évaluation et des captures de l'exemple rempli.
- **Captures d'écran** des onglets ONR 1 et Résultats de synthèse dans le README, l'exemple commenté et la page de présentation.
- Champs `libelle_charte` et `engagement_charte` dans `data/onr-referentiel.json` (colonne `cible_libelle_charte` dans le CSV) : les libellés d'origine de la charte restent disponibles. Ils sont aussi repris en annexe du référentiel.

### Modifié

- **Classeurs en langage clair** : les 32 cibles, les engagements des cinq axes, les en-têtes de colonnes (« Avantages possibles et risques », « Niveau actuel », « Ce qui est déjà fait et ce qui justifie la note », « Points forts et points faibles », « Actions proposées pour atteindre la cible ») et les consignes sont reformulés. Le logo de l'INR figure en tête de chaque onglet ; les textes de l'exemple rempli sont réécrits dans le même style.
- Données (`onr-referentiel.json`, `.csv`, `gpc-onr-exemple.json`), référentiel, méthodologie, exemple commenté, README et accueil alignés sur ces formulations.
- Logo stocké une seule fois dans chaque classeur : 213 Ko au lieu de 663 Ko pour la grille vierge.
- `validate_data.py` lit aussi les classeurs dont le XML utilise un préfixe d'espace de noms (`x:`).

- **En-têtes d'axes des classeurs** uniformisés sur la forme de la documentation : `ONR 1 : Sobriété · S'engager à…` au lieu de `ONR 1  -   SOBRIÉTÉ : S'engager à…`, sans espaces multiples, capitales ni tabulation résiduelle. Ces libellés remontent dans `Résultats détaillés` et dans la synthèse.
- Noms d'axes de `data/gpc-onr-exemple.json` alignés sur le référentiel.

## [1.2.0] - 2026-08-28

### Reformulé (décision INR)

- `4.2` « En participant à une démarche collaborative de conception et d'évaluation des services numériques en adéquation avec les réels besoins » devient **« En évaluant nos services numériques dans la durée, et en partageant les résultats de ces évaluations »**. La formulation initiale faisait doublon avec la cible 2.4, qui porte la conception avec les utilisateurs. L'ONR 4 retrouve son sujet : mesurer, comparer, rendre compte.

## [1.1.0] - 2026-08-28

### Ajouté

- **Quatre cibles sur l'intelligence artificielle**, tirées de la charte IA de l'INR et ajoutées aux axes existants sans en retirer aucune. Le référentiel passe de 28 à 32 cibles, réparties 8/5/8/4/7.
    - `1.8` En mesurant ce que consomme l'IA, de son entraînement à son usage, et en le réduisant
    - `2.5` En vérifiant que l'IA ne discrimine personne et que ses services restent utilisables par tous
    - `3.8` En disant quand c'est une IA qui répond, en expliquant comment elle décide, et en gardant un humain aux commandes sur les sujets sensibles
    - `5.7` En décidant des usages de l'IA avec les équipes, en les formant à ses limites, et en préservant le sens de leur travail
- **Un camembert par ONR** dans l'onglet `Résultats synthèse`, à côté du diagramme d'ensemble : une part par niveau d'intervention, avec les couleurs de la matrice de priorisation.
- **Téléchargement en premier** : le README ouvre sur les deux liens de téléchargement, et la page d'accueil du site sur deux boutons. Une visiteuse qui vient chercher le classeur n'a plus à traverser la documentation ni à cloner le dépôt.
- **Cadre de contribution** : `CODEOWNERS` (relecture obligatoire des données, des classeurs et du référentiel), `dependabot.yml`, contrôle mensuel des liens, `.gitattributes`, `.gitignore`, `.editorconfig`, et protection de la branche `main`.

### Reformulé (décision INR)

- `1.2` « En permettant la durée de vie des équipements, même au-delà de leur amortissement comptable et en valorisant les gains et le ROI pour chacune des parties prenantes » devient **« En allongeant la durée d'usage des équipements, même au-delà de leur amortissement comptable »**. La formulation initiale était grammaticalement incorrecte et la mention des parties prenantes superflue.
- `1.3` devient **« En éco-concevant les services numériques, et en choisissant des technologies qui contribuent aux Objectifs de développement durable (ODD) »**. La formulation initiale ne désignait aucune action concrète.
- `2.2` devient **« En rendant nos services numériques accessibles à toutes et tous, et en mesurant leur conformité au RGAA »**. L'accompagnement des acteurs du territoire relevait de la mission d'une collectivité, pas de toutes les organisations.
- `2.4` devient **« En concevant les services avec celles et ceux qui les utiliseront, pour livrer ce dont ils ont besoin et rien de plus »**. La mention de conformité faisait doublon avec 2.2.

### Corrigé

- **Nombre de cibles par ONR** : dans `Résultats détaillés`, les cellules « Nombre de cibles » des ONR 1, 4 et 5 étaient saisies en dur avec 6, 3 et 7 au lieu de 7, 4 et 6. Le total annonçait 27 cibles au lieu de 28 et la colonne « cibles analysées » tombait à -1. Elles comptent désormais les lignes de cibles de leur axe, ce qui garde le classeur juste si une cible est ajoutée ou retirée.
- **Priorité de la cible 2.4** : la cellule ne portait aucune formule, la priorité calculée restait vide.
- **Codes des cibles de l'ONR 3** : dans `Résultats détaillés`, ils étaient figés en valeurs au lieu de suivre l'onglet de l'axe.
- **Onglet `Liste ONR`** : régénéré depuis le référentiel, il énumérait encore les 28 cibles d'origine.
- **Conditions de validité** : la documentation posait à tort la preuve écrite comme condition d'une évaluation sérieuse. L'atelier ne demande aucune évaluation documentaire. Il se joue seul puis s'itère, ou se joue en intelligence collective, et la maturité se lit dans la progression entre deux passages avec le même groupe.
- **Modèle d'issue « correction »** : une description contenant un deux-points rendait le fichier illisible par YAML, et GitHub aurait rejeté le modèle.

### Rédaction

- Documentation relue pour supprimer les tournures artificielles : tirets cadratins, oppositions binaires, formules à effet, voix passive. Les échelles et les titres d'axes utilisent le deux-points.

## [1.0.0] - 2026-08-28

Première version publiée du dépôt : classeurs, données ouvertes, documentation et site public.

### Ajouté

- **Reformulation « En clair »** des 28 cibles ONR, en langage courant, pour rendre la grille utilisable sans connaissance préalable du numérique responsable. Publiée en parallèle des libellés officiels, dans `data/onr-referentiel.json` (champ `explication`), `data/onr-referentiel.csv` (colonne `cible_explication`) et `docs/referentiel-onr.md` (colonne **En clair**).
- **Site public** construit avec MkDocs Material et publié sur GitHub Pages : <https://institut-du-numerique-responsable.github.io/GPC-ONR/>
- **Page contributeurs** (`CONTRIBUTORS.md` et page publique), avec Vincent Courboulay, Benjamin Duthil, Nathalie Sauzeau et Guillaume Gallon, également déclarés dans `CITATION.cff`.
- **Validation automatique des données** (`scripts/validate_data.py`) : 28 cibles réparties 7/4/7/4/6, cohérence JSON et CSV, 16 combinaisons de la matrice, alignement des libellés avec le classeur, non-régression des fautes corrigées. Exécutée à chaque push et pull request.
- **Modèles d'issues** (correction de contenu, méthode, retour d'usage), modèle de pull request, `CODE_OF_CONDUCT.md` et `SECURITY.md`.
- `CHANGELOG.md`.

### Modifié

- **Fautes corrigées** dans les classeurs, les données et la documentation : `vis-àvis`, `utilisatuer`, `garrantissant`, `accompagnat`, `cbile`, `partie prenantes`, accords fautifs des commentaires d'aide, `Technologie` au singulier, espaces avant ponctuation. 136 occurrences au total.
- **Classeurs renommés** sans préfixe de date : `INR_GPC_ONR Template.xlsx` et `INR_GPC_ONR Exemple.xlsx`.
- `README.md` restructuré : liens vers le site public, section contributeurs, exemples de données ouvertes mis à jour.
- `llms.txt` mis à jour pour refléter les nouveaux fichiers et le site public.

### Non modifié

Les libellés officiels des 28 cibles issus de la charte des Objectifs du Numérique Responsable restent inchangés sur le fond. Seules les fautes d'orthographe et de grammaire ont été corrigées. Toute reformulation de fond relève d'une décision de l'INR.
