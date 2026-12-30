# TinyLM-HU for ESP8266: Morzsa

Magyarul válaszoló, parányi nyelvi modell, amely **teljes egészében egy ESP8266 chipen fut**. Nincs felhő, nincs API-kulcs. A panel felcsatlakozik az otthoni Wi-Fi-re, és böngészőből lehet vele beszélgetni.

*A tiny Hungarian neural language model running entirely on an ESP8266, served as a chat page on your home Wi-Fi. Based on [TinyLM for ESP8266](https://github.com/srihariharanu/TinyLM-for-ESP8266) by Sri Hariharan U. Documentation is in Hungarian.*

![Beszélgetés Morzsával](kepek/morzsa-beszelgetes-v0.3.0.png)

## Számokban

| | |
|---|---|
| Paraméterek | 422 440 |
| A modell mérete | 460 044 bájt (int8), a teljes program 830 KB az elérhető 1044-ből |
| Tanítóanyag | 542 téma, 15 222 kérdés, témánként egy válasz |
| Az első 70 téma független vizsgája, csak az új szóösszetételek | 239/296 jó (81%), a 70 témás v0.2.0 modellje 236/297 (79%) |
| A 472 új téma független vizsgája, ugyanígy | 845/962 jó (88%) |
| 106 próbakérdés az első 70 témából | 90/106 jó (85%), a v0.2.0 modellje 99/106 (93%) |
| Egy válasz ideje a hálózaton át | betűnként 60 ms, 70 betűnél 4,3 másodperc (38 kérdésen mérve, 1,3 és 6,1 másodperc között) |
| Szabad memória működés közben | 40 KB (fix IP-címmel) |
| Tanítás Google Colabon, T4-es videokártyán | 15 perc |

## Mire ne számíts

- **Nem gondolkodik és nem tud számolni.** Felismeri a témát, és betűnként előállítja a hozzá tanult választ.
- Az ismeretlen kérdésre többnyire azt feleli, hogy nem tudja, de egy-egy ismerős szó félreviszi. A „vigyek esernyőt?” kérdésre az esernyőről beszél, nem az időjárásról.
- Előzményekre nem emlékszik, minden kérdés új beszélgetés.
- A tanítóanyagot és a próbakérdéseket is AI (Claude Code) írta, ezért a mért pontosság valószínűleg jobb annál, amit élő beszélgetésben tapasztalsz. A 106 próbakérdés szerzője a tananyagot is ismerte, a független vizsgáké nem.

## Kipróbálás

Kell hozzá egy ESP8266 legalább 1 MB, a megadott beállítással 4 MB flash memóriával, az [arduino-cli](https://arduino.github.io/arduino-cli/) és az `esp8266:esp8266` 3.0.2 csomag. A betanított modell a repóban van (`firmware/morzsa/weights.h`), tanítani nem kell.

```bash
bash fordit.sh
esptool.py --port /dev/ttyUSB0 erase_flash
esptool.py --port /dev/ttyUSB0 write_flash 0x0 kimenet/firmware/morzsa.ino.bin
```

A törlés a panel eredeti programját is eltünteti. Ha meg akarod tartani, előbb mentsd le (`esptool.py read_flash 0 0x400000 mentes.bin`), és **a mentést ne oszd meg**: benne lehet a Wi-Fi-jelszavad.

### Első indítás

1. Csatlakozz a `Morzsa-beallitas` Wi-Fi-hez, jelszó: `morzsa8266`.
2. Nyisd meg a http://192.168.4.1/ oldalt, és add meg az otthoni, jelszóval védett, 2,4 GHz-es Wi-Fi adatait. Ezeket csak a panel tárolja.
3. Lépj vissza az otthoni Wi-Fi-re, és nyisd meg a http://morzsa.local/ címet. Ha a telefonod ezt nem ismeri, a panel IP-címét a routered listájában `morzsa` néven keresd.

Fix IP-címhez másold a `firmware/morzsa/helyi.pelda.h` fájlt `helyi.h` néven, és írd át.

> **Kipróbálva:** AI-Thinker Black Board T5 (ESP-13), fix IP-címmel, a v0.3.0 modelljével: 30 véletlenül választott tanítókérdésből 30-ra betűre a várt választ adta. A chip programját számítógépen is lefuttattuk, ott 306 kérdésből 306-ra ugyanazt válaszolta, mint a mérés. A routertől kapott cím és a `morzsa.local` név lefordul, de valódi panelen még nem próbáltuk.

A felületen nincs jelszó, a hálózatodon bárki kérdezhet. Az internet felé ne nyisd meg.

### AI-Thinker Black Board T5

- **Feltöltéshez:** a `GPIO_0` sorra jumper, a `WIFI_TX` és a `WIFI_RX` sorról a jumperek le. A 3,3 V-os soros átalakító földje a `WIFI_GND`, a TX lába a `WIFI_RX`, az RX lába a `WIFI_TX` sorra megy. Utána ki-be kapcsolás.
- **Működéshez:** a `GPIO_0` üres, a `WIFI_TX` és a `WIFI_RX` soron jumper.
- Válasz közben a panel három LED-je körbefut. Ezt a panel STC15 vezérlőchipje kapcsolja soros parancsokra. Más panelen ezek a parancsok csak a soros kimeneten jelennek meg.

## Saját témák tanítása

1. Írd be a kérdéseket és a választ a `temak_beszelgetes.py` vagy a `temak_tudas.py` fájlba. A legegyszerűbb a `temak_uj.txt`: témánként két sor, a formátum a fájl elején van. Meglévő témához a `temak_bovites.py` vagy a `temak_regi.txt` fájlban adhatsz további kérdéseket.
2. Futtasd ezeket:

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python keszit.py      # összeállítás és ellenőrzés
.venv/bin/python tanit.py       # tanítás
.venv/bin/python exportal.py    # tömörítés, mérés, weights.h
.venv/bin/python -m pytest tesztek
bash fordit.sh
```

A lépések száma a kérdések számából jön ki: egy-egy kérdés átlagosan 270-szer kerül sorra. A teljes anyag egy T4-es videokártyán 15 perc, videokártya nélkül sok óra (a `--lepes` kapcsolóval rövidíthető).

### Hogyan választottuk ki a beállításokat

A próbakérdéseket nem használtuk a válogatáshoz. Még a 70 témás v0.2.0-hoz az eredeti 938 tanítókérdésből félretettünk 100-at, minden témából legalább egyet, és 82 tanítást mértünk rajtuk, beállításonként 4-8 futás átlagával:

- **Az eredeti tananyagon semmilyen beállítás nem segített:** hat beállítás átlaga 72,0 és 73,2 között maradt, miközben egy-egy futás 69 és 75 között szórt.
- **961 új tanítókérdés viszont igen:** ugyanazokkal a beállításokkal 79,2, hosszabb tanítással és nagyobb kötegekkel 82-85.

A v0.3.0 ugyanezekkel a beállításokkal készült, 472 új témával. Az első futásban a régi témák vizsgája 79%-ról 71%-ra romlott, mert a hasonló új témák elvitték a kérdéseiket. 2117 további, másképp feltett kérdés a régi témákhoz ezt 81%-ra hozta vissza. Ezeket olyan szerző írta, aki a próba- és vizsgakérdéseket nem látta. A próbakérdéseket és a vizsgákat tehát két modellen futtattuk le, a fenti számok a másodiké.

Mindegyik végleges modell egyetlen futás a teljes tananyagon, előre rögzített kiindulóponttal. A korábbi modellek hibáit az új tanítókérdések írója ismerte a 106 próbakérdésen, a független vizsgát viszont nem látta.

## Hogyan működik

A kérdés szavairól lekerül az ékezet, és mindegyikből az első 5 betű marad, így a „relé”, a „relét” és a „relének” egyformán felismerhető. A szavak súlyozott átlagából indul egy 192 elemű GRU háló, amely betűnként írja ki a választ, ékezetekkel. A súlyok a flash memóriában maradnak. Induláskor a chip három referenciaválasszal ellenőrzi magát.

Felület programoknak: `POST /api/kerdez` (`kerdes` mező), `GET /api/valasz?id=`, `GET /api/allapot`.

## Licenc

Apache License 2.0, lásd `LICENSE` és `NOTICE`. A lefordított program az ESP8266 Arduino csomagot és az Espressif SDK-t is tartalmazza, ezekre a saját licencük érvényes. Ezért a repóban csak forráskód van, lefordított program nincs.
