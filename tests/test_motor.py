import unittest,sys,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'skills/acervo/scripts'))
from motor import relatorio

class TestAcervo(unittest.TestCase):
    def setUp(self):
        self.d=json.loads((root/'tests/diario.json').read_text(encoding='utf8'))
        self.b=self.d['itens'][1]
    def test_identidade(self):
        r=relatorio(self.d)
        self.assertEqual(r['sobreposicoes'],[])
        self.assertEqual(r['revisar_identidades'],[['f01','f02']])
    def test_diario(self):
        self.assertEqual(relatorio(self.d)['diario'],{'f01':dict(usos=3,n=2,media=4),'f02':dict(usos=0,n=0,media=None)})
    def test_desejo(self):
        self.b.update(nome='Folha',estado='desejo')
        r=relatorio(self.d)
        self.assertTrue(r['sobreposicoes'][0]['candidato'])
        self.assertEqual(r['disponiveis'],['f01'])
    def test_veto(self):
        self.b.update(nome='Brisa',evita_em=['TRABALHO'])
        self.d['perfil']['prioridades']=['trabalho']
        r=relatorio(self.d)
        self.assertEqual(r['sobreposicoes'],[])
        self.assertEqual(r['cobertura']['trabalho'],['f01'])
    def test_esgotado(self):
        self.b.update(nome='Noite',estado='esgotado')
        self.assertEqual(relatorio(self.d)['disponiveis'],['f01'])
    def test_teto(self):
        self.d['perfil']['teto_brl']=0
        with self.assertRaises(ValueError): relatorio(self.d)
        del self.d['perfil']['orcamento']
        relatorio(self.d)
    def test_invalido(self):
        self.d['perfil']['orcamento']['teto']=-1
        with self.assertRaises(ValueError): relatorio(self.d)
if __name__=='__main__': unittest.main()
