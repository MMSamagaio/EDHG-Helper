from deck import DeckParser

def test_parse_simple_deck():
    content = "4x Lightning Bolt\n3x Forest\n1x Emrakul"
    parser = DeckParser()
    cartas = parser.parse_content(content)
    assert "Lightning Bolt" in cartas
    assert "Forest" in cartas
    assert "Emrakul" in cartas
    assert cartas.count("Lightning Bolt") == 4

def test_parse_no_quantity():
    content = "Forest\nLightning Bolt"
    parser = DeckParser()
    cartas = parser.parse_content(content)
    assert len(cartas) == 2
