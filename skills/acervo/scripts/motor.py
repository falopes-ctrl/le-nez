"""LE NEZ. Relatório de inventário local, sem rede nem alterações no arquivo."""
import json, sys, unicodedata, math
from datetime import date
from itertools import chain, combinations, product
from pathlib import Path

DISP = {"frasco", "decant", "amostra"}
ESTADOS = DISP | {"desejo", "testado", "vendido", "esgotado", "pendente"}

def exigir(ok, msg):
    if not ok:
        raise ValueError(msg)

def normal(s):
    exigir(isinstance(s, str), "Texto esperado")
    return " ".join("".join(c for c in unicodedata.normalize("NFKD",s.casefold()) if not unicodedata.combining(c)).split())

def tags(v):
    exigir(isinstance(v,list) and all(normal(t) for t in v), "Lista de descritores inválida")
    return {normal(t) for t in v}

def numero(n):
    return type(n) in (int,float) and math.isfinite(n) and n >= 0

def relatorio(d):
    exigir(d["versao"] == 1 and type(d["revisao"]) is int and d["revisao"] >= 0, "Versão ou revisão inválida")
    p=d["perfil"]
    for k in ("gosta","evita","hipoteses","prioridades"):
        tags(p[k])
    exigir(p["teto_brl"] is None or numero(p["teto_brl"]), "Teto inválido")
    if p.get("orcamento") is not None:
        o=p["orcamento"]
        exigir(isinstance(o,dict) and numero(o.get("teto")), "Teto em outra moeda inválido")
        moeda=o.get("moeda")
        exigir(isinstance(moeda,str) and len(moeda)==3 and moeda.isascii() and moeda.isalpha(), "Moeda inválida")
        exigir(p["teto_brl"] is None, "Confirme qual orçamento usar")
    exigir(isinstance(d["itens"],list) and isinstance(d["usos"],list),"Itens e usos devem ser listas")
    identidades={}; ids={}; marcas={}; aromas={}; ocas={}; notas={}; usos={}
    for x in d["itens"]:
        i=x["id"]; e=x["estado"]
        exigir(normal(i) and i not in ids and e in ESTADOS, "ID repetido, vazio ou estado inválido")
        ids[i]=e
        key=tuple(normal(x[k]) for k in ("marca","nome","concentracao"))
        exigir(e=="pendente" or all(key),"Identificação incompleta. Use pendente")
        if e!="pendente":
            identidades[i]=key
            marcas.setdefault(key,[]).append(i)
        aromas[i]=tags(x["acordes"])
        ocas[i]=tags(x["ocasioes"])-tags(x.get("evita_em",[]))
        notas[i]=[]; usos[i]=0
    for u in d["usos"]:
        i=u["id"]
        exigir(i in ids, "Uso sem item")
        date.fromisoformat(u["data"])
        usos[i]+=1
        n=u.get("nota")
        if n is not None:
            exigir(numero(n) and n<=10,"Nota fora de 0 a 10")
            notas[i].append(n)
    ativos=[i for i in ids if ids[i] in DISP]
    pares=[]
    candidatos=[i for i in ids if ids[i]=="desejo"]
    for a,b in chain(combinations(ativos,2), product(ativos,candidatos)):
        if identidades[a]==identidades[b]: continue
        comuns=aromas[a]&aromas[b]; juntos=ocas[a]&ocas[b]
        if len(comuns)>=2 and 2*len(comuns)>=len(aromas[a]|aromas[b]) and juntos:
            pares.append(dict(ids=[a,b],acordes=sorted(comuns),ocasioes=sorted(juntos),candidato=ids[b]=="desejo"))
    return dict(revisao=d["revisao"],disponiveis=ativos,pendentes=[i for i in ids if ids[i]=="pendente"],
        revisar_identidades=[v for v in marcas.values() if len(v)>1],sobreposicoes=pares,
        cobertura={t:[i for i in ativos if normal(t) in ocas[i]] for t in p["prioridades"]},
        sem_mapeamento=[i for i in ativos if not ocas[i]],
        diario={i:dict(usos=usos[i],n=len(v),media=round(sum(v)/len(v),1) if v else None) for i,v in notas.items() if usos[i] or ids[i] in DISP})
if __name__=="__main__":
    if len(sys.argv)!=2: sys.exit("Uso: python motor.py acervo.json")
    try:
        data=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
        print(json.dumps(relatorio(data),indent=2,ensure_ascii=True))
    except (ValueError,TypeError,KeyError,OSError) as err:
        sys.exit("Revise o arquivo: "+str(err))
