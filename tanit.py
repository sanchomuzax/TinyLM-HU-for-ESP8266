#!/usr/bin/env python3
"""A magyar modell tanítása, videokártyán, ha van. --proba: 100 kérdés félretéve a mérésre; anélkül a teljes tanítóanyagon tanít.
A próbakérdéseket szándékosan nem nézi meg: azokat csak a kész modellen, az exportal.py méri."""
import argparse, random, time

import torch
from torch import nn

from modell import EOS, KIMENET, SEP, UNK, V, BETUK, Morzsa, betolt, kodol, tokenek
from temak_beszelgetes import NEM_TUDOM
from temak_tudas import MUSZAKI_SABLONOK, SABLONOK

KOTEG, ATLAG, KIESES, FELRE = 64, .999, .06, 100
LATAS = 270  # ennyiszer kerül sorra átlagosan egy-egy kérdés; ebből jön ki a lépések száma
ELOTAGOK = ["szia, ", "morzsa, ", "kérlek, ", "légyszi ", "figyelj, ", "na és ", "akkor ", "és "]
UTOTAGOK = [" kérlek", " morzsa", " most", " pontosan", " röviden", " nekem"]

def ismeretlen_kerdes():
    """Ismert kérdésforma ismeretlen tárggyal: erre a "nem tudom" a helyes válasz."""
    sablon = random.choice(SABLONOK + MUSZAKI_SABLONOK)
    return sablon.format(n=random.choice(["a", "az"]), a="\x00", r="\x00")

def szokieses(szavak, arany):
    """Minden szót adott eséllyel ismeretlenre cserél, de legalább egy ismert mindig marad."""
    if len(szavak) < 3 or all(w == UNK for w in szavak): return szavak
    while True:
        uj = [UNK if random.random() < arany else w for w in szavak]
        if any(w != UNK for w in uj): return uj

def minta(parok, index):
    if random.random() < .06:
        szavak = []
        for resz in ismeretlen_kerdes().split():
            szavak += [UNK] if "\x00" in resz else [index.get(w, UNK) for w in tokenek(resz)]
        return szavak, NEM_TUDOM[1]
    k, v = random.choice(parok)
    if random.random() < .30: k = random.choice(ELOTAGOK) + k
    if random.random() < .20: k += random.choice(UTOTAGOK)
    szavak = [index.get(w, UNK) for w in tokenek(k)]
    if len(szavak) >= 3 and random.random() < .25:  # egy szó kiesik vagy ismeretlen lesz
        i = random.randrange(len(szavak))
        szavak = szavak[:i] + ([UNK] if random.random() < .5 else []) + szavak[i + 1:]
    return szokieses(szavak, KIESES) or [UNK], v

def koteg(mintak):
    sorok = [[SEP] + kodol(v) + [EOS] for _, v in mintak]
    n, m = max(map(len, sorok)) - 1, max(len(s) for s, _ in mintak)
    x, y = torch.zeros((len(sorok), n), dtype=torch.long), torch.full((len(sorok), n), -100)
    w, szo = torch.zeros((len(sorok), n)), torch.zeros((len(sorok), m), dtype=torch.long)
    for i, (s, (szavak, _)) in enumerate(zip(sorok, mintak)):
        x[i, :len(s) - 1], y[i, :len(s) - 1] = torch.tensor(s[:-1]), torch.tensor(s[1:])
        w[i, :len(s) - 1] = 1; w[i, :12] = 12
        szo[i, :len(szavak)] = torch.tensor(szavak)
    return x, y, w, szo

@torch.no_grad()
def valasz(halo, index, kerdes, hossz=160):
    szo = torch.tensor([[index.get(w, UNK) for w in tokenek(kerdes)] or [UNK]])
    logit, h = halo(torch.tensor([[SEP]]), words=szo); ki = ""
    for _ in range(hossz):
        p = logit[0, -1].clone(); p[:3] = -1e9
        k = int(p.argmax())
        if k == EOS: break
        ki += BETUK[k - 4]
        logit, h = halo(torch.tensor([[k]]), h)
    return ki

