---
title: "Häufige Fragen"
description: "Dauer, Zielgruppe, Berechnung der Prioritäten, Excel und LibreOffice, Lizenz: Antworten auf Fragen zum Raster GPC-ONR."
---

# Häufige Fragen

## Was ist die GPC-ONR?

Die GPC-ONR ist ein Raster zur Priorisierung der Zielvorgaben der verantwortungsvollen Digitalisierung. Mit dieser Arbeitsmappe bewertet eine Organisation gemeinsam und für jede Zielvorgabe den Abstand zwischen dem, was ihr wichtig ist, und dem, was sie tatsächlich tut. Daraus leitet sie eine Reihenfolge ab. Das Institut du Numérique Responsable veröffentlicht die Arbeitsmappen, die Daten und die Dokumentation unter der Lizenz CC BY 4.0 und die Skripte unter EUPL-1.2.

## Was sind die Ziele der verantwortungsvollen Digitalisierung (ONR)?

Die ONR (*Objectifs du Numérique Responsable*) sind die Verpflichtungen der Charta des Institut du Numérique Responsable, gegliedert in 5 Bereiche und 32 Zielvorgaben: Suffizienz, Inklusion, CSR, Resilienz und Strategie, Management. Die vollständige Liste steht im [Referenzrahmen](referentiel-onr.md).

## An wen richtet sich das Werkzeug?

An Organisationen jeder Größe, die sich für eine verantwortungsvolle Digitalisierung einsetzen oder damit beginnen möchten: Unternehmen, KMU, Vereine, Gebietskörperschaften und öffentliche Einrichtungen. Es erfordert weder besondere technische Kenntnisse noch vorbereitende Dokumentationsarbeit.

## Wie lange dauert das Ausfüllen?

Rechnen Sie allein mit zwei bis drei Stunden für einen ersten Durchgang durch die 32 Zielvorgaben, in der Gruppe je nach Teilnehmerzahl mit einem halben bis ganzen Tag. Sie können die Bereiche einzeln in mehreren Sitzungen bearbeiten. Die [Methodik](methodologie.md#einen-workshop-organisieren) schlägt einen Workshop-Ablauf vor.

## Müssen wir alle 32 Zielvorgaben ausfüllen?

Nein. Die Arbeitsmappe zählt eine nicht bewertete Zielvorgabe als noch zu bewerten und stuft sie nicht ein. Liegt eine Zielvorgabe außerhalb des Bereichs Ihrer Organisation, geben Sie ihr die Bedeutung 0; sie gilt dann als „nicht relevant“. Die Zusammenfassung unterscheidet beide Fälle.

## Wie wird die Prioritätsstufe berechnet?

Aus der Bedeutung der Zielvorgabe (0 bis 3) und ihrem aktuellen Niveau (1 bis 4) nach einer festen Matrix mit sieben Stufen, von der dringenden Maßnahme bis zu „nicht relevant“. Einzelheiten stehen in der [Methodik](methodologie.md), die maschinenlesbare Matrix in [`data/matrice-priorisation.json`](https://institut-du-numerique-responsable.github.io/GPC-ONR/data/matrice-priorisation.json).

## Worin unterscheiden sich Vorlage und Beispiel?

Die **Vorlage** ist die leere Arbeitsmappe, die Sie ausfüllen. Das **Beispiel** ist eine für eine fiktive Organisation ausgefüllte Kopie und zeigt, wie ausführlich die Angaben sein sollten; siehe das [kommentierte Beispiel](exemple-commente.md).

## Brauchen wir Microsoft Excel?

Nein. Die Arbeitsmappe lässt sich mit LibreOffice Calc, ONLYOFFICE, Google Sheets, Numbers oder Excel öffnen. Sie enthält keine Makros, nur Formeln und bedingte Formatierungen. Das Programm berechnet die Prioritäten beim Öffnen der Datei neu.

## Wie vergleichen wir zwei Durchgänge?

Speichern Sie bei jedem Durchgang eine Kopie der Arbeitsmappe mit dem Datum im Dateinamen und füllen Sie das Blatt `Kontext` aus: Beteiligte und Datum. Vergleichen Sie dann die Kennzahlen im Blatt `Zusammenfassung` beider Kopien. Behalten Sie möglichst dieselbe Gruppe bei: Bewertungen verschiedener Personen lassen sich nicht direkt vergleichen.

## In welchen Sprachen gibt es die GPC-ONR?

Die Arbeitsmappen und diese Dokumentation gibt es auf Französisch, Englisch und Deutsch. Die französische Fassung ist maßgeblich. Die Branchenversionen und die Präsentationsseite gibt es nur auf Französisch.

## Wo finden wir den ursprünglichen Wortlaut der Charta?

Seit Version 1.3.0 sind die Zielvorgaben in den Arbeitsmappen in klarer Sprache formuliert. Der ursprüngliche französische Wortlaut der Charta steht im [Anhang des französischen Referenzrahmens](https://institut-du-numerique-responsable.github.io/GPC-ONR/referentiel-onr/#libelles-de-la-charte) und im Feld `libelle_charte` von [`data/onr-referentiel.json`](https://institut-du-numerique-responsable.github.io/GPC-ONR/data/onr-referentiel.json).

## Darf ich das Raster weiterverwenden oder anpassen?

Ja, auch kommerziell. Die Arbeitsmappen, die Daten und die Dokumentation stehen unter der Lizenz [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de): Nennen Sie das Institut du Numérique Responsable als Quelle und kennzeichnen Sie Ihre Änderungen. Die Skripte stehen unter [EUPL-1.2](https://interoperable-europe.ec.europa.eu/collection/eupl/eupl-text-eupl-12): Wenn Sie eine geänderte Fassung verbreiten, tun Sie dies unter derselben Lizenz.

## Ist das Werkzeug ein Audit oder eine Zertifizierung?

Weder noch. Es dient der Selbstbewertung und dem internen Dialog. Es vergibt keine Konformitätsnote und kein Label und ersetzt keine Bewertung durch Dritte.

## Wie zitiere ich die GPC-ONR?

Die Zitierdaten stehen in [`CITATION.cff`](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/blob/main/CITATION.cff) im Citation File Format 1.2.0, lesbar für GitHub, Zenodo und Literaturverwaltungen.

## Wie kann ich mitwirken?

Siehe [`CONTRIBUTING.md`](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/blob/main/CONTRIBUTING.md) (auf Französisch). Beiträge laufen über eine Pull Request mit abgezeichneten Commits (DCO, `git commit -s`).
