# GPC-ONR: Prioritisation Grid for the Targets of the Sustainable IT Objectives

🇫🇷 [Lire en français](README.md) · 🇩🇪 [Auf Deutsch lesen](README.de.md)

[![Script licence: EUPL-1.2](https://img.shields.io/badge/Scripts-EUPL--1.2-blue.svg)](LICENSE)
[![Content licence: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-blue.svg)](LICENSES/CC-BY-4.0.txt)
[![Format](https://img.shields.io/badge/Format-XLSX%20%7C%20JSON%20%7C%20CSV-green.svg)](data/)
[![Institut du Numérique Responsable](https://img.shields.io/badge/Publisher-INR-orange.svg)](https://institutnr.org/)
[![Targets](https://img.shields.io/badge/ONR%20targets-32-lightgrey.svg)](docs/referentiel-onr.en.md)
[![Documentation](https://img.shields.io/badge/Documentation-online-blue.svg)](https://institut-du-numerique-responsable.github.io/GPC-ONR/)
[![Latest version](https://img.shields.io/github/v/release/Institut-du-Numerique-Responsable/GPC-ONR?label=Version)](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/releases/latest)
[![Data validation](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/actions/workflows/validate.yml/badge.svg)](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/actions/workflows/validate.yml)

**A free tool for self-assessment and participatory prioritisation, for organisations committed to a sustainable IT approach.**

The GPC-ONR (*Grille de Priorisation des Cibles des Objectifs du Numérique Responsable*) helps an organisation answer a simple question that is rarely tackled head-on: among the 32 targets of the Sustainable IT Objectives (*Objectifs du Numérique Responsable*, ONR), **which ones should you start with?** Target by target, it cross-references how much the issue matters to the organisation with its current performance, and derives an order of action from them.

It is an aid to collective decision-making. No compliance score, no label.

**Online documentation: <https://institut-du-numerique-responsable.github.io/GPC-ONR/>** · **[Discover the tool in one minute (video)](https://institut-du-numerique-responsable.github.io/GPC-ONR/presentation.html)**

[![ONR 1 tab of the completed example: scores, colour-coded priority levels and proposed actions](docs/assets/capture-onr1.webp)](https://institut-du-numerique-responsable.github.io/GPC-ONR/presentation.html)

## Download the workbook

> **[⬇ Download the blank grid in English (Excel)](langues/en/GPC-ONR_EN_Template.xlsx)**
>
> **[⬇ Download the completed example in English (Excel)](langues/en/GPC-ONR_EN_Example.xlsx)**

> **New: two alternative versions**, offered by LaNum Pays Basque for the audiences it supports in the European NÉONUM project: [⬇ local authorities](secteurs/collectivites/GPC-ONR_collectivites_Template.xlsx) · [⬇ higher education and research](secteurs/enseignement-superieur/GPC-ONR_enseignement-superieur_Template.xlsx). [Find out more](#sector-versions)

Nothing else to install. The file opens with Excel, LibreOffice Calc, Numbers or Google Sheets, and contains no macros. If you only came for the grid, you can stop here: the rest of this page is for people who want to reuse the data or contribute.


## Table of contents

- [Download the workbook](#download-the-workbook)
- [Sector versions](#sector-versions)
- [What the tool does](#what-the-tool-does)
- [Quick start](#quick-start)
- [The 5 areas and 32 targets](#the-5-areas-and-32-targets)
- [How the priority is calculated](#how-the-priority-is-calculated)
- [Repository contents](#repository-contents)
- [Open data](#open-data)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [Contributors](#contributors)
- [Cite this work](#cite-this-work)
- [Licence and credits](#licence-and-credits)

## Sector versions

<p>
  <img src="docs/assets/logo-inr.webp" alt="Institut du Numérique Responsable" height="44" align="middle">
  <img src="docs/assets/logo-lanum.svg" alt="LaNum Pays Basque" height="44" align="middle">
  <img src="docs/assets/logo-neonum.webp" alt="NÉONUM" height="64" align="middle">
</p>

**LaNum Pays Basque** supports local authorities and higher education and research institutions in the European **NÉONUM** project. To help these bodies adopt the GPC-ONR, LaNum rewrote the 32 targets in their language, added targets specific to each sector and linked each target to the SDGs. The Institut du Numérique Responsable (INR) co-publishes both versions and makes them available alongside the common grid.

| Version | For whom | Sector-specific targets | Workbook | Documentation |
|---|---|---|---|---|
| **Local authorities** | Municipalities, intermunicipal bodies, departments, regions, joint authorities and public operators of digital services | Sustainable IT strategy (French REEN Act), smart territory, digital illiteracy and digital support, accessibility of content and reception services, open public data, oversight of AI, resource sharing and continuity in a crisis, civic tech and citizen participation | [⬇ Excel](secteurs/collectivites/GPC-ONR_collectivites_Template.xlsx) | [Page](docs/secteurs/collectivites.md) |
| **Higher education and research** | Universities, schools, research organisations and laboratories, CROUS (French student services bodies) | Sobriety of research computing and storage, equal access for students, open science, transition plan and DD&RS label, training in the ecological transition | [⬇ Excel](secteurs/enseignement-superieur/GPC-ONR_enseignement-superieur_Template.xlsx) | [Page](docs/secteurs/enseignement-superieur.md) |

Differences from the common grid:

- **The 32 targets keep their code and meaning.** LaNum changed their wording and examples: residents, staff and elected representatives for local authorities; students, teachers and researchers for higher education. You can compare your results with those of the common grid.
- **The “Cibles métier” (sector targets) sheet adds sector-specific targets**: 8 for local authorities, 5 for higher education. It calculates their priority, but the results sheets do not include them.
- **Each target refers to the Sustainable Development Goals (SDGs).** Many local authorities and institutions track the SDGs in a label or a sustainable development report. You start from this framework and connect sustainable IT to it. See [SDG coverage](docs/couverture-odd.en.md).

LaNum and the INR regard these versions as a **working basis**. Test them with your teams and report your feedback in an [issue](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/issues). To modify a version or create another one, follow [secteurs/README.md](secteurs/README.md).

## What the tool does

| Use | Description |
|---|---|
| **Current state** | Record what is already in place, as known to the people interviewed |
| **Discussion aid** | Bring business teams, IT, procurement and management together on a common basis |
| **Prioritisation** | Sort the targets into 7 levels of action, from urgent to not relevant |
| **SWOT analysis** | Document external issues (opportunities, threats) and internal ones (strengths, weaknesses) |
| **Action plan** | Set out, for each target, concrete strategies that can be assigned |

## Quick start

1. Open the workbook downloaded above with Excel, LibreOffice Calc or any spreadsheet software compatible with `.xlsx`. It uses no macros: there is nothing to enable.
2. Fill in the **`Context`** tab: organisation, participants, date. This is what will make your successive assessments comparable.
3. Go through the **`ONR 1`** to **`ONR 5`** tabs. For each target, score the **importance** (0–3) and the **current performance** (1–4), then describe the benefits and risks, what is already done, the strengths and weaknesses, and the proposed actions.
4. Read the **`Detailed results`** and **`Summary results`** tabs: the urgent and priority targets form your first-rank plan.

> [!TIP]
> Work through the grid alone for a first overview, then as a group. Maturity shows in the gap between two assessments, not in the absolute value of a score. See **[the completed example](langues/en/GPC-ONR_EN_Example.xlsx)** for the level of detail expected.

## The 5 areas and 32 targets

| Area | Commitment | Theme | Targets |
|---|---|---|---|
| **ONR 1: Sobriety** | Use digital tools to consume fewer resources and reduce their effects on the environment | Environment | 8 |
| **ONR 2: Inclusion** | Develop sustainable digital services that everyone can use | Accessibility | 5 |
| **ONR 3: CSR** | Use digital technology ethically and responsibly | Ethics | 8 |
| **ONR 4: Resilience and strategy** | Use sustainable IT to help the organisation cope with difficulties and adapt | Resilience | 4 |
| **ONR 5: Management** | Give meaning to work and preserve the people and resources our activities need | Values | 7 |

The full text of the 32 targets is available here: **[docs/referentiel-onr.en.md](docs/referentiel-onr.en.md)**. The targets are worded in plain language, with an **En bref** (in brief) summary and, in an appendix, the original wording of the charter.

These objectives come from the charter of the [Institut du Numérique Responsable](https://institutnr.org/), which formalises the commitments an organisation (company, non-profit, micro-enterprise or SME, public body) makes on the environmental, social and ethical impacts of digital technology.

## How the priority is calculated

Two scores are enough: the **importance of the target** to the organisation (0 to 3) and its **current performance** (1 to 4). Combining them gives the level of action:

| Importance \ Current level | 1: not achieved at all | 2: partly achieved | 3: on the way to being achieved | 4: achieved |
|---|---|---|---|---|
| **3: very important** | 🔴 Urgent | 🟠 Priority | 🟡 Medium term | 🟢 Consolidation |
| **2: important** | 🟠 Priority | 🟡 Medium term | 🟢 Consolidation | ⚪ Not a priority |
| **1: not very important** | 🔵 Long term | 🔵 Long term | ⚪ Not a priority | ⚪ Not a priority |
| **0: not applicable** | ⚫ Not relevant | ⚫ Not relevant | ⚫ Not relevant | ⚫ Not relevant |

A target left blank counts as **not completed**, never as not a priority. This shows you what you still need to document.

Full method, detailed scales and conditions of validity: **[docs/methodologie.en.md](docs/methodologie.en.md)**.

## Repository contents

```
GPC-ONR/
├── INR_GPC_ONR Template.xlsx            Blank workbook to use
├── INR_GPC_ONR Exemple.xlsx             Pre-filled workbook, for illustration
├── docs/                                Source of the public website
│   ├── index.md                         Home page
│   ├── referentiel-onr.md               The 32 targets in plain language, charter wording in an appendix
│   ├── methodologie.md                  Process, scales, prioritisation matrix
│   ├── exemple-commente.md              Annotated reading of the example workbook
│   ├── faq.md                           Frequently asked questions
│   ├── couverture-odd.md                Mapping of targets to SDGs and coverage indicators
│   └── secteurs/                        Pages of the sector versions (generated)
│   └── contributeurs.md                 Credits
├── data/
│   ├── onr-referentiel.json             Areas, targets and explanations, structured
│   ├── onr-referentiel.csv              Same content, tabular
│   ├── matrice-priorisation.json        The 16 combinations and their level
│   ├── onr-odd.csv                      Target-SDG links (main, contributory) and justifications
│   └── gpc-onr-exemple.json             Text content of the example workbook
├── secteurs/                            Sector versions with LaNum (see secteurs/README.md)
│   ├── logos/                           Logos of the co-publishers inserted in the workbooks
│   ├── collectivites/                   referentiel.json (source), generated CSV and workbook
│   └── enseignement-superieur/          referentiel.json (source), generated CSV and workbook
├── langues/                             English and German workbooks, with their translation files
├── scripts/
│   ├── validate_data.py                 Data consistency check
│   ├── couverture_odd.py                SDG coverage indicators
│   ├── build_langues.py                 Generates the English and German workbooks
│   └── build_secteurs.py                Generates CSV, workbooks and pages of the sector versions
├── .github/
│   ├── workflows/pages.yml              Website build and publication
│   ├── workflows/validate.yml           Data validation on each PR
│   ├── ISSUE_TEMPLATE/                  Correction, method, user feedback
│   └── PULL_REQUEST_TEMPLATE.md         Expected checks
├── .github/dependabot.yml               Monthly update of actions and dependencies
├── .github/CODEOWNERS                   Mandatory reviewers of the framework
├── mkdocs.yml                           Website configuration
├── llms.txt                             Entry point for AI assistants
├── CITATION.cff                         Citation metadata (CFF 1.2.0)
├── CHANGELOG.md                         Change log
├── CONTRIBUTORS.md                      Contributors
├── CONTRIBUTING.md                      Contribution guide and DCO
├── CODE_OF_CONDUCT.md                   Code of conduct
├── SECURITY.md                          Security policy
├── LICENSE                              Script licence (EUPL-1.2)
└── LICENSES/                            Licence texts (EUPL-1.2, CC BY 4.0, historical MIT)
```

## Open data

The content of the workbooks is also published in open, queryable formats, so that you can reuse it without a spreadsheet: integration into another tool, cross-referencing with a third-party framework, consultation by an AI assistant.

```bash
# List the targets of the Sobriety area, in plain language
jq -r '.axes[] | select(.numero==1) | .cibles[] | "\(.code)  \(.explication)"' data/onr-referentiel.json

# Find the level of action for importance=3, performance=1
jq -r '.combinaisons[] | select(.importance==3 and .performance==1) | .niveau' data/matrice-priorisation.json
```

These files are derived from the `.xlsx` workbooks, which remain the reference source.

## Documentation

| Document | Content |
|---|---|
| [ONR framework](docs/referentiel-onr.en.md) | The 5 areas and all 32 targets |
| [Methodology](docs/methodologie.en.md) | How to fill in the grid and read the results |
| [Annotated example](docs/exemple-commente.en.md) | Detailed fictional case, target by target |
| [FAQ](docs/faq.en.md) | Scope, duration, audience, difference between template and example |
| [SDG coverage](docs/couverture-odd.en.md) | Links between targets and SDGs, coverage indicators |
| [Local authorities](docs/secteurs/collectivites.md) | Sector version: reworded targets and sector targets |
| [Higher education and research](docs/secteurs/enseignement-superieur.md) | Sector version: reworded targets and sector targets |
| [Contributors](CONTRIBUTORS.md) | Credits and conditions for being added |
| [Change log](CHANGELOG.md) | Version history |

## Contributing

Contributions are welcome: corrections to wording, plain-language rewriting, improvements to the method, translation, user feedback. Three issue templates are available: content correction, method, user feedback. Before you open a pull request, check the consistency of the data:

```bash
python scripts/validate_data.py
```
 **[CONTRIBUTING.md](CONTRIBUTING.md)** describes the process and the Developer Certificate of Origin (DCO). You must sign off your commits:

```bash
git commit -s -m "Description de ma contribution"
```

Changes to `main` go through a pull request: one approved review, passing data validation, and the agreement of a framework reviewer for the files in `data/`, the workbooks and `docs/referentiel-onr.md`.

## Cite this work

The metadata is in [`CITATION.cff`](CITATION.cff), in Citation File Format 1.2.0, readable by GitHub, Zenodo and reference managers.

> Institut du Numérique Responsable, *GPC-ONR : Grille de priorisation des cibles des Objectifs du Numérique Responsable* (Prioritisation grid for the targets of the Sustainable IT Objectives), 2026. Licences EUPL-1.2 and CC BY 4.0. <https://github.com/Institut-du-Numerique-Responsable/GPC-ONR>

## Licence and credits

Published by the **[Institut du Numérique Responsable](https://institutnr.org/)** under two European open licences:

| Items | Licence | What it allows you to do |
|---|---|---|
| `.xlsx` workbooks, data in `data/`, documentation, video and screenshots | [CC BY 4.0](LICENSES/CC-BY-4.0.txt), the European Commission's reuse licence | Use, adapt and share, including in a commercial setting, citing the INR as the source |
| Scripts (`scripts/`), workflows, `presentation.html` page | [EUPL-1.2](LICENSE), the European Union Public Licence | Use, modify and redistribute, including in a commercial setting; the modified versions you distribute stay under EUPL-1.2 or a compatible licence |

The EUPL-1.2 exists in the 24 official languages of the Union, all equally valid: [French version](https://interoperable-europe.ec.europa.eu/collection/eupl/eupl-text-eupl-12). Versions published up to 1.3.0 remain available under the MIT licence ([text](LICENSES/MIT-historique.txt)).

The INR is a non-profit association that brings public and private organisations together to reduce the environmental, social and economic impacts of digital technology.

### Contributors

| Contributor | Role |
|---|---|
| **Vincent Courboulay** ([@vincentcourboulay](https://github.com/vincentcourboulay)) | Institut du Numérique Responsable |
| **Benjamin Duthil** | Institut du Numérique Responsable |
| **Nathalie Sauzeau** | Institut du Numérique Responsable |
| **Timothé Gratuze** ([@timothegratuze](https://github.com/timothegratuze)) | EIGSI La Rochelle, sustainable IT specialisation: first version of the grid |
| **Antonio Neves** | EIGSI La Rochelle, sustainable IT specialisation: first version of the grid |
| **Emma Robin** | EIGSI La Rochelle, sustainable IT specialisation: first version of the grid |
| **Christ'All Tobossi** | EIGSI La Rochelle, sustainable IT specialisation: first version of the grid |
| **Shiqi Wang** | EIGSI La Rochelle, sustainable IT specialisation: first version of the grid |
| **Annick Dalmagne** | aNTIC Pays Basque: adaptation of the grid for local authorities (2024) |
| **Emmanuel Arrechea** ([@earrechea](https://github.com/earrechea)) | aNTIC Pays Basque: adaptation of the grid for local authorities (2024) |
| **Guillaume Gallon** ([@gridboy](https://github.com/gridboy)) | Institut du Numérique Responsable |

**LaNum Pays Basque** designed the versions for local authorities and for higher education and research, as part of the European **NÉONUM** project. The INR co-publishes them.

<p>
  <img src="docs/assets/logo-inr.webp" alt="Institut du Numérique Responsable" height="44" align="middle">
  <img src="docs/assets/logo-lanum.svg" alt="LaNum Pays Basque" height="44" align="middle">
  <img src="docs/assets/logo-neonum.webp" alt="NÉONUM" height="64" align="middle">
</p>

Detailed list: [CONTRIBUTORS.md](CONTRIBUTORS.md). Citable metadata: [`CITATION.cff`](CITATION.cff).

---

<sub>Keywords: sustainable IT · Green IT · digital sobriety · eco-design · prioritisation · self-assessment · maturity · digital CSR · accessibility · GR491 · RGESN · SDGs · INR</sub>
