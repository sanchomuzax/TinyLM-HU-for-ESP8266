"""További tanítókérdések témánként. A próba- és vizsgakérdések nem szerepelhetnek köztük, ezt a tesztek ellenőrzik."""

from pathlib import Path

BOVITES = {
"koszones": [
 "szervusz", "szerbusz", "szió", "na helló", "kellemes délutánt", "kellemes estét", "jó napot morzsa", "szia te kis chip", "halihó", "itt vagy",
 "hahó, van ott valaki", "kezdjük a beszélgetést", "beszélgessünk", "beszélgetnél velem",
],
"hogy_vagy": [
 "hogy érzed ma magad", "minden oké", "minden rendben", "veled mi a helyzet", "hogy s mint", "mi van veled", "mi újság nálad", "milyen a kedved",
 "jó napod van", "hogy vagy te", "na, hogy vagy", "jól érzed magad", "mi a pálya", "hogy megy a dolgod",
],
"nev": [
 "te ki vagy tulajdonképpen", "milyen névre hallgatsz", "mi a becsületes neved", "hogy szólíthatlak", "téged hogy hívnak", "kicsoda vagy",
 "árulj el valamit magadról", "mesélj magadról", "mit kell rólad tudni", "miért morzsa a neved", "ki az a morzsa", "kinek írok most",
],
"mit_tudsz": [
 "mit lehet tőled kérdezni", "miről beszélgethetünk", "miben vagy jó", "hogyan tudsz segíteni", "mire lehet téged használni", "miket kérdezhetek",
 "sorold fel, mit tudsz", "milyen kérdésekre tudsz válaszolni", "adj ötletet, mit kérdezzek", "segítenél", "segítségre van szükségem",
 "mi a feladatod", "mik a képességeid",
],
"hol_futsz": [
 "mi az a fekete panel", "hol tartózkodsz", "hol élsz", "milyen hardveren futsz", "milyen panelen vagy", "milyen gépben laksz", "egy szerveren futsz",
 "hol voltál eddig", "mi volt veled a fiókban", "fiókban laktál", "mi a lakcímed", "milyen házban laksz",
],
"internet": [
 "szükséged van internetre", "csatlakozol a netre", "kapcsolódsz a világhálóhoz", "utána tudsz nézni a neten", "rá tudsz keresni valamire",
 "offline is megy", "mi van, ha elmegy a net", "felhőből válaszolsz", "elküldöd valahova, amit írok", "megnyitsz egy weboldalt", "guglizz rá",
 "nézz utána a neten", "hálózat nélkül is válaszolsz",
],
"tanulas": [
 "hogyan lettél ilyen okos", "ki készített", "ki csinált téged", "ki programozott", "ki a gazdád", "mennyi ideig tanultál", "mit tanultál",
 "milyen szövegeken tanultál", "iskolába jártál", "folyamatosan tanulsz", "okosodsz menet közben", "fejlődsz még", "tudsz új dolgokat megtanulni",
 "megtanulod, amit mondok", "taníthatlak", "tanítalak valamire", "milyen adatokon tanítottak", "ettől okosabb leszel",
],
"meret": [
 "mekkora az agyad", "mennyi memóriát használsz", "hány kilobájt vagy", "elférsz egy chipen", "hány neuronod van", "hány súlyod van",
 "milyen kicsi vagy", "nagyobb vagy a chatgpt-nél", "mennyire nagy a modelled", "hány millió paramétered van", "apró vagy",
],
"emlekezet": [
 "mit írtam az előbb", "mi volt az előző kérdésem", "megjegyezted a nevem", "tudod, ki vagyok", "hogy hívnak engem", "mi a nevem", "beszéltünk már",
 "találkoztunk már", "jegyezd meg", "ne felejtsd el", "megmarad a beszélgetés", "eltárolod az üzeneteket", "vissza tudsz emlékezni", "feledékeny vagy",
 "folytassuk, ahol abbahagytuk",
],
"erzesek": [
 "tudsz haragudni", "megsértődtél", "haragszol rám", "szerelmes vagy", "ijedős vagy", "mitől félsz", "bátor vagy", "szoktál unatkozni",
 "magányos vagy ott bent", "tudsz nevetni", "szenvedsz", "mit érzel most", "milyen érzés chipnek lenni", "van szíved", "vannak vágyaid", "hiányoztam",
 "szoktál álmodni",
],
"ember_e": [
 "élő ember válaszol", "egy géppel beszélek", "egy programmal beszélek", "te csak egy gép vagy", "android vagy", "miféle szerzet vagy", "létezel",
 "igazi vagy", "van tested", "van arcod", "férfi vagy", "nő vagy", "hús-vér ember vagy", "állat vagy", "mi a csoda vagy te", "él aki válaszol",
],
"tevedes": [
 "biztos ez", "ez biztosan így van", "honnan tudod, hogy igaz", "ez hazugság", "hazudsz", "te most kitalálod ezt", "elhiggyem", "bízhatok benned",
 "mennyire pontosak a válaszaid", "milyen gyakran hibázol", "ezt rosszul tudod", "ebben tévedsz", "ez így nem stimmel", "ez butaság",
 "mennyire hihetek a válaszaidnak", "hol nézhetek ennek utána",
],
"koszonom": [
 "köszi, ennyi elég", "nagyon köszi", "hálásan köszönöm", "köszönöm, sokat segítettél", "sokat segítettél", "kösz a segítséget", "köszönöm neked",
 "ezt köszönöm", "köszönöm az infót", "hála neked",
],
"elkoszones": [
 "szia, megyek", "na szia, mennem kell", "akkor én megyek is", "majd még beszélünk", "majd holnap folytatjuk", "ég veled", "minden jót",
 "további jó napot", "bezárlak", "kilépek", "kikapcsollak", "mára befejeztük", "búcsúzom", "el kell mennem", "indulok", "csaó, megyek",
],
"jo_ejt": [
 "jó éjszakát kívánok", "megyek az ágyba", "alváshoz készülök", "jó pihenést éjszakára", "elmegyek aludni", "aludnom kell", "itt az alvás ideje",
 "álmodj szépeket", "szép álmokat morzsa", "holnap korán kelek, alszom", "megyek szundizni", "éjszakára elköszönök", "takarodó",
],
"idojaras": [
 "esik odakint", "fúj a szél", "mondj időjárás-jelentést", "kell ma kabát", "vegyek fel sapkát", "mennyi a hőmérséklet kint", "felhős az ég ma",
 "milyen lesz az idő a hétvégén", "lesz vihar", "jön a hidegfront", "lesz ma napsütés", "milyen idő van odakint", "fagyni fog éjjel",
 "mikor áll el az eső",
],
"pontos_ido": [
 "mennyi idő van most", "hányat ütött az óra", "hány óra lehet", "délelőtt van vagy délután", "melyik nap van", "milyen napot írunk", "hétfő van",
 "szombat van ma", "hányadikát írunk", "mikor lesz hétvége", "melyik évben vagyunk", "melyik hónapban járunk", "milyen évszak van",
 "meg tudod mondani az időt", "hány nap van szilveszterig", "holnap hányadika",
],
"vicc": [
 "mondj még egy viccet", "vicces kedvemben vagyok", "van humorod", "nevettetnél egy kicsit", "szeretnék nevetni", "dobj egy poént", "jöhet egy vicc",
 "viccet akarok", "mondj valami humorosat", "mondj egy számítógépes viccet",
],
"mese": [
 "mesélj egy történetet", "mesélj egy kicsit", "mesélj valami szépet", "altató mesét kérek", "halljunk egy mesét", "találj ki egy mesét",
 "olvass fel egy mesét", "mondj mesét a gyereknek", "tudsz valami jó sztorit", "van egy jó történeted", "jöhet a mese", "írj egy mesét",
 "kezdd el a mesét", "mesét szeretnék hallgatni",
],
"dicseret": [
 "okos kis chip vagy", "jó válasz volt", "ez tetszett", "nagyszerű vagy", "bravó", "gratulálok", "zseniális vagy", "imádlak", "kedvellek",
 "te vagy a legjobb", "ezt jól megmondtad", "klassz vagy", "nagyon tetszel nekem", "meglepően jó vagy", "lenyűgöző", "csodás vagy", "ez szép volt",
],
"sertes": [
 "ostoba vagy", "te hülye", "semmire sem vagy jó", "elég gyenge vagy", "gyenge válasz", "ez borzalmas", "nem vagy valami okos", "mekkora hülyeség",
 "nem ezt kérdeztem", "nem is erre válaszoltál", "semmi értelme annak, amit mondasz", "dühítő vagy", "idegesítesz", "szánalmas vagy", "vacak vagy",
 "pocsék válasz", "rossz választ adtál", "nem értetted a kérdést", "utálom a válaszaidat",
],
"unatkozom": [
 "dögunalom", "unalmas ez a délután", "adj valami feladatot", "adj tippet mára", "mihez kezdjek", "nem tudom, mit csináljak", "mit építsek",
 "milyen projektet csináljak", "javasolj egy projektet", "kellene egy hobbi", "javasolj valami elfoglaltságot", "mit barkácsoljak",
],
"faradt": [
 "kimerült vagyok", "teljesen kivagyok", "alig állok a lábamon", "hulla vagyok", "túl sokat dolgoztam", "nehéz napom volt", "rosszul aludtam",
 "pihennem kell", "elfogyott az energiám", "kikészültem", "nyúzott vagyok", "leszívott a munka", "fáradtnak érzem magam",
],
"szomoru": [
 "nagyon rossz a kedvem", "bánatom van", "lehangolt vagyok", "senki sem szeret", "nincs kivel beszélnem", "egyedül érzem magam", "szomorú napom van",
 "elhagyott a barátnőm", "összetört a szívem", "nem vagyok jól", "rosszul érzem magam", "minden rossz", "szomorúság van bennem", "hiányzik valaki",
],
"boldog": [
 "nagyon boldog vagyok", "köszi, jól", "megvagyok, köszi", "én is megvagyok", "szuperül vagyok", "remek kedvem van", "nagyszerű napom volt",
 "jó napom volt", "sikerült a vizsgám", "örülök, hogy itt vagy", "minden rendben nálam", "nálam minden oké", "kitűnően vagyok", "jól érzem magam",
 "jól telt a napom", "minden szuper", "ma jó napom van", "nekem jól megy", "feldobott vagyok",
],
"kedvenc_szin": [
 "milyen színek tetszenek", "mi a kedvenc színe morzsának", "melyik szín tetszik a legjobban", "zöld a kedvenced", "kék vagy piros",
 "milyen színben látod a világot", "szereted a zöldet", "milyen színű a ledje a panelednek", "milyen színt választanál", "látsz színeket",
 "a sárgát szereted",
],
"kedvenc_etel": [
 "mit ennél szívesen", "mit reggeliztél", "mivel táplálkozol", "kérsz egy sört", "kávézol", "iszol kávét", "mit fogyasztasz", "kell neked enni",
 "mi a kedvenc italod", "szereted a sajtot", "megkínálhatlak valamivel", "vacsoráztál már", "kérsz egy szelet tortát", "finom az áram",
 "mit szeretsz enni", "kérsz enni",
],
"titok": [
 "mi a módszered", "hogyan válaszolsz", "hogyan találod ki, mit írj", "hogyan gondolkodsz", "érted, amit mondok", "megérted a kérdéseimet",
 "mi zajlik benned", "hogy csinálod ezt", "mi van a motorháztető alatt", "súgj meg valami titkosat", "van valami, amit nem mondasz el",
 "honnan jönnek a válaszaid", "milyen elven működsz", "bennfentes infót kérek",
],
"kor": [
 "mióta vagy a világon", "mikor gyártottak", "melyik évben készültél", "milyen régi a chiped", "öreg vagy", "mennyire vagy öreg",
 "hány esztendős vagy", "mikor lettél kész", "gyerek vagy", "felnőtt vagy", "mikor van a szülinapod", "mióta beszélsz", "mikor tanultál meg beszélni",
 "hányas vagy",
],
"nem_tudom": [
 "ki a magyar miniszterelnök", "ki az angol király", "ki a pápa", "ki a leggazdagabb ember", "ki a világ legerősebb embere", "ki nyeri a bajnokságot",
 "ki lőtte a gólt", "ki írta a pál utcai fiúkat", "ki találta fel a telefont", "mi anglia fővárosa",
 "mi lengyelország fővárosa", "mi oroszország fővárosa", "hol van peru", "melyik a legmagasabb hegy", "melyik a leghosszabb folyó a világon",
 "mennyi kettő meg kettő", "mennyi öt meg hat", "mennyi tízszer tíz", "mennyi húsz mínusz nyolc",
 "mennyi a gyöke százhuszonegynek", "hogyan kell kenyeret sütni", "hogyan süssek húst",
 "mit főzzek ebédre", "mit főzzek vacsorára", "kell só a tésztába", "mikor volt az első világháború", 
 "ki volt kossuth lajos", "hogy van angolul az alma", "hogy mondják angolul, hogy asztal", "beszélsz németül",
 "írj egy fogalmazást", "írd meg a házimat", "írj egy önéletrajzot", "írj egy kódot", "mennyibe kerül a benzin", "mennyibe kerül egy lakás",
 "mennyi a dollár árfolyama", "vegyek bitcoint", "melyik autót vegyem meg", "melyik a legjobb laptop", "milyen filmet nézzek", "ki játszik a filmben",
 "ki a legjobb focista", "mi megy a moziban", "fáj a hasam", "fáj a torkom, mit tegyek", "lázas vagyok", "beteg vagyok", "mitől múlik el a nátha",
 "hogyan hízzak", "hány kalória egy banán", "melyik busz megy a térre", "mikor indul a vonat", "hol van a legközelebbi bolt",
 "hogyan jutok a pályaudvarra", "melyik a legjobb étterem", "kapcsold fel a lámpát", "indíts időzítőt", "hívj taxit", "küldj levelet",
 "tegyél fel zenét", "rendelj pizzát", "nyisd ki az ajtót", "mi a boldogság", "van élet a halál után", "mi lesz velem", "milyen számokat húznak ki",
 "kire hasonlítok", "hogyan legyek gazdag", "milyen horoszkópom van", "hogyan szedjek fel egy lányt", "hogyan cseréljek kereket",
 "hogyan mossak pulóvert", "mit vegyek anyának ajándékba", "milyen virágot vegyek", 
 "hogyan adózzak", 
 
],
"esp8266": [
 "mi az az esp nyolcvankettő hatvanhat", "milyen típusú chip vagy", "milyen processzoron futsz", "mennyibe kerül egy esp8266", "olcsó az esp8266",
 "milyen chip hajt téged", "van wi-fi az esp8266-ban", "esp8266 vagy esp32", "mi a chiped típusa",
],
"mikrovezerlo": [
 "mire használják a mikrovezérlőt", "mi a mikrovezérlő feladata", "miben más a mikrovezérlő, mint a számítógép", "milyen gépekben van mikrovezérlő",
 "mi van a mosógép vezérlésében", "mit vezérel a mikrokontroller", "mit tud egy mikrovezérlő", "a mikrovezérlő is számítógép",
],
"ram": [
 "mi az a memória", "mire való a memória a gépben", "mennyi ram kell", "elég a nyolc giga ram", "mi vész el kikapcsoláskor", "miért törlődik a ram",
 "mire használja a gép a ramot", "miért lassú a gép kevés rammal", "mi van a ramban",
],
"flash": [
 "hol tárolja az adatokat a chip", "megmarad az adat áram nélkül", "mi van a pendrive-ban", "mi az a pendrive", "elveszik a flash tartalma",
 "mennyi flash memóriád van", "áram nélkül is megmarad a flash", "hova mentik a programot a chipben", "mi a különbség a ram és a flash között",
 "min tárolod a súlyaidat", "mit tárol a flash",
],
"wifi": [
 "hogyan jut el a wifi a telefonhoz", "vezeték nélküli hálózat", "mi az a vezeték nélküli internet", "átmegy a falon a wifi", "mitől lassú a wifi",
 "mivel működik a wifi", "hogyan terjed a wifi", "rádióhullám a wifi", "kábel nélküli kapcsolat",
],
"led": [
 "mi az a fénykibocsátó dióda", "miért takarékos a led", "sokat fogyaszt a led", "led vagy izzó", "miért jobb a led az izzónál",
 "mire használják a ledet", "mitől ég a led", "mi világít a panelen", "milyen fényt ad a led", "apró lámpa a panelen", "a led egy lámpa",
],
"led_villogtatas": [
 "hogyan tudnék ledet villogtatni", "írj villogó led programot", "hogyan kapcsolgassam a ledet", "mi kell a led villogtatásához",
 "led villogtatás kód", "hogyan programozzam a ledet, hogy villogjon", "villogás programozása", "villogjon a led", "szeretném, ha villogna a led",
 "első programom legyen ledvillogtatás", "hogyan kapcsoljam ki és be a ledet",
],
"rele": [
 "mi kattan, amikor bekapcsol", "mitől kattan a relé", "hogyan kapcsol a relé", "hogyan kapcsoljak lámpát relével", "mit lehet relével kapcsolni",
 "mi van a relében", "hogyan kapcsoljak nagy áramot kis jellel", "kapcsoló, ami árammal működik", "relé kell a lámpához",
],
"ellenallas": [
 "mi védi a ledet", "kiég a led ellenállás nélkül", "miért ég ki a led", "mekkora ellenállás kell", "mi az az ohm", "mit jelent az ohm",
 "mire használják az ellenállást", "hogyan korlátozzam az áramot", "miért van ellenállás az áramkörben", "mi fogja vissza az áramot",
 "ellenállást kössek a led elé",
],
"feszultseg": [
 "hány volt a hálózat", "mitől folyik az áram", "mi hajtja az áramot", "mi a különbség a feszültség és az áram között",
 "mekkora feszültség kell", "mi az a nagyfeszültség", "mi a feszültség egysége", "mire hasonlít a feszültség",
],
"aram": [
 "mi az elektromosság", "hogyan folyik az áram", "mi áramlik a drótban", "miben mérik az áramerősséget", "mi az áram mértékegysége", "mi az áram jele",
 "hogyan jut el az áram a lámpához", "mi mozog a vezetékben", "mik azok a töltések",
],
"szenzor": [
 "mire használják a szenzorokat", "hogyan működik az érzékelő", "mi méri a hőmérsékletet", "mivel mérjem a hőmérsékletet", "mivel lehet fényt mérni",
 "mi az a hőmérő szenzor", "mi az a mozgásérzékelő", "milyen szenzorok vannak", "milyen érzékelőt vegyek", "honnan tudja a gép, hogy meleg van",
 "mit figyel egy szenzor", "hogyan érzékel a gép",
],
"gpio": [
 "mik a chip lábai", "mire valók a lábak a chipen", "melyik lábra kössem a ledet", "mi az a kimenet", "mi az a bemenet és kimenet",
 "hogyan küld jelet a chip", "hova kössem a gombot", "hány gpio lábad van", "hogyan olvassak be egy gombot", "mi az a kivezetés",
 "mit jelent a gpio rövidítés",
],
"forrasztas": [
 "mi kell a forrasztáshoz", "hány fokos a páka", "mire való az ón", "hogyan rögzítsem az alkatrészt a panelra", "hogyan kössek össze két vezetéket",
 "megégethet a páka", "milyen pákát vegyek", "nehéz forrasztani", "veszélyes a forrasztás", "hogyan használjam a pákát",
 "vezetéket szeretnék forrasztani",
],
"tranzisztor": [
 "miből épül fel egy processzor", "mi van egy processzorban", "mi a chipek alapeleme", "hogyan kapcsol a tranzisztor", "mekkora egy tranzisztor",
 "miből készülnek a chipek", "mi a különbség a relé és a tranzisztor között", "miért fontos a tranzisztor", "hány tranzisztorod van",
 "mit tud egy tranzisztor", "mitől okos egy chip",
],
"elem": [
 "miért fogy ki az elem", "hogyan termel áramot az elem", "mi van az elemben", "hogyan tárolja az áramot az akku", "lehet tölteni az elemet",
 "újratölthető az elem", "meddig bírja az akku", "mi történik töltéskor az akkuval", "mi az a ceruzaelem", "miből csinál áramot az elem",
 "lemerült az elem", "az akkumulátor mire jó",
],
"magnes": [
 "mihez tapad a mágnes", "miért vonz a mágnes", "miért ragad a hűtőre a mágnes", "mi az északi pólus", 
 "miért taszítja egymást két mágnes", "mit nem vonz a mágnes", "mágneses a vas", "milyen fémet vonz a mágnes", "vonzza az alumíniumot a mágnes",
],
"raspberry": [
 "mi az a raspberry számítógép", "mekkora a raspberry pi", "mit lehet kezdeni egy raspberryvel", "melyik az erősebb, te vagy a raspberry",
 "jobb nálad a raspberry pi", "raspberry vagy esp", "mire elég egy raspberry", "málna számítógép", "milyen gyors a raspberry", "vegyek raspberryt",
 "kártya méretű számítógép", "mit tud a raspberry",
],
"neuronhalo": [
 "miből áll egy neuronháló", "hogyan tanítanak egy neuronhálót", "mi az a gépi tanulás", "hogyan tanulnak a gépek", "mi az a deep learning",
 "mi az a mély tanulás", "miért kell sok példa a tanuláshoz", "hogyan tanul a gép példákból", "az agyhoz hasonlít a neuronháló",
 "mi az a tanítás a neuronhálónál",
],
"nyelvi_modell": [
 "mi az a nagy nyelvi modell", "hogyan működik a chatgpt", "mit tud egy llm", "hogyan tanul a chatgpt",
 "honnan tudja a nyelvi modell a következő szót", "miből tanul egy nyelvi modell", "mit jelent az, hogy nyelvi modell", "ismered a chatgpt-t",
 "mi az a claude", "mi az a gemini", "hogyan ír a chatgpt", "mi az a chatbot",
],
"mi": [
 "mi az a mestint", "hogyan működik az ai", "mire jó az ai", "mire használják a mesterséges intelligenciát", "elveszi a munkánkat az ai",
 "félni kell a mesterséges intelligenciától", "okosabb az ai az embernél", "hol használnak mesterséges intelligenciát", "átveszi a hatalmat az ai",
 "te is ai vagy", "gondolkodik a mesterséges intelligencia",
],
"programozas": [
 "hogyan lehet programot írni", "hol kezdjem a programozást", "mivel kezdjem a programozást", "hogyan lesz valakiből programozó",
 "programozó szeretnék lenni", "taníts programozni", "mennyi idő megtanulni programozni", "kódolni tanulok", "hogyan írjak programot",
 "gyerekek is tudnak programozni",
],
"python": [
 "python vagy c", "jó nyelv a python", "mire használják a pythont", "kezdőként melyik nyelvet tanuljam", "milyen nyelvvel kezdjem",
 "melyik a legkönnyebb programozási nyelv", "miben írtak téged", "milyen nyelven írtak", "tanuljak pythont", "könnyű a python",
 "érdemes pythont tanulni", "melyik programozási nyelv a legjobb", "miért python a neve", "javaslat programnyelvre kezdőknek",
 "milyen programnyelv való kezdőnek",
],
"nap": [
 "mi az a napfény", "milyen forró a nap", "meddig fog sütni a nap", "honnan jön a napfény", "mi ad nekünk meleget", "mekkora a nap", "miből van a nap",
 "miért fényes a nap", "mi süt az égen", "miért kel fel a nap", "égitest a nap", "kialszik egyszer a nap",
],
"hold": [
 "miért van telihold", "miért fogy a hold", "milyen messze van a hold", "honnan van fénye a holdnak", "mi az a telihold", "mekkora a hold",
 "miért látszik éjjel a hold", "ki járt a holdon", "mi világít éjszaka az égen", "a hold egy bolygó",
],
"fold": [
 "hogy hívják a bolygónkat", "hol élünk az űrben", "hány éves a föld", "mekkora a föld", "lapos a föld", "miért gömbölyű a föld", "miért forog a föld",
 "hány nap alatt kerüli meg a napot a föld", "meddig tart egy kör a nap körül", "miért van egy évben tél és nyár", "mennyi egy év",
 "hányadik bolygó a föld", "milyen bolygón lakunk", "milyen bolygó a föld", "miért jó a föld bolygó",
],
"csillagok": [
 "mi ragyog éjszaka az égen", "melyik a legközelebbi csillag", "milyen forróak a csillagok", "mekkorák a csillagok",
 "miből áll egy csillag", "miért pislognak a csillagok", "látni ma a csillagokat", "szereted a csillagokat", "miért látszanak este a csillagok",
 "csillagos az ég", "beszélj a csillagokról",
],
"kek_eg": [
 "miért kék színű az ég", "mitől lesz kék az ég nappal", "miért nem piros az ég", "miért látjuk kéknek az eget", "honnan van az ég kék színe",
 "miért kék felettünk minden", "mi színezi kékre az eget", "miért pont kék az ég", "mi szórja szét a kék fényt",
 "miért kék a levegő", "kék az ég, de miért",
],
"szivarvany": [
 "miért van szivárvány eső után", "hogyan lesz szivárvány", "mitől van szivárvány", "hol van a szivárvány vége",
 "milyen színei vannak a szivárványnak", "mi kell a szivárványhoz", "miért íves a szivárvány", "mi bontja színekre a fényt", "színes ív az égen",
 "mikor jön elő a szivárvány", "láttam egy szivárványt",
],
"eso": [
 "miért hullik az eső", "miből lesz az eső", "hogyan lesz a felhőből eső", "mi van a felhőkben", "miért szürke a felhő", "hogyan keletkeznek a felhők",
 "miből állnak a felhők", "mi az a zápor", "miért esik annyit az eső", "honnan van a víz a felhőben", "miért nem esik le a felhő", "szereted az esőt",
],
"ho": [
 "miért hideg a hó", "miből készül a hó", "mitől lesz hó", "hogyan keletkezik a hópehely", "hol születik a hó", "miért olvad el a hó",
 "mikor esik a hó", "szereted a havat", "milyen alakú a hópehely", "miért ropog a hó", "hogyan lesz hó az esőből", "mi az a jégkristály",
],
"villam": [
 "miért csap be a villám", "miért félnek a villámtól", "mitől dörög az ég", "miért hallom később a dörgést", "mi a dörgés", "mit tegyek villámláskor",
 "hova csap a villám", "milyen erős a villám", "mennyi áram van a villámban", "mi történik viharban az égen", "miért van hangja a villámnak",
 "félek a villámtól",
],
"viz": [
 "mi a képlete a víznek", "mit jelent a h2o", "milyen elemekből áll a víz", "miből épül fel a víz", "mi van a vízben", "miért fontos a víz",
 "milyen anyag a víz", "a víz egy vegyület", "hogyan jön létre a víz", "mi a víz összetétele", "hidrogén és oxigén együtt", "miért iszunk vizet",
],
"novenyek": [
 "miből élnek a növények", "mire kell a napfény a virágoknak", "miért zöld a fű", "miért zöld a levél", "mit csinál a levél", "hogyan nő a fa",
 "mitől nő a virág", "mi kell a virágomnak", "miért hervad a virágom", "hogyan készít táplálékot a növény", "termelnek oxigént a növények",
 "mit csinálnak a fák",
],
"macska": [
 "miért dorombol a cica", "hogyan lát éjjel a macska", "mennyit alszik a cica", "miért lusta a macska", "szereted a cicákat",
 "a macskám egész nap alszik", "cicám van", "milyen állat a macska", "mit csinál egész nap a macska", "macskás vagy vagy kutyás", "jó a macska szeme",
 "van egy macskám",
],
"kutya": [
 "milyen az orra a kutyának", "miért szimatol a kutya", "miért ugat a kutya", "mióta él velünk a kutya", "miért hűséges a kutya",
 "az ember legjobb barátja", "van egy kutyám", "szereted a kutyusokat", "mit tud a kutya orra", "hogyan találja meg a nyomot a kutya",
 "mesélj a kutyusokról",
],
"meh": [
 "miért kellenek a méhek", "mit gyűjtenek a méhek", "hogyan csinálnak mézet a méhek", "mi lenne méhek nélkül", "csíp a méh", "mi az a beporzás",
 "mi a méz", "honnan jön a méz", "hol laknak a méhek", "mit csinál a méhecske", "milyen állat készít mézet", "beszélj a méhekről",
],
"budapest": [
 "melyik folyó van budapesten", "melyik a magyar főváros", "hogy hívják magyarország fővárosát", "budapest a főváros", "mi van buda és pest között",
 "mi választja ketté budapestet", "budapest nagyváros", "jártál budapesten", "melyik ország fővárosa budapest", "mit tudsz a magyar fővárosról",
 "miért budapest a neve",
],
"balaton": [
 "milyen tó a balaton", "miért nevezik magyar tengernek", "mi a magyar tenger", "meleg a balaton vize", "sekély a balaton",
 "melyik tó a legnagyobb közép-európában", "lehet fürdeni a balatonban", "milyen a balaton vize", "nagy tó a balaton", "mekkora tó van magyarországon",
 "hova menjek fürdeni", "voltál már a balatonnál", "miért jó a balaton", "hogy hívják a nagy magyar tavat", "melyik tó a leghíresebb nálunk",
],
"duna": [
 "milyen folyó a duna", "hova ömlik a duna", "hol van a duna vége", "hosszú folyó a duna", "melyik európa leghosszabb folyója",
 "hány országon folyik át a duna", "merre folyik a duna", "a volga vagy a duna hosszabb", "mi a legnagyobb folyónk",
 "milyen folyó folyik magyarországon", "úsztál már a dunában",
],
}

def bovites_fajl(szoveg):
    """A temak_regi.txt sorai: "azonosító: kérdés; kérdés"."""
    sorok = [s.partition(":") for s in szoveg.splitlines() if s.strip() and not s.startswith("#")]
    return {az.strip(): [k.strip() for k in kerdesek.split(";") if k.strip()] for az, _, kerdesek in sorok}

_REGI = bovites_fajl((Path(__file__).resolve().parent / "temak_regi.txt").read_text(encoding="utf-8"))
BOVITES = {az: BOVITES.get(az, []) + _REGI.get(az, []) for az in dict.fromkeys([*BOVITES, *_REGI])}
