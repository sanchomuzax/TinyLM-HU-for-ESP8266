#pragma once
#include <pgmspace.h>
#include "beallitas.h"
const char CHAT_PAGE[] PROGMEM = R"HTML(<!doctype html><html lang="hu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Morzsa</title><style>
:root{--h:#f6f4ef;--l:#fff;--s:#26302b;--g:#667069;--z:#2f7d55;--k:#e2ded4}
@media(prefers-color-scheme:dark){:root{--h:#171b19;--l:#212725;--s:#e6ebe7;--g:#98a39c;--z:#4fa877;--k:#323a36}}
*{box-sizing:border-box}body{margin:0;background:var(--h);color:var(--s);font:17px/1.5 system-ui,sans-serif;height:100dvh;display:flex;flex-direction:column;max-width:640px;margin:auto}
header{padding:16px 16px 8px}h1{margin:0;font-size:22px}header p{margin:0;color:var(--g);font-size:14px}
main{flex:1;overflow-y:auto;padding:8px 16px;display:flex;flex-direction:column;gap:10px}
.b{max-width:85%;padding:10px 14px;border-radius:14px;background:var(--l);border:1px solid var(--k);overflow-wrap:anywhere}
.b.en{align-self:flex-end;background:var(--z);border-color:var(--z);color:#fff}
#p{display:flex;gap:8px;flex-wrap:wrap;padding:8px 16px}#p button{background:none;border:1px solid var(--k);color:var(--s);border-radius:18px;padding:8px 13px;font:inherit;font-size:14px}
form{display:flex;gap:8px;padding:8px 16px 16px}input{flex:1;min-width:0;font:inherit;padding:11px 13px;border:1px solid var(--k);border-radius:12px;background:var(--l);color:var(--s)}
form button{font:inherit;border:0;border-radius:12px;padding:0 18px;background:var(--z);color:#fff}button:disabled{opacity:.5}
</style></head><body><header><h1>Morzsa</h1><p>Egy ESP8266 chip számolja a válaszokat, betűnként.</p></header><main id="m" aria-live="polite"></main>
<div id="p"><button>Ki vagy?</button><button>Mondj egy mesét!</button><button>Miért kék az ég?</button><button>Mi az a relé?</button></div>
<form id="f"><input id="q" maxlength="120" placeholder="Írj Morzsának" aria-label="Kérdés" autocomplete="off"><button id="k">Küldés</button></form><script>
const $=i=>document.getElementById(i),var_=ms=>new Promise(r=>setTimeout(r,ms));
const nevek="budapest,buda,pest,magyarország,duna,dunáb,balaton,morzsa,európa,tisza,rába,győr,pécs,szeged,debrecen,hortobágy,tokaj,alföld,mecsek,zsolnay,hévíz,kékestető,kárpát,afrik,ázsia,ausztrália,antarktisz,szahara,nílus,amazonas,amerik,egyiptom,párizs,nápoly,mohács,waterloo,raspberry,petőfi,sándor,istván,árpád,kölcsey,ferenc,erkel,rubik,ernő,bíró,lászló,józsef,neumann,jános,albert,einstein,newton,nikola,tesla,marie,curie,leonardo,vinci,galilei,kolumbusz,kristóf,napóleon,semmelweis,ignác,puskás,bartók,béla,liszt,neil,armstrong,gutenberg,dobó,jézus,jupiter,merkúr,vénusz,szaturnusz,uránusz,neptunusz,plútó,mars ,google,microsoft,linux,windows,android,arduino,python,bluetooth,lego,git ,tejút,nobel,eiffel,lánchíd,országház,aranycsapat,himnusz".split(",");
const jel=[["esp8266","ESP8266"],["esp32","ESP32"],["h2o","H2O"],["gpio","GPIO"],["gps","GPS"],["dns","DNS"],["ssd","SSD"],["html","HTML"],["pwm","PWM"],["i2c","I2C"],["qr-kód","QR-kód"],["ip-cím","IP-cím"],["wi-fi","Wi-Fi"],["javascript","JavaScript"],["c-vitamin","C-vitamin"],["c\\+\\+","C++"],["3d ","3D "],["ai-thinker","AI-Thinker"],["közép-Eur","Közép-Eur"],["észak-Eur","Észak-Eur"],["észak-Afr","Észak-Afr"],["mosoni-dun","Mosoni-Dun"],["raspberry pi","Raspberry Pi"],["nemzeti dal","Nemzeti dal"],["túró rudi","Túró Rudi"],["fekete-tenger","Fekete-tenger"],["eger vár","Eger vár"]];
function szep(s){const e=(m,u)=>{s=s.replace(new RegExp("(^|[ -])"+m,"gi"),(a,b)=>b+u)};s=s.replace(/(^|[.!?] )(\S)/g,(a,b,c)=>b+c.toUpperCase());for(const n of nevek)e(n,n[0].toUpperCase()+n.slice(1));for(const [m,u] of jel)e(m,u);return s.replace(/([Aa-zíéáűőúöüó] )(Budapesti|Egyiptomi) /g,(a,b,c)=>b+c.toLowerCase()+" ")}
function bubi(t,en){const d=document.createElement("div");d.className="b"+(en?" en":"");d.textContent=t;$("m").append(d);$("m").scrollTop=1e9;return d}
async function keres(u,o){const r=await fetch(u,o),j=await r.json();if(!r.ok)throw Error(j.hiba);return j}
async function kerdez(t){t=t.trim();if(!t||$("k").disabled)return;$("k").disabled=true;$("q").value="";bubi(t,1);const d=bubi("...");
try{const {id}=await keres("/api/kerdez",{method:"POST",body:new URLSearchParams({kerdes:t})});for(;;){await var_(250);const v=await keres("/api/valasz?id="+id);d.textContent=szep(v.valasz)||"...";$("m").scrollTop=1e9;if(v.kesz)break}}
catch(e){d.textContent=e instanceof TypeError?"Nem érem el a panelt. Be van kapcsolva?":e.message}$("k").disabled=false;$("q").focus()}
$("f").onsubmit=e=>{e.preventDefault();kerdez($("q").value)};document.querySelectorAll("#p button").forEach(b=>b.onclick=()=>kerdez(b.textContent));
</script></body></html>)HTML";
const char SETUP_PAGE[] PROGMEM = R"HTML(<!doctype html><html lang="hu"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Morzsa beállítása</title><style>body{font:18px/1.5 system-ui,sans-serif;max-width:420px;margin:auto;padding:20px}label{display:block;margin:14px 0}input,button{font:inherit;width:100%;padding:11px;box-sizing:border-box}</style>
<h1>Morzsa beállítása</h1><p>Add meg az otthoni, 2,4 GHz-es Wi-Fi adatait. Csak a panel tárolja őket.</p><form method="post" action="/mentes"><label>Wi-Fi neve<input name="nev" maxlength="32" required autocapitalize="off"></label><label>Jelszó<input name="jelszo" type="password" minlength="8" maxlength="63" required></label><button>Mentés</button></form></html>)HTML";
const char SAVED_PAGE[] PROGMEM = R"HTML(<!doctype html><html lang="hu"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Elmentve</title><body style="font:18px/1.5 system-ui,sans-serif;max-width:420px;margin:auto;padding:20px"><h1>Elmentve</h1><p>Morzsa újraindul. Lépj vissza az otthoni Wi-Fi-re, és fél perc múlva nyisd meg:</p><p>)HTML" "<a href=\"" MORZSA_CIM "\">" MORZSA_CIM "</a>" R"HTML(</p><p>Ha nem töltődik be, és a Morzsa-beallitas hálózat újra megjelenik, a jelszó hibás volt.</p></body></html>)HTML";
