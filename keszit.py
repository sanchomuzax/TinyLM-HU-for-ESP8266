#!/usr/bin/env python3
"""A magyar tanítóadat összeállítása és ellenőrzése. Kimenet: tanito-adat.json, teszt-kerdesek.json."""
import json, math, re, sys, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

from temak_beszelgetes import BESZELGETES, NEM_TUDOM
from temak_bovites import BOVITES
from temak_tudas import MUSZAKI, MUSZAKI_SABLONOK, SABLONOK, TUDAS

MAPPA = MAPPA_KOD = Path(__file__).resolve().parent
BETUK = set(" abcdefghijklmnopqrstuvwxyzáéíóöőúüű0123456789.,?!'\":;()-/+")
KIEJTVE_AZ = {"ssd"}  # betűzve olvassuk, magánhangzóval kezdődik
MAX_KERDES, MAX_VALASZ, TO_HOSSZ = 120, 159, 5

def ekezet_nelkul(s):
    return unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()

def szavak(s, hossz=None):
    return [w[:hossz] for w in re.findall(r"[a-z0-9]+", ekezet_nelkul(s))]

def uj_temak(szoveg=None):
    """A temak_uj.txt témái. Témánként két sor: "azonosító | válasz | névelő | alapalak | -ról/-ről alak | M" és "> kérdés; kérdés"."""
    if szoveg is None: szoveg = (MAPPA_KOD / "temak_uj.txt").read_text(encoding="utf-8")
    temak = []
    for sor in szoveg.splitlines():
        if not sor.strip() or sor.startswith("#"): continue
        if sor.startswith(">"):
            temak[-1]["kerdesek"] += [k.strip() for k in sor[1:].split(";") if k.strip()]
            continue
        mezok = [m.strip() for m in sor.split("|")]
        if len(mezok) != 6: raise ValueError("hat mező kell: " + sor)
        temak.append(dict(zip(("az", "valasz", "n", "a", "r", "muszaki"), mezok), kerdesek=[]))
    return temak

def osszeallit():
    tanito, teszt = [], []
    for i, (az, valasz, kerdesek, probak, kulcs) in enumerate(BESZELGETES + [NEM_TUDOM]):
        tanito += [dict(user=k, assistant=valasz, group=i, topic=az) for k in kerdesek + BOVITES.get(az, [])]
        teszt += [dict(prompt=k, expected_hint=kulcs, topic=az) for k in probak]
    alap = len(BESZELGETES) + 1
    for i, (az, valasz, n, a, r, kerdesek, probak, kulcs) in enumerate(TUDAS, alap):
        sablon = (SABLONOK + (MUSZAKI_SABLONOK if az in MUSZAKI else [])) if a else []
        osszes = list(dict.fromkeys([s.format(n=n, a=a, r=r) for s in sablon] + kerdesek + BOVITES.get(az, [])))
        tanito += [dict(user=k, assistant=valasz, group=i, topic=az) for k in osszes]
        teszt += [dict(prompt=k, expected_hint=kulcs, topic=az) for k in probak]
    for i, t in enumerate(uj_temak(), alap + len(TUDAS)):
        sablon = (SABLONOK + (MUSZAKI_SABLONOK if t["muszaki"] else [])) if t["a"] else []
        osszes = dict.fromkeys([s.format(n=t["n"], a=t["a"], r=t["r"]) for s in sablon] + t["kerdesek"])
        tanito += [dict(user=k, assistant=t["valasz"], group=i, topic=t["az"]) for k in osszes]
    return tanito, teszt

