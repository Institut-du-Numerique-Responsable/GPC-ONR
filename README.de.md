# GPC-ONR: Raster zur Priorisierung der Zielvorgaben der verantwortungsvollen Digitalisierung

🇫🇷 [Auf Französisch lesen](README.md) · 🇬🇧 [Auf Englisch lesen](README.en.md)

[![Lizenz der Skripte: EUPL-1.2](https://img.shields.io/badge/Skripte-EUPL--1.2-blue.svg)](LICENSE)
[![Lizenz der Inhalte: CC BY 4.0](https://img.shields.io/badge/Inhalte-CC%20BY%204.0-blue.svg)](LICENSES/CC-BY-4.0.txt)
[![Institut du Numérique Responsable](https://img.shields.io/badge/Herausgeber-INR-orange.svg)](https://institutnr.org/)

**Ein freies Werkzeug zur Selbstbewertung und gemeinsamen Priorisierung für Organisationen, die sich für eine verantwortungsvolle Digitalisierung einsetzen.**

Die GPC-ONR (*Grille de Priorisation des Cibles des Objectifs du Numérique Responsable*) hilft einer Organisation, eine einfache Frage zu beantworten: **Mit welchen** der 32 Zielvorgaben der verantwortungsvollen Digitalisierung (*Objectifs du Numérique Responsable*, ONR) **sollten Sie beginnen?** Für jede Zielvorgabe vergleicht das Raster die Bedeutung für die Organisation mit dem aktuellen Stand und leitet daraus eine Reihenfolge ab.

Es unterstützt eine gemeinsame Entscheidung. Es vergibt weder eine Konformitätsnote noch ein Label.

## Arbeitsmappe herunterladen

> **[⬇ Leere Vorlage (Excel)](langues/de/GPC-ONR_DE_Vorlage.xlsx)**
>
> **[⬇ Ausgefülltes Beispiel (Excel)](langues/de/GPC-ONR_DE_Beispiel.xlsx)**

Sie brauchen nichts weiter zu installieren. Die Datei lässt sich mit Excel, LibreOffice Calc, Numbers oder Google Sheets öffnen und enthält keine Makros.

Die [Online-Dokumentation](https://institut-du-numerique-responsable.github.io/GPC-ONR/de/) gibt es auf Deutsch, die [Versionen für Gebietskörperschaften und Hochschulen](secteurs/README.md) nur auf Französisch.

## Erste Schritte

1. Öffnen Sie die Arbeitsmappe.
2. Füllen Sie das Blatt **`Kontext`** aus: Organisation, Beteiligte, Datum. So können Sie spätere Bewertungen vergleichen.
3. Gehen Sie die Blätter **`ONR 1`** bis **`ONR 5`** durch. Bewerten Sie für jede Zielvorgabe die **Bedeutung** (0 bis 3) und den **aktuellen Stand** (1 bis 4). Beschreiben Sie dann Vorteile und Risiken, bereits Umgesetztes, Stärken und Schwächen sowie die vorgeschlagenen Maßnahmen.
4. Lesen Sie die Blätter **`Detaillierte Ergebnisse`** und **`Zusammenfassung`**: Die dringenden und prioritären Zielvorgaben bilden Ihren ersten Aktionsplan.

> [!TIP]
> Füllen Sie das Raster zuerst allein aus, um einen Überblick zu gewinnen, und danach in der Gruppe. Den Reifegrad erkennen Sie am Unterschied zwischen zwei Bewertungen.

## Die 5 Bereiche und 32 Zielvorgaben

| Bereich | Verpflichtung | Thema | Zielvorgaben |
|---|---|---|---|
| **ONR 1: Suffizienz** | Digitale Werkzeuge so nutzen, dass weniger Ressourcen verbraucht und ihre Auswirkungen auf die Umwelt verringert werden | Umwelt | 8 |
| **ONR 2: Inklusion** | Nachhaltige digitale Dienste entwickeln, die alle nutzen können | Barrierefreiheit | 5 |
| **ONR 3: CSR** | Digitale Technologien ethisch und verantwortungsvoll nutzen | Ethik | 8 |
| **ONR 4: Resilienz und Strategie** | Verantwortungsvolle Digitalisierung nutzen, damit die Organisation Schwierigkeiten bewältigen und sich anpassen kann | Resilienz | 4 |
| **ONR 5: Management** | Der Arbeit Sinn geben und die Menschen und Ressourcen schützen, die unsere Tätigkeiten brauchen | Werte | 7 |

Den vollständigen Text finden Sie unter [Die 32 Zielvorgaben](docs/referentiel-onr.de.md) und im Blatt **`ONR-Liste`** der Arbeitsmappe. Die Ziele stammen aus der [Charta für verantwortungsvolle Digitalisierung](https://charter.isit-europe.org/?lang=de_DE).

## So wird die Priorität berechnet

| Bedeutung \ Aktueller Stand | 1: überhaupt nicht erreicht | 2: teilweise erreicht | 3: auf dem Weg, erreicht zu werden | 4: erreicht |
|---|---|---|---|---|
| **3: sehr wichtig** | 🔴 Dringend | 🟠 Prioritär | 🟡 Mittelfristig | 🟢 Konsolidierung |
| **2: wichtig** | 🟠 Prioritär | 🟡 Mittelfristig | 🟢 Konsolidierung | ⚪ Nicht prioritär |
| **1: wenig wichtig** | 🔵 Langfristig | 🔵 Langfristig | ⚪ Nicht prioritär | ⚪ Nicht prioritär |
| **0: nicht anwendbar** | ⚫ Nicht relevant | ⚫ Nicht relevant | ⚫ Nicht relevant | ⚫ Nicht relevant |

Eine leer gelassene Zielvorgabe zählt als **noch zu bewerten**, nie als nicht prioritär. Skalen und Vorgehen im Einzelnen: [Methodik](docs/methodologie.de.md). Siehe auch das [kommentierte Beispiel](docs/exemple-commente.de.md) und die [häufigen Fragen](docs/faq.de.md).

## Mitwirken

Die französische Fassung ist maßgeblich. Verbesserungen der deutschen Übersetzung sind willkommen, auch zum Sprachgebrauch in der Schweiz und in Belgien: Öffnen Sie ein [Issue](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/issues) oder schlagen Sie eine Änderung in [`langues/de.json`](langues/de.json) vor. Der [Leitfaden für Beiträge](CONTRIBUTING.md) liegt auf Französisch vor.

Alle Beteiligten finden Sie unter [Mitwirkende](docs/contributeurs.de.md).

## Lizenz

Das [Institut du Numérique Responsable](https://institutnr.org/) veröffentlicht die Arbeitsmappen, die Daten und die Dokumentation unter [CC BY 4.0](LICENSES/CC-BY-4.0.txt) und die Skripte unter [EUPL-1.2](LICENSE). Sie dürfen das Raster nutzen, anpassen und weitergeben, auch kommerziell, wenn Sie das INR als Quelle nennen.
