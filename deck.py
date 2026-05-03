"""Deck file parser for .txt exports from Moxfield/Archidekt."""

import re

class DeckParser:
    def parse_content(self, content):
        linhas = content.strip().split('\n')
        cartas = []
        for linha in linhas:
            linha = linha.strip()
            if not linha:
                continue
            match = re.match(r'^(\d+)x?\s+(.+)$', linha)
            if match:
                qtd = int(match.group(1))
                nome = match.group(2).strip()
                cartas.extend([nome] * qtd)
            else:
                cartas.append(linha)
        return cartas

    def parse_file(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            return self.parse_content(f.read())
