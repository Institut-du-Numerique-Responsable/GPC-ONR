---
title: "Prioritise your sustainable IT objectives"
description: "Free, open Excel grid to rank the 32 sustainable IT targets by priority. Download the blank template and the completed example in English."
---

# GPC-ONR

**Prioritisation Grid for the Targets of the Sustainable IT Objectives** (*Grille de Priorisation des Cibles des Objectifs du Numérique Responsable*). A free tool for self-assessment and participatory prioritisation, published by the [Institut du Numérique Responsable](https://institutnr.org).

The GPC-ONR answers a simple question that is rarely tackled head-on: among the 32 targets of the Sustainable IT Objectives (ONR), **which ones should you start with?** Target by target, it cross-references how much the issue matters to the organisation with its current performance, and derives an order of action.

!!! info "What the tool does not do"
    It gives no compliance score and no label. It sorts the targets into seven levels of action, to support a collective decision.

[⬇ Download the blank grid](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/raw/main/langues/en/GPC-ONR_EN_Template.xlsx){ .md-button .md-button--primary }
[⬇ Download the completed example](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/raw/main/langues/en/GPC-ONR_EN_Example.xlsx){ .md-button }

One Excel file, nothing to install. It opens with Excel, LibreOffice Calc, Numbers or Google Sheets, and contains no macros.

!!! abstract "Available in French only"
    LaNum Pays Basque adapted the grid for [local authorities and higher education](https://institut-du-numerique-responsable.github.io/GPC-ONR/secteurs/) in the European NÉONUM project. These versions, based on French law, and the [one-minute demonstration](https://institut-du-numerique-responsable.github.io/GPC-ONR/presentation.html) exist only in French.

## Getting started

1. Open the workbook downloaded above. It has no macros: there is nothing to enable.
2. Fill in the **Context** tab: organisation, participants, date. This is what will make your successive assessments comparable.
3. Go through the **ONR 1** to **ONR 5** tabs. For each target, score the **importance** (0 to 3) and the **current performance** (1 to 4), then describe the benefits and risks, what is already done, the strengths and weaknesses, and the proposed actions.
4. Read the results tabs: the urgent and priority targets form your first-rank plan. Go through the grid again later to measure progress.

!!! tip "Alone, then as a group"
    You can fill in the grid alone for a first overview, then again as a group. Maturity shows in the gap between two assessments. The **[example workbook](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/raw/main/langues/en/GPC-ONR_EN_Example.xlsx)** shows the level of detail expected.

## How the priority is calculated

Two scores are enough. Combining them gives the level of action:

| Importance \ Current level | 1: not achieved at all | 2: partly achieved | 3: on the way to being achieved | 4: achieved |
|---|---|---|---|---|
| **3: very important** | 🔴 Urgent | 🟠 Priority | 🟡 Medium term | 🟢 Consolidation |
| **2: important** | 🟠 Priority | 🟡 Medium term | 🟢 Consolidation | ⚪ Not a priority |
| **1: not very important** | 🔵 Long term | 🔵 Long term | ⚪ Not a priority | ⚪ Not a priority |
| **0: not applicable** | ⚫ Not relevant | ⚫ Not relevant | ⚫ Not relevant | ⚫ Not relevant |

A target left blank counts as **still to be assessed**, never as not a priority. This shows you what you still need to document.

## The 5 areas

| Area | Commitment | Theme | Targets |
|---|---|---|---|
| **ONR 1: Sobriety** | Use digital tools to consume fewer resources and reduce their effects on the environment | Environment | 8 |
| **ONR 2: Inclusion** | Develop sustainable digital services that everyone can use | Accessibility | 5 |
| **ONR 3: CSR** | Use digital technology ethically and responsibly | Ethics | 8 |
| **ONR 4: Resilience and strategy** | Use sustainable IT to help the organisation cope with difficulties and adapt | Resilience | 4 |
| **ONR 5: Management** | Give meaning to work and preserve the people and resources our activities need | Values | 7 |

The targets are worded in plain language, with an **In brief** summary: see **[the 32 targets](referentiel-onr.md)**.

## Open data

We also publish the content of the French workbooks as JSON and CSV, which you can reuse without a spreadsheet. The [translation files](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/tree/main/langues) match each French text with its English version.

| File | Content |
|---|---|
| [`onr-referentiel.json`](https://institut-du-numerique-responsable.github.io/GPC-ONR/data/onr-referentiel.json) | The 5 areas and 32 targets, structured |
| [`onr-referentiel.csv`](https://institut-du-numerique-responsable.github.io/GPC-ONR/data/onr-referentiel.csv) | Same content, tabular |
| [`matrice-priorisation.json`](https://institut-du-numerique-responsable.github.io/GPC-ONR/data/matrice-priorisation.json) | The 16 combinations and their level |
| [`gpc-onr-exemple.json`](https://institut-du-numerique-responsable.github.io/GPC-ONR/data/gpc-onr-exemple.json) | Text content of the example workbook |

## Contributing

Corrections to wording, improvements to the method, translations and user feedback are welcome. See the **[contribution guide](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/blob/main/CONTRIBUTING.md)** (in French) and the **[contributors](contributeurs.md)**.
