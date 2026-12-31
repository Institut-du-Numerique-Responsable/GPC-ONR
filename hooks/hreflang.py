"""Rend les liens hreflang conformes : adresses complètes, vraies traductions seulement, langue par défaut.

Le thème écrit des adresses relatives et renvoie vers l'accueil anglais ou allemand les
pages qui n'existent qu'en français. Les moteurs de recherche ignorent ces liens.
"""
import re
from urllib.parse import urljoin

LIEN = re.compile(r'\s*<link rel="alternate" href="[^"]*" hreflang="[^"]*">')


def on_post_page(output, page, config):
    pages = getattr(page.file, "alternates", {})
    urls = {langue: urljoin(config["site_url"], fichier.url) for langue, fichier in pages.items()}
    liens = ""
    if len(urls) > 1:
        # Anglais pour les visiteurs dont la langue n'est pas traduite (néerlandais, italien…).
        urls["x-default"] = urls.get("en", page.canonical_url)
        liens = "".join(f'\n      <link rel="alternate" href="{u}" hreflang="{l}">' for l, u in urls.items())
    output = LIEN.sub("", output)
    return output.replace("</head>", f"{liens}\n  </head>", 1)
