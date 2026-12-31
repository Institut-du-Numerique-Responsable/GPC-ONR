---
title: "Sustainable IT and the SDGs: mapping table"
description: "How the 32 sustainable IT targets contribute to the 17 Sustainable Development Goals, with coverage indicators."
---

# SDG coverage

How the 32 ONR targets contribute to the 17 Sustainable Development Goals (SDGs) of the 2030 Agenda, and which indicators to follow to observe this coverage.

!!! note "Proposal to be validated"
    This mapping is a working proposal. It rests on expert judgement and must be reviewed collectively before any public use. The data is in [`data/onr-odd.csv`](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/blob/main/data/onr-odd.csv) (in French).

## Method

Each ONR target is linked to **SDG targets** (for example `12.5`), not just to SDGs. There are two types of link:

| Link | Weight | Meaning |
|---|---|---|
| Main | 2 | The ONR target responds directly to the SDG target. Only one per ONR target. |
| Contributory | 1 | The ONR target contributes to it indirectly or partially. |

Each link in the data file has a one-sentence justification.

## Mapping table

| Target | In brief | Main SDG target | Contributory SDG targets |
|---|---|---|---|
| `1.1` | Know where our equipment comes from, how long it is used and where it ends up. | **12.2** | 12.5, 13.2, 7.3 |
| `1.2` | Keep equipment for longer, even once it is paid for. | **12.5** | 12.2, 8.4 |
| `1.3` | Make websites and applications that use little and are really useful. | **9.4** | 12.2, 13.2 |
| `1.4` | Adopt habits that save equipment, energy and supplies. | **12.2** | 7.3, 15.2 |
| `1.5` | Stop throwing away: repair, reuse, recycle. | **12.5** | 8.5, 11.6, 3.9 |
| `1.6` | Run digital technology on renewable electricity. | **7.2** | 13.2 |
| `1.7` | Use AI only when it is really useful, and choose the least resource-hungry option. | **12.2** | 7.3, 9.4 |
| `1.8` | Know what AI costs the planet, and bring it down. | **12.6** | 13.2, 6.4, 7.3 |
| `2.1` | Buy with social and ecological impact in mind, not just price. | **12.7** | 8.7, 8.8 |
| `2.2` | Make websites and applications that people with disabilities can use, and measure where we stand. | **10.2** | 9.c, 4.5 |
| `2.3` | Make tools that are simple, easy to use and really used. | **10.2** | 9.c, 4.4 |
| `2.4` | Ask future users for their opinion, and deliver only what they need. | **16.7** | 10.2 |
| `2.5` | Make sure that AI treats everyone properly. | **10.3** | 5.1, 16.b |
| `3.1` | Use data sensibly, with people and the planet in mind. | **12.8** | 12.2, 16.10 |
| `3.2` | Do not trap users with misleading screens. | **16.10** | 12.8, 16.3 |
| `3.3` | Ask only for the data that is really needed. | **16.10** | 12.2 |
| `3.4` | Recruit diverse profiles into digital jobs. | **10.2** | 5.5, 8.5 |
| `3.5` | Care about the people who make digital technology and keep it running. | **8.8** | 8.7, 3.4 |
| `3.6` | Set clear rules on data and AI, and follow them. | **16.6** | 16.10, 10.3 |
| `3.7` | Take a responsible approach, and make it known. | **12.6** | 17.17 |
| `3.8` | Tell people they are talking to a machine, and keep a human who decides. | **16.6** | 16.7, 16.10 |
| `4.1` | Measure our impacts with the same methods as others, so that we can compare. | **17.19** | 17.18, 12.6 |
| `4.2` | Check whether our services keep their promises over time, and say so. | **16.6** | 17.19, 12.6 |
| `4.3` | Keep innovating, while measuring the impact and stating it clearly. | **9.5** | 12.6 |
| `4.4` | Keep control of our data, our tools and our suppliers. | **9.1** | 9.b, 16.10 |
| `5.1` | Ask what a new service is really for, and for whom. | **10.2** | 9.5, 1.4 |
| `5.2` | Recognise internal initiatives that improve everyone's work. | **8.8** | 3.4, 17.17 |
| `5.3` | Ask the people concerned for their opinion before deciding. | **17.17** | 16.7 |
| `5.4` | Leave an organisation in which those who follow can still act. | **4.7** | 15.9, 13.3 |
| `5.5` | Follow a few simple indicators to see whether we are making progress. | **17.19** | 12.6, 16.6 |
| `5.6` | Propose improvements, even when they are not digital. | **12.2** | 9.5 |
| `5.7` | Choose with the teams, not for them. | **8.8** | 4.4, 16.7 |

