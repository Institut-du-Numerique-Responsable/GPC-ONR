#!/usr/bin/env python3
"""Construit les classeurs traduits de la GPC-ONR à partir des classeurs français.

Pour chaque langues/<code>.json, écrit la grille vierge et l'exemple dans langues/<code>/.
Le script remplace les textes au niveau XML, sans bibliothèque tierce : formules,
graphiques, validations et mises en forme restent ceux des classeurs français.
Il échoue si un texte affiché n'a pas de traduction.

Usage : python3 scripts/build_langues.py
Le résultat est déterministe : relancer le script sans rien changer ne modifie aucun fichier.
"""
import html
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LETTRES = re.compile(r"[^\W\d_]{2}")
ATTRIBUTS = "prompt|promptTitle|error|errorTitle"


def echapper(texte):
    return html.escape(texte, quote=False)


class Traducteur:
    def __init__(self, langue):
        self.langue = langue
        self.textes = {k.strip(): v for k, v in langue["textes"].items()}
        self.manquants = set()

    def texte(self, source):
        """Traduit un texte affiché en gardant les espaces de début (retraits des listes)."""
        cle = source.strip()
        if not LETTRES.search(cle):
            return source
        if cle in self.textes:
            return source[: len(source) - len(source.lstrip())] + self.textes[cle]
        if cle.endswith("…"):  # extrait calculé par LEFT() dans la synthèse
            n = len(cle) - 1
            for fr, traduit in self.textes.items():
                if fr.startswith(cle[:-1]):
                    return traduit if len(traduit) <= n else traduit[:n] + "…"
        if cle not in self.langue["formules"]:
            self.manquants.add(cle)
        return self.langue["formules"].get(cle, source)

    def bloc(self, m):
        """Traduit un paragraphe ou une chaîne. Le texte va dans le segment le plus long,
        pour garder la mise en forme principale quand seuls quelques mots sont en gras."""
        motif = r"(<(?:\w+:)?t(?: [^>]*)?>)(.*?)(</(?:\w+:)?t>)"
        segments = [html.unescape(t) for _, t, _ in re.findall(motif, m[0], re.S)]
        source = "".join(segments)
        if not source:
            return m[0]
        principal = max(range(len(segments)), key=lambda i: len(segments[i]))
        sorties = iter([echapper(self.texte(source)) if i == principal else "" for i in range(len(segments))])
        return re.sub(motif, lambda s: s[1] + next(sorties) + s[3], m[0], flags=re.S)

    def formule(self, m):
        """Traduit les textes entre guillemets d'une formule ou d'une règle de couleur."""
        table = {**self.textes, **self.langue["formules"], **self.langue["couleurs"]}

        def litteral(s):
            if LETTRES.search(s[1]) and s[1] not in table:
                self.manquants.add(s[1])
            return f'"{table.get(s[1], s[1])}"'

        return m[1] + echapper(re.sub(r'"([^"]*)"', litteral, html.unescape(m[2]))) + m[3]

    def attribut(self, m):
        valeur = html.escape(self.texte(html.unescape(m[2]))).replace("\n", "&#10;")
        return f'{m[1]}="{valeur}"'

    def partie(self, nom, xml):
        for fr, traduit in self.langue["feuilles"].items():
            xml = xml.replace(f"'{fr}'!", f"'{traduit}'!")
        if nom == "xl/workbook.xml":
            for fr, traduit in self.langue["feuilles"].items():
                xml = xml.replace(f'<sheet name="{fr}"', f'<sheet name="{traduit}"')
        elif nom == "docProps/app.xml":
            for fr, traduit in self.langue["feuilles"].items():
                xml = xml.replace(f"<vt:lpstr>{fr}</vt:lpstr>", f"<vt:lpstr>{traduit}</vt:lpstr>")
        elif nom == "docProps/core.xml":
            xml = re.sub(r"(<dc:title>).*?(</dc:title>)", lambda m: m[1] + echapper(self.langue["titre"]) + m[2], xml)
        elif nom.startswith("xl/worksheets/sheet"):
            xml = re.sub(r"<(\w+:)?is>.*?</(\w+:)?is>", self.bloc, xml, flags=re.S)
            xml = re.sub(
                r'(<(?:\w+:)?c [^>]*t="str"[^>]*>(?:<(?:\w+:)?f[^>]*?(?:/>|>[^<]*</(?:\w+:)?f>))?<(?:\w+:)?v[^>]*>)([^<]*)(<)',
                lambda m: m[1] + echapper(self.texte(html.unescape(m[2]))) + m[3], xml)
            xml = re.sub(r"(<(?:\w+:)?(?:f|formula)(?: [^>]*[^/])?>)([^<]*)(<)", self.formule, xml)
            xml = re.sub(rf'(?<= )({ATTRIBUTS})="([^"]*)"', self.attribut, xml)
            xml = re.sub(r'(?<= text=")([^"]*)', lambda m: self.langue["couleurs"].get(m[1], m[1]), xml)
        elif nom.startswith("xl/comments"):
            xml = re.sub(r"<comment .*?</comment>", self.bloc, xml, flags=re.S)
        elif "drawing" in nom or "/charts/chart" in nom:
            xml = re.sub(r"<(\w+:)p(?: [^>]*)?>.*?</\1p>", self.bloc, xml, flags=re.S)
            xml = re.sub(r"(<(?:\w+:)?v>)([^<]*)(</)",
                         lambda m: m[1] + echapper(self.texte(html.unescape(m[2]))) + m[3], xml)
            xml = re.sub(r'lang="fr-\w+"', f'lang="{self.langue["langue"]}"', xml)
        return xml

    def chaines(self, xml, utilisees):
        """Traduit les chaînes partagées et vide celles qu'aucune cellule n'affiche."""
        numero = iter(range(10**6))

        def une(m):
            if next(numero) in utilisees:
                return self.bloc(m)
            return "<si><t/></si>"

        return re.sub(r"<si>.*?</si>|<si/>", une, xml, flags=re.S)


def construire(source, sortie, langue):
    traducteur = Traducteur(langue)
    with zipfile.ZipFile(source) as z:
        parts = {n: z.read(n) for n in z.namelist()}
    utilisees = set()
    for nom, donnees in parts.items():
        if nom.startswith("xl/worksheets/sheet"):
            motif = r'<(?:\w+:)?c [^>]*t="s"[^>]*><(?:\w+:)?v>(\d+)<'
            utilisees.update(map(int, re.findall(motif, donnees.decode("utf8"))))
    sortie.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(sortie, "w", zipfile.ZIP_DEFLATED) as z:
        for nom, donnees in parts.items():
            if nom == "xl/sharedStrings.xml":
                donnees = traducteur.chaines(donnees.decode("utf8"), utilisees).encode("utf8")
            elif nom.endswith(".xml"):
                donnees = traducteur.partie(nom, donnees.decode("utf8")).encode("utf8")
            info = zipfile.ZipInfo(nom, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, donnees)
    return traducteur.manquants


def main():
    erreurs = 0
    for fichier in sorted((ROOT / "langues").glob("*.json")):
        langue = json.loads(fichier.read_text(encoding="utf8"))
        for source, cible in langue["classeurs"].items():
            manquants = construire(ROOT / source, ROOT / "langues" / fichier.stem / cible, langue)
            for texte in sorted(manquants):
                print(f"{fichier.name} : traduction absente pour « {texte} »")
            erreurs += len(manquants)
            print(f"langues/{fichier.stem}/{cible}")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