@torch.no_grad()
def atlagol(atlag, halo, tartas):
    """A súlyok mozgóátlaga: simább, mint az utolsó lépés súlyai."""
    return {k: torch.lerp(atlag[k], v, 1 - tartas) for k, v in halo.state_dict().items()}

def mer(halo, index, kerdesek, jo):
    rossz = [(k, r) for k, v in kerdesek for r in [valasz(halo, index, k)] if not jo(r, v)]
    return 1 - len(rossz) / len(kerdesek), rossz

def ment(halo, szotar, nev="morzsa.pt"):
    KIMENET.mkdir(exist_ok=True)
    ideiglenes = KIMENET / (nev + ".uj")
    torch.save({"state": {k: v.cpu() for k, v in halo.state_dict().items()}, "words": szotar}, ideiglenes)
    ideiglenes.replace(KIMENET / nev)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--proba", action="store_true"); ap.add_argument("--lepes", type=int)
    a = ap.parse_args()
    random.seed(2026); torch.manual_seed(2026); torch.set_num_threads(3)
    adat = [(x["user"], x["assistant"]) for x in betolt("tanito-adat.json")]
    random.shuffle(adat)
    n = min(FELRE, len(adat) // 10) if a.proba else 0
    felre, tanulo = adat[:n], adat[n:]
    lepesek = a.lepes or LATAS * len(tanulo) // KOTEG
    szotar = ["<pad>", "<unk>"] + sorted({w for k, _ in tanulo for w in tokenek(k)})
    index = {w: i for i, w in enumerate(szotar)}
    gep = "cuda" if torch.cuda.is_available() else "cpu"
    halo, sima = Morzsa(len(szotar)).to(gep), Morzsa(len(szotar)).eval()
    opt = torch.optim.AdamW(halo.parameters(), lr=.0025, weight_decay=.03)
    atlag = {k: v.clone() for k, v in halo.state_dict().items()}
    print("szótár %d, paraméter %d, tanító %d, félretett %d, gép %s" % (len(szotar), sum(p.numel() for p in halo.parameters()), len(tanulo), n, gep), flush=True)
    kezd = time.time()
    for lepes in range(1, lepesek + 1):
        for g in opt.param_groups: g["lr"] = .0025 if lepes < lepesek * .6 else .0008
        x, y, w, szo = (v.to(gep) for v in koteg([minta(tanulo, index) for _ in range(KOTEG)]))
        logit, _ = halo(x, words=szo)
        hiba = (nn.functional.cross_entropy(logit.reshape(-1, V), y.reshape(-1), reduction="none", ignore_index=-100).reshape_as(w) * w).sum() / w.sum()
        opt.zero_grad(); hiba.backward(); nn.utils.clip_grad_norm_(halo.parameters(), 1.0); opt.step()
        atlag = atlagol(atlag, halo, min(ATLAG, (1 + lepes) / (10 + lepes)))
        if lepes % 400 == 0 or lepes == lepesek:
            sima.load_state_dict(atlag)
            eltelt = time.time() - kezd
            sor = "lépés %d/%d hiba %.4f idő %.0f mp, hátra kb. %.0f mp" % (lepes, lepesek, hiba.item(), eltelt, eltelt / lepes * (lepesek - lepes))
            if felre and (lepes % 8000 == 0 or lepes == lepesek): sor += " félretett kérdések: %.0f%%" % (100 * mer(sima, index, felre, lambda r, v: r == v)[0])
            if not felre: ment(sima, szotar, "morzsa.pt" if lepes == lepesek else "morzsa-felkesz.pt")
            print(sor, "|", valasz(sima, index, "ki vagy"), flush=True)

if __name__ == "__main__":
    main()
