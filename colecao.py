"""Collection manager for user's card collection."""

import csv

class Colecao:
    def __init__(self, csv_path):
        self.csv_path = csv_path
        self.cartas = set()
        self._load()

    def _load(self):
        with open(self.csv_path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            for row in reader:
                if row:
                    nome = row[0].strip()
                    self.cartas.add(nome)

    def tem_carta(self, nome):
        return nome in self.cartas

    def cartas_em_comum(self, deck_cartas):
        return [c for c in deck_cartas if self.tem_carta(c)]