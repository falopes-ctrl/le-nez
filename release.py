"""Valida e empacota a atualização. Execute antes de cada versão."""
import json,re,sys,zipfile
if not __debug__: raise RuntimeError("Run without -O")
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root/'skills'/n/'scripts') for n in ('acervo','consultor-de-uso')]
from clima import endereco,selecionar
from resumo import resumo
def read(p):return (root/p).read_text(encoding='utf8')
a,b=[json.loads(read(p)) for p in ['plugin.json','.codex-plugin/plugin.json']]
assert a['version']==b['version'] and a['name']==b['name']=='le-nez'
assert a['extensions']['com.openai']['interface']==b['interface']
skills=list(root.glob('skills/*/SKILL.md'))
assert len(skills)==19
for p in skills:
    s=read(p)
    assert s.startswith('---\nname: '+p.parent.name+'\ndescription: ') and json.loads(s.splitlines()[2][13:])
for p in root.glob('skills/**/*.md'):
    for link in re.findall(r'\]\((?!https?:)([^)]+)\)',read(p)):
        assert (p.parent/link).is_file(),link
s=read('skills/le-nez/SKILL.md').split('## Método')[0]
assert len(set(re.findall('/[a-z]+',s)))==28
for n in re.findall('→ ([a-z-]+)',s):assert (root/'skills'/n/'SKILL.md').exists()
for n,term in [('compra','vendedor efetivo'),('consultor-de-uso','não usar'),('curadoria','🇴🇲 Omã'),('atelier','fitas separadas'),('acervo','moeda')]:
    assert term in read('skills/'+n+'/SKILL.md')
d=json.loads(read('tests/diario.json'))
d['compras']=[dict(id='f01',moeda=m,total=t) for m,t in [('EUR',0.1),('EUR',0.2),('BRL',50)]]
assert resumo(d)['gastos_documentados']=={'EUR':'0.3','BRL':'50'}
d['compras'][0]['total']=-1
try:resumo(d)
except ValueError:pass
else:raise AssertionError()
assert 'timezone=auto' in endereco(-23,-46,'2026-12-30')
h=dict(time=['2026-12-30T13:00'],temperature_2m=[26],relative_humidity_2m=[60],wind_speed_10m=[5],precipitation_probability=[None])
r=selecionar(dict(hourly=h,hourly_units={k:k for k in h},timezone='America/Sao_Paulo'),'2026-12-30',13)
assert r['temperature_2m'][0]==26 and 'precipitation_probability' not in r
import importlib.util
spec=importlib.util.spec_from_file_location('test_motor',root/'tests/test_motor.py')
test=importlib.util.module_from_spec(spec)
spec.loader.exec_module(test)
TestAcervo=test.TestAcervo
import unittest
assert unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(TestAcervo)).wasSuccessful()
paths=[root/'assets/le-nez.png',root/'plugin.json',root/'.codex-plugin/plugin.json']+[p for p in root.glob('skills/**/*') if p.is_file() and p.suffix in ('.json','.md','.py')]
(root/'dist').mkdir(exist_ok=True)
out=root/'dist'/('LE-NEZ-'+a['version']+'.zip')
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for p in paths: z.write(p,p.relative_to(root).as_posix())
with zipfile.ZipFile(out) as z:
    assert len(json.loads(read('tests/scenarios.json')))==25
    assert z.read('assets/le-nez.png').startswith(bytes.fromhex('89504e470d0a1a0a'))
    assert not z.testzip() and len(z.namelist())==len(paths)
print(len(skills),'skills, 28 atalhos,',len(paths),'arquivos',out)
