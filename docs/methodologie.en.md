---
title: "Methodology: assess and prioritise the 32 targets"
description: "Fill in the grid in 5 steps: scoring scales, importance × current level matrix, reading the results and organising a workshop."
---

# GPC-ONR methodology

How to fill in the prioritisation grid for the targets of the Sustainable IT Objectives (ONR), and how the priority levels are calculated.

## Principle

The GPC-ONR does not measure compliance. It cross-references two judgements made collectively on each of the 32 ONR targets:

1. **the importance** of the target to the organisation;
2. **the current level** the organisation has reached on this target (its current performance).

The workbook combines the two scores and derives a **priority level**. You can use it both to structure the discussion and to build the action plan.

## Process in 5 steps

### 1. Fill in the context

`Context` tab. Fields to document before any assessment:

| Field | Purpose |
|---|---|
| Organisation | Entity for which the prioritisation is carried out |
| Progress | Current maturity in implementing the ONR |
| Policy and strategy documents | Existing or planned documents that help to identify priority targets |
| Sources of information | Relevant sources on the situation with regard to the targets |
| Department responsible | Department leading the prioritisation |
| Analysts | Names and job titles of the people taking part in the analysis |
| Person responsible | Person responsible for the analysis and follow-up |
| Date | Date of the analysis |

Above all, note who answers and when: this is what makes two assessments comparable.

### 2. Assess each target

Tabs `ONR 1` to `ONR 5`, one row per target. You enter data in the yellow cells; a help bubble shows the scale when you select a score cell. Scroll right to reach the actions column.

