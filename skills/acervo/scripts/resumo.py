"""Relatório local. Valores em texto decimal para não misturar moedas."""
import json,sys
from pathlib import Path
from decimal import Decimal
from motor import relatorio, exigir, numero

def resumo(d):
    r=relatorio(d)
    gastos={}
    itens={x['id']:x for x in d['itens']}
    compras=d.get('compras',[])
    exigir(isinstance(compras,list),'Lista de compras inválida')
    for c in compras:
        i=c['id']
        exigir(i in itens and itens[i]['estado'] not in ('desejo','pendente'),'Compra sem item confirmado')
        moeda=c['moeda']
        exigir(isinstance(moeda,str) and moeda.isascii() and moeda.isalpha() and len(moeda)==3,'Confira moeda')
        exigir(numero(c['total']),'Total inválido')
        m=moeda.upper()
        gastos[m]=gastos.get(m,Decimal(0))+Decimal(str(c['total']))
    r['gastos_documentados']={m:format(v,'f') for m,v in gastos.items()}
    r['transacoes']=len(compras)
    return r

if __name__=='__main__':
    try:
        p,=sys.argv[1:]
        print(json.dumps(resumo(json.loads(Path(p).read_text(encoding='utf-8-sig'))),indent=2))
    except (ValueError,TypeError,KeyError,OSError,OverflowError):
        sys.exit('Confira arquivo, itens, valores e moedas.')
