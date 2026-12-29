"""A tananyag-ellenőrző tényleg megfogja-e a hibás bejegyzéseket."""
import json

import pytest

import keszit

def sor(user="mi az a relé", assistant="a relé egy kapcsoló.", topic="rele"):
    return dict(user=user, assistant=assistant, group=0, topic=topic)

def proba(prompt="mire jó a relé", kulcs="kapcsoló", topic="rele"):
    return dict(prompt=prompt, expected_hint=kulcs, topic=topic)

def test_a_valodi_tananyag_hibatlan():
    tanito, teszt = keszit.osszeallit()
    assert keszit.ellenoriz(tanito, teszt) == []

def test_a_jo_minta_hibatlan():
    assert keszit.ellenoriz([sor()], [proba()]) == []

@pytest.mark.parametrize("tanito, teszt, uzenet", [
    ([sor(user="a" * 121)], [], "túl hosszú"),
    ([sor(assistant="100 % kapcsoló")], [], "tiltott betű"),
    ([sor(), sor(user="Mi az a rele")], [], "ismétlődő kérdés"),
    ([sor(), sor(user="az a relé mi", topic="masik")], [], "azonos szavak"),
    ([sor()], [proba(prompt="mi az a relé")], "tanítóanyagban is"),
    ([sor()], [proba(kulcs="macska")], "nincs a válaszban"),
    ([sor(), sor(user="mi a led", assistant="nem kapcsoló.", topic="led")], [proba()], "másik válaszban"),
])
def test_a_hibakat_jelzi(tanito, teszt, uzenet):
    assert any(uzenet in h for h in keszit.ellenoriz(tanito, teszt))

def test_bayes_megkulonbozteti_a_temakat():
    tanito = [sor(), sor(user="miért kék az ég", topic="eg")]
    _, pontos, _, rossz = keszit.bayes(tanito, [proba(), proba(prompt="kék az ég", topic="eg")], 5)
    assert pontos == 1 and rossz == []

def test_main_kiirja_a_fajlokat(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(keszit, "MAPPA", tmp_path)
    keszit.main()
    assert "RENDBEN" in capsys.readouterr().out
    assert len(json.loads((tmp_path / "tanito-adat.json").read_text(encoding="utf-8"))) == len(keszit.osszeallit()[0])

def test_main_hibanal_nem_ir(tmp_path, monkeypatch):
    monkeypatch.setattr(keszit, "MAPPA", tmp_path)
    monkeypatch.setattr(keszit, "ellenoriz", lambda *_: ["hiba"])
    with pytest.raises(SystemExit):
        keszit.main()
    assert list(tmp_path.iterdir()) == []

def test_csak_uj_kiszuri_a_mar_tanult_szavakat():
    vizsga = [dict(topic="rele", prompt="az a relé mi"), dict(topic="rele", prompt="mire jó a relé")]
    assert keszit.csak_uj(vizsga, [sor()]) == vizsga[1:]

def test_uj_temak_beolvasasa():
    temak = keszit.uj_temak("# megjegyzés\n\nto | a tó állóvíz. | a | tó | tóról | \n> mély a tó; úszhatok a tóban\n> van hal a tóban\n")
    assert temak == [dict(az="to", valasz="a tó állóvíz.", n="a", a="tó", r="tóról", muszaki="", kerdesek=["mély a tó", "úszhatok a tóban", "van hal a tóban"])]

def test_uj_temak_hianyos_sorra_hibat_ad():
    with pytest.raises(ValueError, match="hat mező"):
        keszit.uj_temak("to | a tó állóvíz.")

def test_uj_tema_sablonokkal_kerul_a_tananyagba(monkeypatch):
    monkeypatch.setattr(keszit, "uj_temak", lambda: [dict(az="to", valasz="a tó állóvíz.", n="a", a="tó", r="tóról", muszaki="", kerdesek=["mély a tó"])])
    tanito, _ = keszit.osszeallit()
    kerdesek = [x["user"] for x in tanito if x["topic"] == "to"]
    assert "mi az a tó" in kerdesek and "mesélj a tóról" in kerdesek and "mély a tó" in kerdesek
    assert "mire jó a tó" not in kerdesek

def test_bovites_fajl_beolvasasa():
    from temak_bovites import bovites_fajl
    assert bovites_fajl("# megjegyzés\n\nvicc: mondj viccet; na, egy viccet\n") == {"vicc": ["mondj viccet", "na, egy viccet"]}
