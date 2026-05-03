"""Synergy finder for EDH commanders."""

from scryfall_client import ScryfallClient

SYNERGY_TYPES = {
    "ramp": "commander gitrog mana dork ramp",
    "removal": "commander gitrog removal",
    "boardwipe": "commander boardwipe",
    "draw": "commander gitrog card draw",
    "wincon": "commander gitrog win condition"
}

def buscar_sinergias(commander, client=None, tipo=None):
    if client is None:
        client = ScryfallClient()

    results = {}
    tipos_a_buscar = [tipo] if tipo else SYNERGY_TYPES.keys()

    for syn_type in tipos_a_buscar:
        query = SYNERGY_TYPES[syn_type]
        cartas = client.search(query)[:10]  # Top 10 results
        results[syn_type] = [c["name"] for c in cartas]

    return results

def search_geral(query, client=None):
    if client is None:
        client = ScryfallClient()

    cartas = client.search(query)[:20]
    for c in cartas:
        print(f"  • {c['name']} ({c.get('mana_cost', '?')}) - {c.get('type_line', '')}")

    return cartas

def main(commander, tipo=None):
    client = ScryfallClient()
    sinergias = buscar_sinergias(commander, client, tipo)

    print(f"\nSynergy suggestions for: {commander}")
    for tipo, cartas in sinergias.items():
        print(f"\n--- {tipo.upper()} ---")
        for c in cartas:
            print(f"  • {c}")

    return sinergias