![ONR 1 tab of the completed example (screenshot of the French version): scores in yellow, coloured priority levels and proposed actions](https://institut-du-numerique-responsable.github.io/GPC-ONR/assets/capture-onr1.webp){ loading=lazy }

Columns to fill in:

| Column | Content | Type |
|---|---|---|
| Possible benefits and risks | What the target can bring, and what can go wrong | Text |
| Importance | Score from 0 to 3 | **Input** |
| Current level | Score from 1 to 4 (current performance) | **Input** |
| What is already done and what justifies the score | Measures in place, as known to the participants | Text |
| Skills needed | Team to involve, from 1 to 4 (see the scale below) | **Input** |
| Strengths and weaknesses | Internal analysis | Text |
| Priority level | Result | *Calculated* |
| Proposed actions to achieve the target | Concrete ideas that can be assigned | Text |

The text columns form the SWOT part: possible benefits and risks cover external factors (opportunities, threats), strengths and weaknesses cover internal ones.

### 3. Scoring scales

**Importance**: how much the target matters to the organisation.

| Score | Meaning |
|---|---|
| 3 | Very important |
| 2 | Important |
| 1 | Not very important |
| 0 | Not applicable: the target does not concern the organisation. The current level can then be left blank. |

**Current level**: where the organisation stands on this target.

| Score | Meaning |
|---|---|
| 4 | Achieved |
| 3 | On the way to being achieved |
| 2 | Partly achieved |
| 1 | Not achieved at all |

**Skills needed**: who must act to move the target forward.

| Score | Team to involve |
|---|---|
| 1 | The sustainable IT or CSR team alone |
| 2 | The sustainable IT / CSR team with the IT department |
| 3 | The sustainable IT / CSR team with a team outside IT (purchasing, HR, communication, etc.) |
| 4 | External support |

This score does not change the priority level. It helps to share out the work: for urgent and priority targets, the summary tab counts how many fall to each team.

A target that has not been assessed (importance or current level missing) has no priority: the summary counts it as still to be assessed, never as low priority. This lets you distinguish what you have not yet documented from what requires no action.

### 4. Read the prioritisation matrix

The workbook calculates a key, `importance × 10 + performance`, then assigns a level of action:

| Importance \ Current level | 1: not achieved at all | 2: partly achieved | 3: on the way to being achieved | 4: achieved |
|---|---|---|---|---|
| **3: very important** | Urgent action | Priority action | Medium-term action | Consolidation action |
| **2: important** | Priority action | Medium-term action | Consolidation action | Not a priority |
| **1: not very important** | Long-term action | Long-term action | Not a priority | Not a priority |
| **0: not applicable** | Not relevant | Not relevant | Not relevant | Not relevant |

The seven levels, from most to least pressing:

| Value | Level | How to read it |
|---|---|---|
| 6 | Urgent action | Very important target, not achieved at all |
| 5 | Priority action | Large gap between what is at stake and the actual situation |
| 4 | Medium-term action | Momentum under way, to be continued |
| 3 | Long-term action | Real issue, but one that can wait |
| 2 | Consolidation action | Progress to be secured over time |
| 1 | Not a priority | Neither a major issue nor a delay |
| 0 | Not relevant | Target outside the organisation's scope |

Machine-readable version of this matrix (in French): [`data/matrice-priorisation.json`](https://institut-du-numerique-responsable.github.io/GPC-ONR/data/matrice-priorisation.json).

### 5. Use the results

Read the **`Summary results`** tab from top to bottom:

1. **Key indicators**: targets to assess and assessed, share assessed, number of urgent or priority targets, share of targets achieved, share of priorities that have a proposed action.
2. **Comparison of the five ONR**: the same indicators area by area, to see where the assessment is progressing and where the urgent targets are concentrated.
3. **Where should you focus your efforts?**: two charts, the share of targets assessed and the number of urgent and priority targets per ONR.
4. **Understanding the scores and needs**: the distribution of targets by importance and current level, and the teams to involve for the priorities.
5. **Information to complete**: targets without a score, scores out of range, scores without a justification, priorities without skills or without a proposed action. Start here before presenting the results.
6. **Targets to address first**: the first ten priorities, with an extract of the proposed action.

![Top of the summary tab of the example (screenshot of the French version): key indicators, comparison of the five ONR and charts](https://institut-du-numerique-responsable.github.io/GPC-ONR/assets/capture-synthese.webp){ loading=lazy width=627 }

The **`Detailed results`** tab shows the 32 targets on a single page, with all the columns: it is the full list beyond the first ten priorities.

The rates cover the applicable targets that have been assessed. A proposed action does not mean that it has been carried out.

The targets classified as “urgent” and “priority” form your first-rank action plan, and their “Proposed actions to achieve the target” columns give its content.

## Conditions of validity

The workshop requires no documentary evidence. The scores rest on what the people interviewed know, and maturity shows in the progress between two assessments.

- **Two ways to use it.** Alone, for a quick first overview, or as a group with business teams, IT, purchasing and management. The two complement each other: the solo pass prepares the group session.
- **Iteration.** A grid filled in once gives a snapshot. Repeat the exercise at regular intervals with the same group: the gap between two editions measures maturity, not the absolute value of a score.
- **The group interviewed.** Record who answered in the `Context` tab. A score given by IT alone and a score given by a cross-functional panel cannot be read in the same way.

Use the “What is already done and what justifies the score” column to write down what the participants know about the measures already in place. It explains the score to the people who will read the grid later, including you at the next assessment.

## Organising a workshop

Allow half a day for a first group pass over the 32 targets, with 5 to 8 people.

| Time | Step | Advice |
|---|---|---|
| Before | Fill in the `Context` tab; do a solo pass | The solo pass identifies the targets that will be debated |
| 15 min | Present the tool and the scales | Show the [demonstration video](https://institut-du-numerique-responsable.github.io/GPC-ONR/presentation.html) (in French) |
| 2 h 30 | Score the 32 targets, area by area | First score the importance of all the targets in an area, then their current level; write the justification as you go |
| 30 min | Read the summary tab | Deal with the “Information to complete” block first |
| 15 min | Assign the actions for the urgent targets | One person responsible and one deadline per action |

If you disagree on a score, write both points of view in the justification: they will inform the next assessment.

## See also

- [The 32 ONR targets](referentiel-onr.md)
- [Annotated example](exemple-commente.md)
- [Frequently asked questions](faq.md)
