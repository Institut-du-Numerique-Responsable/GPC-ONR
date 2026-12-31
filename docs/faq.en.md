---
title: "Frequently asked questions"
description: "Time needed, audience, priority calculation, Excel and LibreOffice compatibility, licence: answers to questions about the GPC-ONR grid."
---

# Frequently asked questions

## What is the GPC-ONR?

The GPC-ONR is a prioritisation grid for the targets of the Sustainable IT Objectives. This spreadsheet workbook helps an organisation assess collectively, target by target, the gap between what matters to it and what it actually does, then derive an order of action. The Institut du Numérique Responsable publishes the workbooks, data and documentation under the CC BY 4.0 licence, and the scripts under EUPL-1.2.

## What are the Sustainable IT Objectives (ONR)?

The ONR (*Objectifs du Numérique Responsable*) are the commitments of the charter of the Institut du Numérique Responsable, structured into 5 areas and 32 targets: Sobriety, Inclusion, CSR, Resilience and strategy, Management. The full list is in the [framework](referentiel-onr.md).

## Who is the tool for?

Organisations of any size that have adopted, or want to adopt, a sustainable IT approach: companies, micro-enterprises and SMEs, non-profits, local authorities and public bodies. It requires no particular technical skills and no prior documentation work.

## How long does it take to fill in the grid?

Allow two to three hours alone for a first pass over the 32 targets, and half a day to a full day as a group, depending on the number of participants. You can cover the areas separately, over several sessions. The [methodology](methodologie.md#organising-a-workshop) suggests a workshop schedule.

## Do we have to fill in all 32 targets?

No. The workbook counts a target that has not been assessed as still to be assessed and does not rank it. If a target is outside the organisation's scope, give it an importance of 0, which classifies it as “not relevant”. The two cases are distinct and read differently in the summary.

## How is the priority level calculated?

It combines the importance of the target (0 to 3) with its current level (1 to 4), using a fixed matrix that produces seven levels, from urgent action to not relevant. The details are in the [methodology](methodologie.md), and the machine-readable matrix is in [`data/matrice-priorisation.json`](https://institut-du-numerique-responsable.github.io/GPC-ONR/data/matrice-priorisation.json).

## What is the difference between the Template and the Example?

The **Template** is the blank workbook to use. The **Example** is a copy filled in for a fictional organisation, to show the level of detail expected; see the [annotated example](exemple-commente.md).

## Do we need Microsoft Excel?

No. The workbook opens with LibreOffice Calc, ONLYOFFICE, Google Sheets, Numbers or Excel. It contains no macros, only formulas and conditional formatting. The spreadsheet recalculates the priorities when you open the file.

## How do we compare two assessments?

Save a copy of the workbook for each assessment, with the date in the file name, and fill in the `Context` tab: participants and date. Then compare the indicators in the `Summary results` tab from one copy to the other. Keep the same group if possible: scores given by different people cannot be compared directly.

## Which languages are available?

The workbooks and this documentation exist in French, English and German. The French version prevails. The sector versions and the presentation page are in French only.

## Where can we find the original wording of the charter?

Since version 1.3.0, the workbooks have worded the targets in plain language. The original French wording of the charter is in the [appendix of the French framework](https://institut-du-numerique-responsable.github.io/GPC-ONR/referentiel-onr/#libelles-de-la-charte) and in the `libelle_charte` field of [`data/onr-referentiel.json`](https://institut-du-numerique-responsable.github.io/GPC-ONR/data/onr-referentiel.json).

## Can I reuse or adapt the grid?

Yes, including commercially. The workbooks, data and documentation are under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en) licence: cite the Institut du Numérique Responsable as the source and indicate your changes. The scripts are under [EUPL-1.2](https://interoperable-europe.ec.europa.eu/collection/eupl/eupl-text-eupl-12): if you distribute a modified version, distribute it under the same licence.

## Is the tool an audit or a certification?

Neither. It is an instrument for self-assessment and internal dialogue. It gives no compliance score and no label, and does not replace an assessment by a third party.

## How do I cite the GPC-ONR?

The citation metadata is in [`CITATION.cff`](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/blob/main/CITATION.cff), in Citation File Format 1.2.0, readable by GitHub, Zenodo and reference managers.

## How do I contribute?

See [`CONTRIBUTING.md`](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/blob/main/CONTRIBUTING.md) (in French). Contributions go through a pull request with signed-off commits (DCO, `git commit -s`).
