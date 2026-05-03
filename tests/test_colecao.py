import os
import tempfile
from colecao import Colecao

def test_load_colecao_from_csv():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write("Lightning Bolt,1R,Instant\n")
        f.write("Forest,0,Land\n")
        f.flush()
        f.close()
        c = Colecao(f.name)
        assert "Lightning Bolt" in c.cartas
        assert c.tem_carta("Forest") == True
        os.unlink(f.name)

def test_nao_tem_carta():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write("Lightning Bolt,1R,Instant\n")
        f.flush()
        f.close()
        c = Colecao(f.name)
        assert c.tem_carta("Ancestral Recall") == False
        os.unlink(f.name)