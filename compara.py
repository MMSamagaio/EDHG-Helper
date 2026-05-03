"""Compare deck list against user's collection."""

def comparar_deck_colecao(deck_cartas, colecao_set):
    tem = [c for c in deck_cartas if c in colecao_set]
    nao_tem = [c for c in deck_cartas if c not in colecao_set]

    total = len(deck_cartas)
    porcentagem = (len(tem) / total * 100) if total > 0 else 0

    return {
        "tem": tem,
        "nao_tem": nao_tem,
        "total": total,
        "porcentagem": round(porcentagem, 1)
    }

def main(deck_path, colecao_path):
    from colecao import Colecao
    from deck import DeckParser

    parser = DeckParser()
    deck_cartas = parser.parse_file(deck_path)

    colecao = Colecao(colecao_path)

    resultado = comparar_deck_colecao(deck_cartas, colecao.cartas)

    print(f"\nDeck: {deck_path}")
    print(f"Collection: {colecao_path}")
    print(f"\nTotal cards: {resultado['total']}")
    print(f"In collection: {len(resultado['tem'])} ({resultado['porcentagem']}%)")
    print(f"Missing: {len(resultado['nao_tem'])}")
    print("\n--- Cards you HAVE ---")
    for c in resultado['tem']:
        print(f"  ✓ {c}")
    print("\n--- Cards you DON'T HAVE ---")
    for c in resultado['nao_tem']:
        print(f"  ✗ {c}")

    return resultado