def ellenoriz(tanito, teszt):
    hibak, valasz, zsak = [], {}, defaultdict(set)
    for x in tanito:
        valasz[x["topic"]] = x["assistant"]
        zsak[tuple(sorted(set(szavak(x["user"], TO_HOSSZ))))].add(x["topic"])
        for mezo, hatar in (("user", MAX_KERDES), ("assistant", MAX_VALASZ)):
            if len(x[mezo]) > hatar: hibak.append("túl hosszú: " + x[mezo])
            if set(x[mezo]) - BETUK: hibak.append("tiltott betű %s: %s" % (set(x[mezo]) - BETUK, x[mezo]))
    for k, n in Counter(ekezet_nelkul(x["user"]) for x in tanito).items():
        if n > 1: hibak.append("ismétlődő kérdés: " + k)
    for z, t in zsak.items():
        if len(t) > 1: hibak.append("azonos szavak, más téma: %s %s" % (z, sorted(t)))
    ismert = {ekezet_nelkul(x["user"]) for x in tanito}
    for x in teszt:
        if ekezet_nelkul(x["prompt"]) in ismert: hibak.append("a próbakérdés a tanítóanyagban is benne van: " + x["prompt"])
        if x["expected_hint"] not in valasz[x["topic"]]: hibak.append("a kulcsszó nincs a válaszban: " + x["topic"])
        for t, v in valasz.items():
            if t != x["topic"] and x["expected_hint"] in v: hibak.append("a kulcsszó másik válaszban is szerepel: %s / %s" % (x["expected_hint"], t))
    for n, a in [(t[2], t[3]) for t in TUDAS] + [(t["n"], t["a"]) for t in uj_temak()]:
        if a and (n == "az") != (ekezet_nelkul(a)[0] in "aeiou" or a in KIEJTVE_AZ): hibak.append("hibás névelő: %s %s" % (n, a))
    return sorted(set(hibak))

def csak_uj(kerdesek, tanito):
    """Azok a kérdések, amelyeknek a szavai (sorrendtől és ragtól függetlenül) nem szerepeltek a tanításban."""
    zsak = lambda s: frozenset(szavak(s, TO_HOSSZ))
    ismert = {zsak(x["user"]) for x in tanito}
    return [x for x in kerdesek if zsak(x["prompt"]) not in ismert]

def bayes(tanito, teszt, hossz):
    """Egyszerű szózsák-osztályozó: megmutatja, a kérdésekből egyáltalán kitalálható-e a téma."""
    db, temak = defaultdict(Counter), Counter(x["topic"] for x in tanito)
    for x in tanito: db[x["topic"]].update(set(szavak(x["user"], hossz)))
    szotar = {w for c in db.values() for w in c}
    ismeretlen = ossz = 0; rossz = []
    for x in teszt:
        sz = set(szavak(x["prompt"], hossz)); ossz += len(sz); ismeretlen += len(sz - szotar)
        pont = {t: sum(math.log((db[t][w] + .1) / (temak[t] + .2)) for w in sz & szotar) for t in temak}
        tipp = max(pont, key=pont.get)
        if tipp != x["topic"]: rossz.append("%s -> %s" % (x["prompt"], tipp))
    return len(szotar), 1 - len(rossz) / len(teszt), ismeretlen / ossz, rossz

def main():
    tanito, teszt = osszeallit()
    hibak = ellenoriz(tanito, teszt)
    print("témák: %d, tanító kérdés: %d, próbakérdés: %d" % (len({x["topic"] for x in tanito}), len(tanito), len(teszt)))
    for nev, h in (("teljes szavak", None), ("szavak első 5 betűje", TO_HOSSZ)):
        n, pontos, ism, rossz = bayes(tanito, teszt, h)
        print("%s: szótár %d, eltalált téma %.0f%%, ismeretlen szó %.0f%%" % (nev, n, pontos * 100, ism * 100))
        if h: print("  mellétrafált:", *rossz, sep="\n   ")
    if hibak:
        print("HIBÁK:", *hibak, sep="\n  "); sys.exit(1)
    for nev, adat in (("tanito-adat.json", tanito), ("teszt-kerdesek.json", teszt)):
        (MAPPA / nev).write_text(json.dumps(adat, ensure_ascii=False, indent=1), encoding="utf-8")
    print("RENDBEN, fájlok kiírva")

if __name__ == "__main__":
    main()