## Coverage indicators

The `scripts/couverture_odd.py` script calculates all the indicators below:

```bash
python3 scripts/couverture_odd.py                # example grid
python3 scripts/couverture_odd.py my-grid.json   # your grid
```

### Structural indicators

They describe the framework itself. They change only if the framework or the mapping changes.

| Code | Indicator | Calculation | Current value |
|---|---|---|---|
| S1 | SDG coverage | SDGs linked to at least one target / 17 | 15/17 (88%), of which 8/17 (47%) through a main link |
| S2 | SDG target coverage | Distinct SDG targets covered / 169 | 40/169 (24%) |
| S3 | Intensity per SDG | Sum of link weights (main 2, contributory 1) | From 0 (SDGs 2 and 14) to 30 (SDG 12) |
| S4 | Concentration | Share of the 3 most linked SDGs; Herfindahl index | 52%; 0.132 |
| S5 | Balance of the pillars | Intensity per pillar of the 2030 Agenda (5 Ps) | Prosperity 35%, Planet 31%, Peace 18%, People 9%, Partnership 8% |
| S6 | Orphan SDGs | SDGs without any link | SDG 2 (hunger) and SDG 14 (life below water) |

Key points:

- **Two SDGs dominate**: SDG 12 (responsible consumption) and SDG 16 (institutions) account for 43% of the total intensity. SDGs 8, 9 and 10 follow with equal weight.
- **The “People” pillar is weak (9%)**: health (SDG 3), education (SDG 4) and gender equality (SDG 5) appear only as secondary contributions.
- **Climate (SDG 13) is never a main link**, although 5 targets refer to it. A target dedicated to greenhouse gas emissions from digital technology would fill this gap.
- **Water (SDG 6) appears only through AI** (target 1.8). Yet data centres and equipment manufacturing consume a lot of it.
- SDGs 2 and 14 remain orphans. This is to be expected for a digital framework and should not be forced.

### Assessment indicators

They apply to a completed grid and weight each link by the importance given to the target. A target without a score is ignored. An SDG with no scored target appears as “n.c.” (not calculated).

| Code | Indicator | Calculation | How to read it |
|---|---|---|---|
| E1 | Relevance of the SDG | Σ(weight × importance) / Σ(weight × 3) | Place of the SDG among the organisation's priorities |
| E2 | Performance on the SDG | Σ(weight × importance × (performance − 1) / 3) / Σ(weight × importance) | 0% = no linked target achieved, 100% = all achieved |
| E3 | Effective coverage | SDGs with an E2 performance of at least 2/3 / relevant SDGs | Share of SDGs on which the organisation is already really acting |
| E4 | Tension | Linked targets at the “urgent” or “priority” level | SDGs on which to focus efforts first |

Follow these indicators in each assessment campaign. Comparing two campaigns, SDG by SDG, shows where the organisation is making progress.

In the example grid, only targets in the Sobriety area have scores. Only one of the six SDGs concerned (SDG 8) reaches a performance of 2/3. SDGs 7, 12 and 13 concentrate the targets under tension (1.1, 1.3, 1.7 and 1.8).
