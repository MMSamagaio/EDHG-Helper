from compara import comparar_deck_colecao

def test_comparar_deck_com_colecao():
    deck_cartas = ["Lightning Bolt", "Forest", "Emrakul", "Ancestral Recall"]
    colecao = {"Lightning Bolt", "Forest"}

    resultado = comparar_deck_colecao(deck_cartas, colecao)

    assert resultado["tem"] == ["Lightning Bolt", "Forest"]
    assert resultado["nao_tem"] == ["Emrakul", "Ancestral Recall"]
    assert resultado["total"] == 4
    assert resultado["porcentagem"] == 50.0