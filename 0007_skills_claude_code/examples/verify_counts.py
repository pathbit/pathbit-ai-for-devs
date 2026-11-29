#!/usr/bin/env python3
"""Verifica as quatro contagens do exercício com a base de demonstração."""

import argparse
import json
from urllib.parse import urlencode, urlsplit
from urllib.request import urlopen


CASES = (
    ({"categoria": "Engenharia", "busca": "Node", "limit": 2}, ["Node no Linux", "Node com Express"]),
    ({"categoria": "Engenharia", "busca": "Node", "limit": 50}, ["Node no Linux", "Node com Express", "Node e SQLite"]),
    ({"categoria": "Engenharia", "limit": 50}, ["Node no Linux", "Node com Express", "Git para projetos", "Node e SQLite"]),
    ({"categoria": "Engenharia", "busca": "Node", "fonte": "Fonte A", "limit": 50}, ["Node com Express", "Node e SQLite"]),
)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default="http://127.0.0.1:19807")
    base = parser.parse_args().url.rstrip("/")
    url = urlsplit(base)
    if (url.scheme, url.hostname) != ("http", "127.0.0.1") or any(
        (url.username, url.path, url.query, url.fragment)
    ):
        parser.error("Use a URL HTTP de loopback da cópia do Agregador.")

    for filters, expected in CASES:
        path = "/artigos?" + urlencode(filters)
        try:
            with urlopen(base + path, timeout=5) as response:
                articles = json.load(response)
        except (OSError, ValueError) as error:
            raise SystemExit(f"{path}: {error}") from error
        if not isinstance(articles, list):
            raise SystemExit(f"{path}: a API precisa retornar uma lista de artigos.")
        titles = [article.get("titulo") if isinstance(article, dict) else None for article in articles]
        if titles != expected:
            raise SystemExit(f"{path}: títulos esperados {expected}; encontrados {titles}. Confira a semeadura counts.")
        print(f"{path} → {len(titles)}")


if __name__ == "__main__":
    main()
