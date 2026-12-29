#!/usr/bin/env python3
"""int8 kvantálás, mérés ugyanazzal a számolással, amit a chip végez, majd weights.h írása."""
import json

import numpy as np
import torch

from keszit import csak_uj
from modell import BETUK, D, EOS, H, KIMENET, MAPPA, SEP, UNK, V, WD, betolt, tokenek

EKEZET_KEZDET = BETUK.index("á")
HIVATKOZAS = ["szia", "miért kék az ég", "mesélj a reléről"]

def sorok(a):
    s = np.maximum(np.abs(a).max(axis=1) / 127.0, 1e-9).astype(np.float32)
    return np.clip(np.rint(a / s[:, None]), -127, 127).astype(np.int8), s

def kvantal(state):
    st, t = {k: v.numpy().astype(np.float32) for k, v in state.items()}, {}
    for f, n in (("emb.weight", "E"), ("gru.weight_ih_l0", "WI"), ("gru.weight_hh_l0", "WH"), ("out.weight", "WO"), ("word_emb.weight", "WE"), ("enc.weight", "WC")):
        t[n + "_Q"], t[n + "_S"] = sorok(st[f])
    for f, n in (("gru.bias_ih_l0", "BI"), ("gru.bias_hh_l0", "BH"), ("out.bias", "BO"), ("enc.bias", "BC")): t[n] = st[f]
    t["WG"] = st["word_gate.weight"].reshape(-1)
    return t

class Chip:
    def __init__(self, t, szotar):
        self.t, self.q = t, {k: a.astype(np.int32) for k, a in t.items() if k.endswith("_Q")}
        self.index = {w: i for i, w in enumerate(szotar)}
    def lep(self, k, h):
        t, q = self.t, self.q
        q15 = lambda x: np.clip(np.rint(x * 32767), -32767, 32767).astype(np.int32)
        gi = (q["WI_Q"] @ q["E_Q"][k]).astype(np.float32) * t["WI_S"] * t["E_S"][k] + t["BI"]
        gh = (q["WH_Q"] @ q15(h)).astype(np.float32) * (t["WH_S"] / 32767.0) + t["BH"]
        szig = lambda x: 1 / (1 + np.exp(-np.clip(x, -30, 30)))
        r, z = szig(gi[:H] + gh[:H]), szig(gi[H:2 * H] + gh[H:2 * H])
        h = (1 - z) * np.tanh(gi[2 * H:] + r * gh[2 * H:]) + z * h
        p = (q["WO_Q"] @ q15(h)).astype(np.float32) * (t["WO_S"] / 32767.0) + t["BO"]
        p[:3] = -1e9
        return h, int(p.argmax())
    def valasz(self, kerdes):
        t, q = self.t, self.q
        w = [self.index.get(x, UNK) for x in tokenek(kerdes)] or [UNK]
        f = np.exp(t["WG"][w] - t["WG"][w].max()); f /= f.sum()
        a = (q["WE_Q"][w] * t["WE_S"][w, None] * f[:, None]).sum(axis=0)
        s = max(float(np.abs(a).max()) / 32767.0, 1e-9)
        h = np.tanh((q["WC_Q"] @ np.rint(a / s).astype(np.int32)).astype(np.float32) * t["WC_S"] * s + t["BC"])
        h, k = self.lep(SEP, h); ki = []
        while len(ki) < 160:
            ki.append(k)
            if k == EOS: break
            h, k = self.lep(k, h)
        return "".join(BETUK[i - 4] for i in ki if i != EOS), ki

def fejlec(t, szotar, chip):
    s = ["#pragma once", "#include <pgmspace.h>", "#include <stdint.h>",
         "constexpr int HIDDEN=%d, EMBED=%d, VOCAB=%d, WORD_COUNT=%d, WORD_DIM=%d, ACCENT_START=%d;" % (H, D, V, len(szotar), WD, 4 + EKEZET_KEZDET),
         "const char ALPHABET[] PROGMEM = %s;" % json.dumps(BETUK[:EKEZET_KEZDET]),
         "const uint8_t ACCENTS[][2] PROGMEM = {%s};" % ",".join("{%d,%d}" % tuple(c.encode()) for c in BETUK[EKEZET_KEZDET:])]
    hely, elt = 0, []
    for w in szotar: elt.append(hely); hely += len(w) + 1
    assert hely < 65536 and szotar[2:] == sorted(szotar[2:])
    s += ["const uint16_t WORD_OFFSETS[] PROGMEM = {%s};" % ",".join(map(str, elt)),
          "const char WORD_TEXT[] PROGMEM = %s;" % " ".join('"%s\\0"' % w for w in szotar)]
    ref = [(chip.valasz(k)[1] + [EOS] * 8)[:8] for k in HIVATKOZAS]
    s += ["const char* const REFERENCE_PROMPTS[3] = {%s};" % ",".join(json.dumps(k, ensure_ascii=False) for k in HIVATKOZAS),
          "const uint8_t REFERENCE_IDS[3][8] PROGMEM = {%s};" % ",".join("{%s}" % ",".join(map(str, r)) for r in ref)]
    for n, a in t.items():
        egesz = a.dtype == np.int8
        s.append("alignas(4) const %s %s[%d] PROGMEM = {%s};" % ("int8_t" if egesz else "float", n, a.size, ",".join(str(int(x)) if egesz else "%.8ef" % x for x in a.ravel())))
    return "\n".join(s) + "\n"

def main():
    pont = torch.load(KIMENET / "morzsa.pt", map_location="cpu", weights_only=True)
    t = kvantal(pont["state"]); chip = Chip(t, pont["words"])
    eredm = [dict(x, reply=chip.valasz(x["prompt"])[0]) for x in betolt("teszt-kerdesek.json")]
    jo = sum(x["expected_hint"] in x["reply"] for x in eredm)
    tan = betolt("tanito-adat.json"); pontos = sum(chip.valasz(x["user"])[0] == x["assistant"] for x in tan)
    (KIMENET / "eredmeny-int8.json").write_text(json.dumps(eredm, ensure_ascii=False, indent=1), encoding="utf-8")
    (MAPPA / "firmware" / "morzsa" / "weights.h").write_text(fejlec(t, pont["words"], chip), encoding="utf-8")
    print("int8 próbakérdések: %d/%d, tanítókérdések betűre pontosan: %d/%d, súlyok: %d bájt" % (jo, len(eredm), pontos, len(tan), sum(a.nbytes for a in t.values())))
    helyes = {x["topic"]: x["assistant"] for x in tan}
    for nev, fajl, ki in (("független vizsga", "vizsga-kerdesek.json", "vizsga-int8.json"), ("új témák vizsgája", "vizsga-uj-kerdesek.json", "vizsga-uj-int8.json")):
        vizsga = [dict(x, reply=chip.valasz(x["prompt"])[0]) for x in csak_uj(betolt(fajl), tan) if x["topic"] in helyes]
        (KIMENET / ki).write_text(json.dumps(vizsga, ensure_ascii=False, indent=1), encoding="utf-8")
        print("int8 %s: %d/%d" % (nev, sum(x["reply"] == helyes[x["topic"]] for x in vizsga), len(vizsga)))
    for x in eredm:
        if x["expected_hint"] not in x["reply"]: print("  ", x["prompt"], "=>", x["reply"])

if __name__ == "__main__":
    main()
