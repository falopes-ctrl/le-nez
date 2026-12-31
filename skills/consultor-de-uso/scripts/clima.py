"""Previsão horária para o centro da cidade. Fonte Open-Meteo."""
from datetime import date
from urllib.parse import urlencode
from urllib.request import urlopen
import json,sys,math

def endereco(lat,lon,dia):
    lat,lon=float(lat),float(lon)
    if not (-90<=lat<=90 and -180<=lon<=180):
        raise ValueError('Coordenadas inválidas')
    dia=date.fromisoformat(dia).isoformat()
    return 'https://api.open-meteo.com/v1/forecast?'+urlencode(dict(
        latitude=round(lat,2),longitude=round(lon,2),timezone='auto',
        start_date=dia,end_date=dia,hourly='temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation_probability'))

def selecionar(d,dia,hora):
    instante=dia+'T%02d:00'%int(hora)
    h=d['hourly']
    if h['time'].count(instante)!=1: raise ValueError('Hora ausente ou ambígua')
    i=h['time'].index(instante)
    r={'fonte':'Open-Meteo','local':instante,'fuso':d['timezone']}
    for k in ('temperature_2m','relative_humidity_2m','wind_speed_10m','precipitation_probability'):
        v=h[k][i]
        if v is not None and math.isfinite(v): r[k]=[v,d['hourly_units'][k]]
    if 'temperature_2m' not in r: raise ValueError('Sem temperatura')
    return r

if __name__=='__main__':
    try:
        lat,lon,dia,hora=sys.argv[1:]
        url=endereco(lat,lon,dia)
        with urlopen(url,timeout=8) as resp: dados=json.load(resp)
        print(json.dumps(dict(selecionar(dados,dia,hora),url=url)))
    except (ValueError,KeyError,TypeError,IndexError,OSError):
        sys.exit('Previsão indisponível. Verifique destino, data e hora.')
