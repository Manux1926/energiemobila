# Artículos añadidos el 26 nov 2026 (build.py los carga si existe este archivo).
NOTE = ('<p class="note">Unele linkuri către magazine pot fi linkuri de afiliere. Prețurile sunt orientative, '
        'verificate la data actualizării; verifică prețul final în magazin.</p>')

PAGES = [
{
    'slug': 'pana-de-curent-iarna',
    'date': '2026-11-26',
    'date_ro': '26 noiembrie 2026',
    'title': 'Pană de curent iarna: ce faci și ce stație îți trebuie',
    'kind': 'article',
    'short': 'Pană de curent iarna',
    'desc': 'Ce se oprește în casă la o pană de curent iarna, cât consumă centrala, frigiderul și routerul, ce capacitate de stație portabilă îți trebuie pentru 4, 12 sau 24 de ore.',
    'h1': 'Pană de curent iarna: ce faci și ce stație portabilă îți trebuie',
    'lead': 'Consumul real al aparatelor importante, trei scenarii calculate și greșelile periculoase de evitat.',
    'body': """<p>Iarna, o pană de curent nu înseamnă doar lumina stinsă. Centrala pe gaz se oprește și ea, pentru că pompa, ventilatorul și placa electronică au nevoie de curent. Frigiderul începe să se încălzească, routerul cade, iar telefoanele se descarcă exact când ai nevoie de ele. În 2025, românii au stat fără curent, în medie, aproape patru ore (indicele SAIDI, opriri planificate și accidentale, raportat de ANRE). Media ascunde însă diferențe mari: în zonele rurale și la capăt de rețea, o pană după o furtună de zăpadă poate dura o noapte întreagă.</p>
<p>Vestea bună: pentru aparatele care contează cu adevărat nu ai nevoie de un generator pe benzină. O stație de alimentare portabilă, adică o baterie mare cu prize de 230 V, ține centrala, frigiderul, routerul și câteva becuri ore în șir, în liniște și fără gaze de eșapament.</p>

<h2>Pasul 1: ce vrei să ții pornit</h2>
<p>Nu ai nevoie de toată casa. Fă lista scurtă a aparatelor esențiale și notează puterea lor (o găsești pe eticheta aparatului sau în manual). Valorile de mai jos sunt tipice pentru o locuință obișnuită:</p>
<div class="tw"><table class="t"><tr><th>Aparat</th><th>Putere tipică</th><th>Consum în 12 ore</th></tr>
<tr><td>Centrală murală pe gaz (pompă, ventilator, electronică)</td><td>60–150 W, în medie ~90 W</td><td>~1.100 Wh</td></tr>
<tr><td>Frigider combinat clasa A–C</td><td>pornește și se oprește singur</td><td>~400–600 Wh</td></tr>
<tr><td>Router Wi-Fi + ONT/modem</td><td>10–20 W</td><td>~180 Wh</td></tr>
<tr><td>3 becuri LED</td><td>3 × 8 W</td><td>~150 Wh (6 ore aprinse)</td></tr>
<tr><td>Încărcare 3 telefoane</td><td>~15 Wh fiecare</td><td>~45 Wh</td></tr>
<tr><td>Laptop</td><td>40–60 W</td><td>~200 Wh (4 ore)</td></tr>
<tr><td>Televizor LED 43"</td><td>60–90 W</td><td>~300 Wh (4 ore)</td></tr></table></div>
<p>Aparatele care încălzesc cu rezistență (aeroterma, fierbătorul, cuptorul cu microunde, plita electrică) consumă 1.000–2.500 W. O stație de 1 kWh le poate porni, dar le ține doar câteva zeci de minute. Pentru căldură, soluția corectă la o pană este să ții <strong>centrala pe gaz</strong> pornită, nu să încălzești cu curent din baterie.</p>

<h2>Pasul 2: cât timp trebuie să reziști</h2>
<p>Capacitatea stației se măsoară în wați-oră (Wh). În practică poți folosi cam 85% din ea, din cauza pierderilor din invertor. Iată trei scenarii realiste:</p>
<div class="tw"><table class="t"><tr><th>Scenariu</th><th>Ce ții pornit</th><th>Energie necesară</th><th>Stație potrivită</th></tr>
<tr><td>Pană scurtă, 3–4 ore</td><td>router, becuri, telefoane, laptop</td><td>~150–250 Wh</td><td>~300 Wh (clasa River 3 Plus)</td></tr>
<tr><td>O seară și o noapte, ~12 ore</td><td>centrală, frigider, router, becuri, telefoane</td><td>~1.700–2.000 Wh</td><td>2 kWh sau 1 kWh fără frigider</td></tr>
<tr><td>O zi întreagă, 24 de ore</td><td>centrală, frigider, router, becuri</td><td>~3.300–3.800 Wh</td><td>3 kWh sau 2 kWh + reîncărcare</td></tr></table></div>
<p>Dacă vrei să calculezi exact pentru aparatele tale, folosește <a href="/calculator-autonomie.html">calculatorul de autonomie</a>: alegi aparatele și vezi câte ore ține fiecare capacitate.</p>

<h2>Ce stație alegi, pe scurt</h2>
<ul><li><strong>Sub 300 Wh</strong>: pentru internet, lumină și telefoane la o pană scurtă. Ușoară, ieftină, bună și pentru mașină sau camping. Nu ține centrala o noapte.</li>
<li><strong>Clasa 1 kWh</strong> (1.000–1.100 Wh): punctul ideal pentru un apartament. Ține centrala aproximativ 9 ore singură sau centrala plus routerul și becurile o seară întreagă. Pentru frigider pe toată noaptea devine la limită.</li>
<li><strong>Clasa 2 kWh</strong>: centrala, frigiderul și routerul toată noaptea, cu rezervă. Alegerea bună pentru o casă cu pene dese.</li>
<li><strong>3 kWh sau mai mult</strong>: rezervă serioasă pentru o zi întreagă sau pentru o casă de vacanță; de obicei se pot extinde cu baterii suplimentare.</li></ul>
{{CARDS:ecoflow-river-3-plus,anker-solix-c1000x,ecoflow-delta-3-max}}

<h2>Cum conectezi centrala corect</h2>
<p>Dacă centrala are ștecher, o muți direct din priza de perete în stație. Dacă e legată fix în instalație, cere unui electrician autorizat să monteze o priză dedicată sau un comutator; nu improviza. Centralele moderne au nevoie de <strong>undă sinusoidală pură</strong>, pe care o oferă toate stațiile de calitate. Unele sunt sensibile la polaritate: dacă afișează o eroare când le pornești de pe stație, întoarce ștecherul în priză. Detaliile, cu un tabel pe capacități, sunt în ghidul <a href="/statie-portabila-centrala-termica.html">stație portabilă pentru centrala termică</a>.</p>
<p>Un lucru util: multe stații au funcție <strong>UPS</strong>. Le ții permanent în priză, cu centrala sau routerul legate la ele, iar când pică rețeaua comută singure pe baterie în câteva milisecunde. Nu mai trebuie să cobori în beci cu lanterna ca să muți ștechere.</p>

<h2>Greșeli periculoase de evitat</h2>
<div class="box">Nu porni niciodată un generator pe benzină în casă, în garaj, pe balconul închis sau lângă o fereastră deschisă. Monoxidul de carbon nu are miros și poate ucide în câteva minute. Nu încălzi locuința cu aragazul sau cuptorul pe gaz.</div>
<ul><li><strong>Nu băga stația sau generatorul în priza casei</strong> ca să „alimentezi toată instalația”. Fără un comutator de transfer montat de electrician, curentul poate ajunge înapoi în rețea și pune în pericol echipele care lucrează la avarie.</li>
<li><strong>Nu acoperi stația</strong> și nu o ține lângă calorifer sau sobă; are nevoie de ventilație.</li>
<li><strong>Nu lăsa frigiderul deschis</strong> „să vezi dacă mai e rece”. Fiecare deschidere scurtează timpul cât alimentele rămân în siguranță.</li></ul>

<h2>Lista de pregătire pentru iarnă</h2>
<ol><li>Încarcă stația la 100% la începutul iernii și verifică-o o dată pe lună. Bateriile LiFePO4 pierd foarte puțin în depozitare.</li>
<li>Pune lângă ea un prelungitor scurt și de calitate și notează pe o hârtie ce aparat merge în ce priză.</li>
<li>Ține o lanternă frontală și un power bank încărcat pentru drumul până la stație.</li>
<li>Dacă ai un kit solar sau un panou pliabil, verifică-l: chiar și iarna, în zilele însorite, reîncarcă o parte din baterie.</li>
<li>Notează numărul de avarii al distribuitorului tău (este trecut pe factură).</li></ol>

<h2>Ai dreptul la compensații</h2>
<p>Conform standardului de performanță ANRE pentru distribuția energiei electrice, operatorii de distribuție trebuie să acorde compensații între 5 și 300 de lei clienților afectați de întreruperi neplanificate, atunci când acestea depășesc durata sau numărul stabilit de standard. Compensațiile pentru întreruperi se acordă pe factură, iar pentru aparatele defectate de variațiile de tensiune trebuie să depui o cerere la distribuitor în termenul prevăzut (de regulă câteva zile de la incident). Păstrează dovezi: ora întreruperii, fotografii, bonuri de reparație.</p>
<p class="note">Surse: ANRE (indicele SAIDI 2025 și standardul de performanță pentru serviciul de distribuție), fișele tehnice ale producătorilor de stații. Consumurile sunt orientative; verifică eticheta aparatelor tale.</p>""" + NOTE,
    'faq': [
        ('Ce stație portabilă îmi trebuie ca să țin centrala pe gaz o noapte?',
         'O centrală murală consumă în medie 80–100 W. Pentru 10–12 ore ai nevoie de aproximativ 1.100 Wh utilizabili, deci de o stație de 1.000–1.300 Wh. Dacă vrei și frigiderul, alege clasa de 2 kWh.'),
        ('Pot încălzi casa cu o stație portabilă?',
         'Practic nu. O aerotermă de 2.000 W golește o stație de 1 kWh în aproximativ 25 de minute. Folosește stația ca să ții pornită centrala pe gaz, care produce căldura din gaz și are nevoie doar de puțin curent.'),
        ('Pot lăsa stația conectată permanent la centrală?',
         'Da, dacă stația are funcție UPS sau pass-through. O ții în priză, centrala e legată la stație, iar la pană comută automat pe baterie. Verifică în manual timpul de comutare și dacă producătorul recomandă folosirea permanentă ca UPS.'),
    ],
},
{
    'slug': 'cat-tine-frigiderul-pe-statie',
    'date': '2026-11-26',
    'date_ro': '26 noiembrie 2026',
    'title': 'Cât ține un frigider pe o stație portabilă? Calcul simplu',
    'kind': 'article',
    'short': 'Frigiderul pe stație',
    'desc': 'Cât consumă un frigider pe zi, ce înseamnă vârful de pornire al compresorului și câte ore ține pe o stație de 300 Wh, 1 kWh, 2 kWh sau 3 kWh. Cu tabel și sfaturi.',
    'h1': 'Cât ține un frigider pe o stație portabilă',
    'lead': 'Consumul real pe zi, vârful de pornire și un tabel pe capacități, plus cum câștigi ore în plus.',
    'body': """<p>Frigiderul este, după centrală, aparatul pe care oamenii vor cel mai des să-l țină pornit la o pană de curent. Vestea bună este că un frigider modern consumă mult mai puțin decât crezi: nu merge non-stop, ci pornește compresorul câteva minute, apoi se oprește. Vestea mai puțin bună este că, la fiecare pornire, cere pentru o clipă de câteva ori mai mult decât puterea lui normală. Ambele contează când alegi stația.</p>

<h2>Cât consumă un frigider pe zi</h2>
<p>Cea mai bună sursă este eticheta energetică: pe ea scrie consumul anual în kWh. Împarte la 365 și ai consumul pe zi.</p>
<div class="tw"><table class="t"><tr><th>Tip de frigider</th><th>Consum anual tipic (etichetă)</th><th>Consum pe zi</th></tr>
<tr><td>Frigider mic sub blat</td><td>~100–150 kWh</td><td>~0,3–0,4 kWh</td></tr>
<tr><td>Combină frigorifică modernă, clasa A–C</td><td>~150–250 kWh</td><td>~0,4–0,7 kWh</td></tr>
<tr><td>Combină mai veche sau clasa E–F</td><td>~250–350 kWh</td><td>~0,7–1 kWh</td></tr>
<tr><td>Side-by-side mare</td><td>~350–450 kWh</td><td>~1–1,2 kWh</td></tr></table></div>
<p>Atenție: consumul de pe etichetă este măsurat în laborator, la o temperatură a camerei constantă. Iarna, într-o bucătărie mai rece, frigiderul consumă de obicei <em>mai puțin</em>; vara, mai mult. Dacă ai o priză inteligentă sau un wattmetru, măsoară consumul real o zi întreagă: este cel mai exact.</p>

<h2>Vârful de pornire: de ce contează puterea stației</h2>
<p>Motorul compresorului are nevoie la pornire de un curent mare pentru o fracțiune de secundă. Un frigider care consumă 100–150 W în funcționare poate cere de 3–5 ori mai mult la pornire. Frigiderele cu compresor <strong>inverter</strong> pornesc mult mai lin. Orice stație serioasă de peste 500 W putere continuă face față fără probleme; stațiile foarte mici (300 W) pot opri ieșirea la fiecare pornire. Dacă ai o stație mică, verifică în fișa tehnică puterea de vârf (surge) și încearcă frigiderul înainte de iarnă, nu în timpul penei.</p>

<h2>Câte ore ține, pe capacități</h2>
<p>Calculul: capacitatea stației × 0,85 (energia utilizabilă după pierderile invertorului) împărțit la consumul frigiderului pe oră.</p>
<div class="tw"><table class="t"><tr><th>Stație</th><th>Energie utilizabilă</th><th>Frigider 0,5 kWh/zi</th><th>Frigider 0,8 kWh/zi</th><th>Frigider 1,2 kWh/zi</th></tr>
<tr><td>~300 Wh</td><td>~250 Wh</td><td>~12 ore</td><td>~7,5 ore</td><td>~5 ore</td></tr>
<tr><td>~1.000 Wh</td><td>~870 Wh</td><td>~1,7 zile</td><td>~26 de ore</td><td>~17 ore</td></tr>
<tr><td>~2.000 Wh</td><td>~1.740 Wh</td><td>~3,5 zile</td><td>~2,2 zile</td><td>~1,4 zile</td></tr>
<tr><td>~3.000 Wh</td><td>~2.610 Wh</td><td>~5 zile</td><td>~3,3 zile</td><td>~2,2 zile</td></tr></table></div>
<p>Valorile sunt pentru frigider singur. Dacă pe aceeași stație ai și centrala (~90 W), routerul și becurile, împarte timpul cam la jumătate sau mai mult. Combinațiile exacte le faci în <a href="/calculator-autonomie.html">calculatorul de autonomie</a>.</p>
{{CARDS:anker-solix-c1000x,ecoflow-delta-3-plus,bluetti-premium-100-v2}}

<h2>Cum câștigi ore în plus</h2>
<ul><li><strong>Nu deschide ușa.</strong> Un frigider închis păstrează alimentele în siguranță în jur de 4 ore fără curent, iar un congelator plin în jur de 48 de ore (24 de ore dacă e pe jumătate gol). Asta înseamnă că nu trebuie să-l ții alimentat continuu.</li>
<li><strong>Alimentează-l pe tranșe.</strong> La o pană lungă, poți porni frigiderul de pe stație câte o oră la 3–4 ore. Consumi mai puțin, iar temperatura din interior rămâne sigură. Verifică cu un termometru: sub 4 °C în frigider, sub −18 °C în congelator.</li>
<li><strong>Umple spațiile goale</strong> cu sticle de apă: masa rece ține temperatura mai bine decât aerul.</li>
<li><strong>Folosește frigul de afară.</strong> Iarna, balconul sau o cutie izotermă cu acumulatori de frig pot prelua o parte din alimente, cu grijă să nu înghețe ce nu trebuie.</li>
<li><strong>Setează termostatul cu un grad mai sus</strong> la începutul penei; reduce numărul de porniri ale compresorului.</li></ul>

<h2>Ce să nu faci</h2>
<ul><li>Nu lega frigiderul la stație printr-un prelungitor subțire, cu multe aparate pe el.</li>
<li>Nu folosi modul „eco” al stației dacă oprește automat ieșirea AC la consum mic: între cicluri, frigiderul consumă aproape nimic, iar stația îl poate opri.</li>
<li>Nu așeza stația lângă grila fierbinte din spatele frigiderului.</li></ul>
<p class="note">Surse: etichetele energetice UE pentru aparate frigorifice, recomandările de siguranță alimentară pentru pene de curent (USDA / FoodSafety.gov), fișele tehnice ale stațiilor. Consumurile sunt orientative.</p>""" + NOTE,
    'faq': [
        ('Merge un frigider pe o stație de 300 W?',
         'Uneori, dar e la limită: la pornire, compresorul cere pentru o clipă de câteva ori puterea normală, iar stația poate opri ieșirea. Pentru frigider, alege o stație cu cel puțin 600–1.000 W putere continuă.'),
        ('Câte ore ține o stație de 1 kWh un frigider?',
         'Pentru o combină modernă care consumă ~0,6–0,8 kWh pe zi, aproximativ 26–35 de ore, dacă stația alimentează doar frigiderul. Cu centrala și routerul pe aceeași stație, timpul scade la o noapte.'),
        ('Trebuie să țin frigiderul pornit toată pana?',
         'Nu neapărat. Închis, un frigider păstrează alimentele în siguranță în jur de 4 ore. La pene lungi, îl poți alimenta câte o oră la câteva ore, verificând temperatura cu un termometru.'),
    ],
},
{
    'slug': 'generator-sau-statie-portabila',
    'date': '2026-11-26',
    'date_ro': '26 noiembrie 2026',
    'title': 'Generator sau stație portabilă? Comparație completă',
    'kind': 'article',
    'short': 'Generator sau stație?',
    'desc': 'Generator pe benzină sau stație de alimentare portabilă pentru pene de curent: preț, autonomie, zgomot, siguranță, întreținere și când merită fiecare. Comparație cu cifre.',
    'h1': 'Generator pe benzină sau stație portabilă: ce alegi pentru pene de curent',
    'lead': 'Cât costă, cât țin, cât de zgomotoase sunt și unde are fiecare avantaj real.',
    'body': """<p>Ani la rând, singura soluție pentru pene de curent a fost generatorul pe benzină. Astăzi, stațiile de alimentare portabile cu baterie LiFePO4 fac aceeași treabă pentru majoritatea apartamentelor și caselor, fără zgomot și fără gaze de eșapament. Totuși, generatorul nu a devenit inutil: la pene de mai multe zile sau la consumatori mari, încă are avantaje. Iată o comparație cinstită.</p>

<h2>Comparația pe scurt</h2>
<div class="tw"><table class="t"><tr><th></th><th>Generator pe benzină (~2 kW)</th><th>Stație portabilă (~1–2 kWh)</th></tr>
<tr><td>Preț de pornire</td><td>~1.100 lei (clasic), ~1.800 lei (cu invertor)</td><td>~3.000–4.000 lei (1 kWh), ~6.000 lei (2 kWh)</td></tr>
<tr><td>Autonomie</td><td>câteva ore pe rezervor, dar o realimentezi oricând</td><td>limitată de capacitate; se reîncarcă din priză, solar sau mașină</td></tr>
<tr><td>Folosire în interior</td><td><strong>Interzisă</strong> (monoxid de carbon)</td><td>Da, oriunde în casă</td></tr>
<tr><td>Zgomot</td><td>de la ~70 dB(A) la invertoarele silențioase până la peste 90 dB(A) la cele clasice</td><td>practic silențioasă; ventilator doar la consum mare</td></tr>
<tr><td>Pornire</td><td>manuală, afară, pe frig</td><td>instantanee; multe au UPS automat</td></tr>
<tr><td>Întreținere</td><td>ulei, bujie, combustibil proaspăt, pornire lunară</td><td>practic zero; o încărcare la câteva luni</td></tr>
<tr><td>Consumatori mari (pompă, sudură, unelte)</td><td>Da, cu limita puterii</td><td>Da, dar golesc bateria repede</td></tr>
<tr><td>Calitatea curentului</td><td>bună doar la modelele cu invertor</td><td>undă sinusoidală pură, sigură pentru electronice și centrală</td></tr></table></div>

<h2>Cât costă cu adevărat</h2>
<p>Un generator clasic de 2 kW pornește de la aproximativ 1.100 de lei, iar unul cu invertor, mai silențios și cu curent „curat” pentru centrală și electronice, de la aproximativ 1.800 de lei (de exemplu Hyundai HY2000Si D la Hornbach). Modelele de referință, ca Honda EU22i, costă de câteva ori mai mult. Pe hârtie, generatorul este mult mai ieftin.</p>
<p>Diferența se micșorează când pui la socoteală tot: canistra și benzina proaspătă (benzina veche de câteva luni strică carburatorul), uleiul, faptul că trebuie pornit lunar ca să nu se înțepenească și, mai ales, că îl folosești doar afară. O stație de 1 kWh costă mai mult la cumpărare, dar nu are costuri de funcționare și o poți folosi și în rest: camping, rulotă, unelte în grădină, sau ca UPS permanent pentru router și centrală.</p>

<h2>Autonomie: unde câștigă generatorul</h2>
<p>Un generator cu invertor de 2 kW, ca Honda EU22i (1,8 kW putere continuă, rezervor de 3,6 litri), merge în jur de 3,5 ore la două treimi din putere și mult mai mult la sarcină mică. Când se termină benzina, torni alta și merge mai departe. La o pană de trei zile într-o zonă izolată, asta e greu de egalat cu o baterie.</p>
<p>O stație de 1 kWh ține centrala aproximativ 9 ore, iar una de 2 kWh centrala, frigiderul și routerul toată noaptea. După aceea trebuie reîncărcată. Iarna, un panou solar pliabil de 200 W aduce doar câteva sute de Wh pe zi, în zilele senine. Pentru majoritatea penelor din orașe (câteva ore), capacitatea unei stații este suficientă; pentru pene de mai multe zile, nu.</p>

<h2>Siguranța: unde câștigă clar stația</h2>
<div class="box">Generatorul pe benzină se folosește doar afară, departe de uși, ferestre și guri de aerisire. Monoxidul de carbon nu are miros și se acumulează rapid în garaje, beciuri și balcoane închise. Nu conecta niciodată un generator la priza casei fără un comutator de transfer montat de un electrician autorizat.</div>
<p>Iarna, tentația de a ține generatorul „doar puțin” în garaj sau pe balcon este mare, pentru că afară e frig, plouă sau ninge. Exact atunci se întâmplă accidentele. O stație portabilă stă lângă centrală, în bucătărie sau în dormitor, fără niciun risc de acest tip.</p>

<h2>Când alegi generatorul</h2>
<ul><li>Locuiești într-o zonă unde penele durează des o zi sau mai mult.</li>
<li>Ai consumatori mari care trebuie să meargă ore în șir: pompă de puț, hidrofor, unelte pe șantier.</li>
<li>Ai unde să-l folosești în siguranță, afară, sub un acoperiș deschis, și ești dispus să-l întreții.</li></ul>

<h2>Când alegi stația portabilă</h2>
<ul><li>Locuiești la bloc sau într-o casă fără loc sigur pentru generator.</li>
<li>Penele tale durează de obicei câteva ore și vrei să ții centrala, frigiderul și internetul.</li>
<li>Vrei să funcționeze automat (UPS), fără să cobori noaptea să pornești ceva.</li>
<li>O vei folosi și în afara penelor: camping, mașină, grădină, panou solar de balcon.</li></ul>

<h2>Varianta hibridă</h2>
<p>Mulți aleg ambele: stația ține casa automat și în liniște la penele obișnuite, iar un generator mic cu invertor reîncarcă stația câteva ore pe zi la penele foarte lungi. Multe stații acceptă încărcare direct de la generator. Așa generatorul merge puțin, afară, iar în casă ai curent tot timpul.</p>
{{CARDS:anker-solix-c1000x,ecoflow-delta-3-max,anker-solix-f3000}}
<p>Ca să vezi ce capacitate îți trebuie pentru aparatele tale, folosește <a href="/calculator-autonomie.html">calculatorul de autonomie</a>; pentru scenariile de iarnă, citește și <a href="/pana-de-curent-iarna.html">ghidul pentru pană de curent iarna</a>.</p>
<p class="note">Surse: fișele tehnice Honda EU22i, oferta Hornbach România pentru Hyundai HY2000Si D, fișele tehnice ale stațiilor. Prețurile sunt orientative, din noiembrie 2026.</p>""" + NOTE,
    'faq': [
        ('Pot ține generatorul pe balcon?',
         'Nu, dacă balconul este închis sau aproape de ferestre și uși. Gazele de eșapament conțin monoxid de carbon, care poate intra în locuință. Generatorul se folosește doar afară, în spațiu deschis, departe de deschideri.'),
        ('Merge centrala pe gaz pe generator?',
         'Da, dar alege un generator cu invertor. Generatoarele clasice pot avea tensiune și frecvență instabile, iar plăcile electronice ale centralelor sunt sensibile. Stațiile portabile oferă undă sinusoidală pură.'),
        ('Ce e mai ieftin pe termen lung?',
         'Generatorul e mai ieftin la cumpărare, dar are costuri de benzină și întreținere și se folosește doar afară. Stația costă mai mult la început, dar nu are costuri de funcționare și o poți folosi și în rest: camping, unelte, UPS.'),
    ],
},
]


# --- 2 dic 2026: model RoboAsig: caseta de oferta sus duce la unealta site-ului
import site_energiemobila as _s_top
_s_top.SITE['top_offer'] = {'text': '<b>Cât ține stația ta?</b> Calculează autonomia pentru frigider, centrală, router sau laptop.', 'href': '/calculator-autonomie.html', 'btn': 'Calculează autonomia'}


# --- 4 dic 2026: linkuri de afiliere Profitshare (site aprobat 4 dic) + fotografii de produs de la magazin
import site_energiemobila_p as _p_aff
_AFF = {
    'ecoflow-delta-3-max': {'price': '5.900 lei', 'price_ron': 5900, 'old': '~6.000 lei', 'link': 'https://l.profitshare.ro/l/17828761', 'link_label': 'Vezi oferta la Vexio', 'store': 'pagina produsului la Vexio.ro', 'price_note': 'Preț văzut la Vexio.ro pe 4 decembrie 2026. Verifică prețul actual.', 'img': 'https://www.vexio.ro/images/products/img_202509251351/3274969/full/powerstation-ecoflow-statie-de-incarcare-portabila-ecoflow-delta-3-max-2048wh-2400w-7465798.png', 'img_credit': 'Foto: Vexio.ro'},
    'anker-solix-f3000': {'price': '10.300 lei', 'price_ron': 10300, 'old': '~9.800 lei', 'link': 'https://l.profitshare.ro/l/17828763', 'link_label': 'Vezi oferta la Vexio', 'store': 'pagina produsului la Vexio.ro', 'price_note': 'Preț văzut la Vexio.ro pe 4 decembrie 2026. Verifică prețul actual.', 'img': 'https://www.vexio.ro/images/products/img_202601161332/3413536/full/powerstation-anker-solix-statie-de-alimentare-portabila-anker-solix-f3000-3-072wh-3600w-7690351.png', 'img_credit': 'Foto: Vexio.ro'},
    'bluetti-premium-100-v2': {'price': '3.450 lei', 'price_ron': 3450, 'old': '3.590 lei', 'link': 'https://l.profitshare.ro/l/17828417', 'link_label': 'Vezi oferta la MatHaus', 'store': 'pagina produsului la MatHaus.ro', 'price_note': 'Preț văzut la MatHaus.ro pe 4 decembrie 2026. Verifică prețul actual.', 'img': None, 'img_credit': None},
}
for _x in _p_aff.PRODUCTS:
    _u = _AFF.get(_x['slug'])
    if not _u:
        continue
    for _k in ('price', 'price_ron', 'link', 'link_label', 'store', 'price_note'):
        _x[_k] = _u[_k]
    if _u['img']:
        _x['img'], _x['img_credit'] = _u['img'], _u['img_credit']
    _x['meta'] = _x.get('meta', '').replace(_u['old'], _u['price'].split(' (')[0])


# --- 4 dic 2026: portada „escaparate” (stil Apple): erou animat, galerie, cifre mari, gamă, comparație
import site_energiemobila as _s_home
_PH = {x['slug']: x for x in _p_aff.PRODUCTS}
_HAS_IMG = {'ecoflow-river-3-plus', 'ecoflow-delta-3-plus', 'bluetti-premium-100-v2', 'ecoflow-delta-3-max', 'anker-solix-f3000'}


def _pic(slug, cls=''):
    x = _PH[slug]
    if slug in _HAS_IMG:
        return '<img class="%s" src="/img/%s.webp" alt="%s" loading="lazy" decoding="async">' % (cls, slug, x['name'])
    return '<div class="%s xa">%s</div>' % (cls, x.get('art', ''))


def _wh(slug):
    for k, v in _PH[slug]['keys']:
        if k in ('Capacitate', 'Putere'):
            return v
    return ''


_GAL = [
    ('ecoflow-river-3-plus', '286 Wh.', 'Routerul merge toată noaptea.'),
    ('ecoflow-delta-3-plus', '1 kWh.', 'Plină în aproximativ o oră.'),
    ('bluetti-premium-100-v2', '2.000 W.', 'Cea mai multă putere din clasa de 1 kWh.'),
    ('ecoflow-delta-3-max', '2 kWh.', 'O noapte întreagă fără curent, fără griji.'),
    ('anker-solix-f3000', '3 kWh.', 'Alimentează aproape orice din casă.'),
]
_gal = ''.join('<a class="xg-card" href="/%s.html"><span class="xg-k">%s</span><b>%s</b><span class="xg-t">%s</span>%s<span class="xg-more">Află mai mult ›</span></a>'
               % (s, _PH[s]['name'], h, t, _pic(s, 'xg-img')) for s, h, t in _GAL)

_STATS = [('87', 'h', 'router Wi-Fi', '10 W'), ('17', 'h', 'frigider', '~50 W în medie'),
          ('9', 'h', 'pompa centralei', '~100 W'), ('14', 'h', 'laptop', '60 W')]
_stats = ''.join('<div class="xs-i"><div class="xs-n"><span data-to="%s">0</span><small>%s</small></div><div class="xs-l">%s</div><div class="xs-c">%s</div></div>'
                 % (n, u, l, c) for n, u, l, c in _STATS)

_line = ''
for x in _p_aff.PRODUCTS:
    aff = 'profitshare' in x.get('link', '')
    _line += ('<div class="xl-card">%s<div class="xl-b"><span class="xl-r">%s</span><h3>%s</h3><div class="xl-big">%s</div><p>%s</p>'
              '<div class="xl-p">%s</div><div class="xl-cta"><a class="xbtn" href="/%s.html">Detalii</a>%s</div></div></div>') % (
        _pic(x['slug'], 'xl-img'), x.get('ribbon') or '&nbsp;', x['name'], _wh(x['slug']), x.get('tagline', ''), x['price'], x['slug'],
        ('<a class="xlink" href="%s" rel="sponsored nofollow noopener" target="_blank">%s ›</a>' % (x['link'], x.get('link_label', 'Vezi oferta'))) if aff else '')


def _cmp(slug, rows):
    x = _PH[slug]
    return '<div class="xc-col">%s<h3>%s</h3><p class="xc-t">%s</p><ul>%s</ul><div class="xc-p">%s</div><a class="xbtn" href="/%s.html">Detalii</a></div>' % (
        _pic(slug, 'xc-img'), x['name'], x.get('tagline', ''), ''.join('<li><span>%s</span><b>%s</b></li>' % kv for kv in rows), x['price'], slug)


_cmp_html = _cmp('ecoflow-river-3-plus', [('Capacitate', '286 Wh'), ('Putere', '600 W'), ('Router 10 W', '~24 h'), ('Frigider ~50 W', '~5 h'), ('Pentru', 'router, laptop, cort')]) + \
    _cmp('ecoflow-delta-3-max', [('Capacitate', '2.048 Wh'), ('Putere', '2.400 W'), ('Router 10 W', '~174 h'), ('Frigider ~50 W', '~35 h'), ('Pentru', 'pene lungi, centrală, frigider')])

_HERO_SVG = """<svg class="xh-svg" viewBox="0 0 900 420" role="img" aria-label="Animație: se ia curentul, stația portabilă alimentează frigiderul, routerul și lampa">
<defs><radialGradient id="xglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#3ff2b0" stop-opacity=".55"/><stop offset="1" stop-color="#3ff2b0" stop-opacity="0"/></radialGradient>
<linearGradient id="xst" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3442"/><stop offset="1" stop-color="#141a22"/></linearGradient></defs>
<g class="xh-stars" fill="#fff"><circle cx="80" cy="40" r="1.4"/><circle cx="190" cy="80" r="1"/><circle cx="320" cy="30" r="1.2"/><circle cx="610" cy="55" r="1.3"/><circle cx="760" cy="28" r="1"/><circle cx="840" cy="90" r="1.4"/></g>
<path d="M120 400V220l170-110 170 110v180z" fill="#1b232d"/><path d="M100 230l190-125 190 125" fill="none" stroke="#2b3644" stroke-width="10" stroke-linejoin="round"/>
<rect class="xh-win" x="160" y="250" width="70" height="60" rx="4"/><rect class="xh-win" x="350" y="250" width="70" height="60" rx="4"/><rect x="255" y="300" width="70" height="100" rx="4" fill="#121820"/>
<line x1="0" y1="401" x2="900" y2="401" stroke="#222b36" stroke-width="2"/>
<circle class="xh-glow" cx="560" cy="350" r="90" fill="url(#xglow)"/>
<g transform="translate(515 300)"><rect width="90" height="100" rx="12" fill="url(#xst)" stroke="#3a4656"/><rect x="14" y="16" width="62" height="22" rx="4" fill="#0d1218"/><rect class="xh-bar" x="17" y="19" width="56" height="16" rx="3" fill="#3ff2b0"/>
<circle cx="30" cy="70" r="7" fill="#0d1218"/><circle cx="60" cy="70" r="7" fill="#0d1218"/></g>
<path class="xh-wire" d="M605 330 C 660 330 660 260 700 260"/><path class="xh-wire" d="M605 350 C 680 350 700 350 760 350"/><path class="xh-wire" d="M605 370 C 650 390 700 395 820 300"/>
<g transform="translate(700 205)"><rect width="50" height="110" rx="6" fill="#d9dee5"/><line x1="0" y1="40" x2="50" y2="40" stroke="#aab3bf" stroke-width="3"/><rect x="40" y="12" width="4" height="18" rx="2" fill="#8b95a3"/><rect x="40" y="50" width="4" height="22" rx="2" fill="#8b95a3"/></g>
<g transform="translate(760 330)"><rect width="56" height="20" rx="5" fill="#d9dee5"/><circle class="xh-led" cx="12" cy="10" r="3"/><circle class="xh-led" cx="24" cy="10" r="3"/><line x1="10" y1="0" x2="4" y2="-22" stroke="#d9dee5" stroke-width="3"/><line x1="46" y1="0" x2="52" y2="-22" stroke="#d9dee5" stroke-width="3"/></g>
<g transform="translate(805 230)"><line x1="15" y1="30" x2="15" y2="70" stroke="#aab3bf" stroke-width="4"/><path d="M0 30 L30 30 L22 8 L8 8z" fill="#d9dee5"/><circle class="xh-lamp" cx="15" cy="34" r="30" fill="#ffd36b"/></g>
<text class="xh-cap1" x="290" y="190" text-anchor="middle">22:14 · pană de curent</text>
<text class="xh-cap2" x="660" y="180" text-anchor="middle">stația preia consumul</text>
</svg>"""

_HOME_TOP = """<style>
.xh,.xg,.xs,.xl,.xc,.xsc{--x-ink:#1d1d1f;--x-mut:#6e6e73;--x-acc:#00a37a}
.xh{background:radial-gradient(120% 90% at 50% 0,#1b2633 0,#0b0f14 60%);color:#f5f5f7;text-align:center;padding:70px 0 0;overflow:hidden}
.xh .xey{font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:#3ff2b0;font-weight:700;margin:0 0 14px}
.xh h1{font-size:clamp(38px,7vw,80px);line-height:1.04;letter-spacing:-.025em;margin:0 auto 18px;max-width:14ch;font-weight:800}
.xh .xsub{font-size:clamp(18px,2.2vw,24px);color:#a1a1a6;max-width:36ch;margin:0 auto 26px;line-height:1.35}
.xh .xctas{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin-bottom:26px}
.xbtn{display:inline-block;background:var(--x-acc,#00a37a);color:#fff!important;border-radius:980px;padding:11px 22px;font-weight:700;text-decoration:none;font-size:16px}
.xbtn.ghost{background:transparent;color:#3ff2b0!important;border:1.5px solid #3ff2b0}
.xlink{color:var(--x-acc,#00a37a);font-weight:700;text-decoration:none;font-size:16px}
.xh-svg{display:block;width:min(1000px,100%);margin:0 auto}
.xh-win{fill:#ffd36b;animation:xwin 9s infinite}.xh-lamp{opacity:0;animation:xlamp 9s infinite}.xh-glow{opacity:0;animation:xon 9s infinite}
.xh-bar{transform-origin:17px 0;animation:xbar 9s infinite}.xh-wire{fill:none;stroke:#3ff2b0;stroke-width:3;stroke-dasharray:8 10;opacity:0;animation:xwire 9s infinite,xdash 1s linear infinite}
.xh-led{fill:#3a4656;animation:xled 9s infinite}.xh-cap1,.xh-cap2{font:600 18px Inter,system-ui,sans-serif;fill:#a1a1a6}.xh-cap1{animation:xc1 9s infinite}.xh-cap2{fill:#3ff2b0;opacity:0;animation:xon 9s infinite}
.xh-stars{opacity:.0;animation:xstars 9s infinite}
@keyframes xwin{0%,18%{fill:#ffd36b}22%,100%{fill:#121820}}@keyframes xstars{0%,18%{opacity:0}26%,100%{opacity:.8}}
@keyframes xon{0%,34%{opacity:0}42%,92%{opacity:1}100%{opacity:0}}@keyframes xwire{0%,36%{opacity:0}44%,92%{opacity:1}100%{opacity:0}}
@keyframes xlamp{0%,46%{opacity:0}52%,92%{opacity:.55}100%{opacity:0}}@keyframes xled{0%,48%{fill:#3a4656}52%,92%{fill:#3ff2b0}100%{fill:#3a4656}}
@keyframes xbar{0%,40%{transform:scaleX(1)}92%{transform:scaleX(.72)}100%{transform:scaleX(1)}}@keyframes xdash{to{stroke-dashoffset:-18}}
@keyframes xc1{0%,14%{opacity:0}22%,30%{opacity:1}38%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){.xh *{animation:none!important}.xh-win{fill:#121820}.xh-lamp{opacity:.55}.xh-glow,.xh-wire,.xh-cap2{opacity:1}}
.xnav{position:sticky;top:0;z-index:20;background:rgba(251,251,253,.86);backdrop-filter:saturate(180%) blur(18px);-webkit-backdrop-filter:saturate(180%) blur(18px);border-bottom:1px solid #e5e5ea}
.xnav .wrap{display:flex;gap:6px;overflow-x:auto;padding-top:10px;padding-bottom:10px;scrollbar-width:none}.xnav a{white-space:nowrap;color:#1d1d1f;text-decoration:none;font-size:15px;padding:6px 14px;border-radius:980px}.xnav a:hover{background:#ececf0}
.xsec-h{font-size:clamp(30px,4.6vw,52px);letter-spacing:-.02em;line-height:1.08;margin:0 0 10px;font-weight:800;color:#1d1d1f}
.xsec-p{font-size:clamp(17px,1.8vw,21px);color:#6e6e73;max-width:44ch;margin:0 0 28px}
.xg{background:#f5f5f7;padding:70px 0}
.xg-row{display:flex;gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 4px 18px;scrollbar-width:thin}
.xg-card{flex:0 0 min(320px,80vw);scroll-snap-align:start;background:#fff;border-radius:28px;padding:28px 26px 24px;text-decoration:none;color:#1d1d1f;display:flex;flex-direction:column;box-shadow:0 2px 14px rgba(0,0,0,.05);transition:transform .35s ease}
.xg-card:hover{transform:scale(1.015)}
.xg-k{font-size:13px;font-weight:700;color:#6e6e73;text-transform:uppercase;letter-spacing:.04em}.xg-card b{font-size:34px;letter-spacing:-.02em;margin:10px 0 2px;line-height:1.05}
.xg-t{font-size:19px;line-height:1.3;color:#1d1d1f;font-weight:600;min-height:50px}.xg-img{width:100%;height:240px;object-fit:contain;margin:16px 0 8px}.xg-more{color:var(--x-acc);font-weight:700;margin-top:auto}
.xs{background:#000;color:#f5f5f7;padding:80px 0;text-align:center}.xs .xsec-h{color:#f5f5f7}.xs .xsec-p{color:#a1a1a6;margin-left:auto;margin-right:auto}
.xs-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:18px;margin:10px 0 24px}
.xs-i{background:#141417;border-radius:24px;padding:28px 18px}.xs-n{font-size:clamp(56px,7vw,84px);font-weight:800;letter-spacing:-.03em;line-height:1;background:linear-gradient(180deg,#5ff7c4,#00a37a);-webkit-background-clip:text;background-clip:text;color:transparent}
.xs-n small{font-size:.42em;margin-left:4px}.xs-l{font-size:20px;font-weight:700;margin-top:10px}.xs-c{font-size:14px;color:#86868b}
.xs .xnote{font-size:13px;color:#86868b;max-width:60ch;margin:0 auto 22px}
.xl{background:#fff;padding:70px 0}.xl-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:22px}
.xl-card{background:#f5f5f7;border-radius:28px;overflow:hidden;display:flex;flex-direction:column}.xl-img{width:100%;height:220px;object-fit:contain;background:#fff;padding:18px;box-sizing:border-box}
.xl-card .xa{height:220px;display:flex;align-items:center;justify-content:center;background:#fff}.xl-card .xa svg{max-height:200px}
.xl-b{padding:20px 22px 24px;display:flex;flex-direction:column;flex:1}.xl-r{font-size:12px;font-weight:700;color:#bf4800;text-transform:uppercase;letter-spacing:.05em}
.xl-b h3{margin:6px 0 2px;font-size:22px;color:#1d1d1f}.xl-big{font-size:40px;font-weight:800;letter-spacing:-.02em;color:#1d1d1f;line-height:1.1}
.xl-b p{color:#6e6e73;font-size:16px;margin:8px 0 12px;flex:1}.xl-p{font-weight:700;color:#1d1d1f;margin-bottom:14px}.xl-cta{display:flex;gap:16px;align-items:center;flex-wrap:wrap}
.xc{background:#f5f5f7;padding:70px 0}.xc-g{display:grid;grid-template-columns:1fr 1fr;gap:22px}@media(max-width:700px){.xc-g{grid-template-columns:1fr}}
.xc-col{background:#fff;border-radius:28px;padding:28px;text-align:center}.xc-img{height:200px;width:100%;object-fit:contain}.xc-col h3{font-size:26px;margin:12px 0 4px}.xc-t{color:#6e6e73;min-height:48px}
.xc-col ul{list-style:none;padding:0;margin:14px 0;text-align:left}.xc-col li{display:flex;justify-content:space-between;gap:10px;padding:10px 0;border-top:1px solid #e5e5ea}.xc-col li span{color:#6e6e73}.xc-p{font-size:22px;font-weight:800;margin:6px 0 14px}
.xsc{background:#fff;padding:70px 0}.xsc-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:22px}
.xsc a{border-radius:28px;padding:30px 26px;min-height:230px;color:#fff;text-decoration:none;display:flex;flex-direction:column;justify-content:flex-end;position:relative;overflow:hidden}
.xsc a b{font-size:26px;line-height:1.15;letter-spacing:-.01em}.xsc a span{opacity:.85;margin-top:6px}.xsc a i{position:absolute;top:22px;right:24px;font-style:normal;font-size:46px}
.xr{opacity:0;transform:translateY(28px);transition:opacity .8s ease,transform .8s ease}.xr.on{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.xr{opacity:1;transform:none;transition:none}}
</style>
<section class="xh"><div class="wrap"><p class="xey">Stații de alimentare portabile 2026</p>
<h1>Se ia curentul. Casa ta nu observă.</h1>
<p class="xsub">Routerul, frigiderul și centrala merg mai departe. Alege stația potrivită în două minute.</p>
<div class="xctas"><a class="xbtn" href="#gama">Vezi stațiile</a><a class="xbtn ghost" href="/calculator-autonomie.html">Calculează autonomia</a></div></div>
""" + _HERO_SVG + """</section>
<nav class="xnav" aria-label="Pe această pagină"><div class="wrap"><a href="#galerie">Pe scurt</a><a href="#cat-tine">Cât ține</a><a href="#gama">Toate stațiile</a><a href="#fata-in-fata">Față în față</a><a href="#situatii">Situații</a><a href="#modele">Detalii și comparator</a><a href="/ghiduri.html">Ghiduri</a></div></nav>
<section class="xg" id="galerie"><div class="wrap"><h2 class="xsec-h xr">Pe scurt.</h2><p class="xsec-p xr">De la o stație mică pentru router la 3 kWh pentru toată casa. Glisează.</p>
<div class="xg-row">""" + _gal + """</div></div></section>
<section class="xs" id="cat-tine"><div class="wrap"><h2 class="xsec-h xr">Cât ține o stație de 1 kWh?</h2><p class="xsec-p xr">Mai mult decât crezi. Cifre estimate pentru un singur aparat pornit.</p>
<div class="xs-g xr">""" + _stats + """</div>
<p class="xnote">Estimare: 1.024 Wh × 85% eficiență ≈ 870 Wh utili, împărțiți la consumul mediu al aparatului. Consumul real diferă de la un aparat la altul; pune cifrele tale în calculator.</p>
<a class="xbtn" href="/calculator-autonomie.html">Calculează pentru casa ta</a></div></section>
<section class="xl" id="gama"><div class="wrap"><h2 class="xsec-h xr">Toate stațiile.</h2><p class="xsec-p xr">Șapte modele analizate, cu prețuri din magazinele din România.</p>
<div class="xl-g">""" + _line + """</div></div></section>
<section class="xc" id="fata-in-fata"><div class="wrap"><h2 class="xsec-h xr">Mică sau mare?</h2><p class="xsec-p xr">Cea mai ieftină și cea mai căutată pentru pene lungi, față în față.</p>
<div class="xc-g xr">""" + _cmp_html + """</div></div></section>
<section class="xsc" id="situatii"><div class="wrap"><h2 class="xsec-h xr">Pentru fiecare situație.</h2><p class="xsec-p xr">Ghidurile care răspund la întrebările reale.</p><div class="xsc-g xr">
<a href="/pana-de-curent-iarna.html" style="background:linear-gradient(160deg,#1f3a5f,#0b1622)"><i>❄️</i><b>Pană de curent iarna</b><span>Ce ții pornit și cât îți trebuie.</span></a>
<a href="/statie-portabila-centrala-termica.html" style="background:linear-gradient(160deg,#7a2e14,#2b0f06)"><i>🔥</i><b>Stație pentru centrala termică</b><span>Centrala pe gaz merge și fără rețea.</span></a>
<a href="/panouri-fotovoltaice-balcon-2026.html" style="background:linear-gradient(160deg,#0f6b4f,#04261b)"><i>☀️</i><b>Panouri de balcon 2026</b><span>Ce e legal și cât scade factura.</span></a>
<a href="/cum-alegi-statie-portabila.html" style="background:linear-gradient(160deg,#3d3d45,#121216)"><i>🔋</i><b>Cum alegi stația</b><span>Wh, W, LiFePO4, explicate simplu.</span></a>
</div></div></section>
<script>(function(){var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target);
e.target.querySelectorAll&&e.target.querySelectorAll('[data-to]').forEach(function(n){var to=+n.getAttribute('data-to'),t0=null;function st(t){t0=t0||t;var k=Math.min(1,(t-t0)/1200);n.textContent=Math.round(to*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(st)}requestAnimationFrame(st)})}})},{threshold:.2}):null;
document.querySelectorAll('.xr').forEach(function(el){if(io)io.observe(el);else{el.classList.add('on');el.querySelectorAll('[data-to]').forEach(function(n){n.textContent=n.getAttribute('data-to')})}})})();</script>"""

_s_home.SITE['home_top'] = _HOME_TOP


# --- 4 dic 2026 (2): portada escaparate generată de build.py, doar 3 stații (cele cu link de afiliere)
_s_home.SITE.pop('home_top', None)
_s_home.SITE['showcase'] = {
    'acc': '#00a37a', 'glow': '#3ff2b0', 'hero_bg': '#1b2633',
    'eyebrow': 'Stații de alimentare portabile 2026', 'h1': 'Se ia curentul. Casa ta nu observă.',
    'sub': 'Routerul, frigiderul și centrala merg mai departe. Trei stații, alese pentru trei situații.',
    'cta1': ('Vezi cele 3 stații', '#gama'), 'cta2': ('Calculează autonomia', '/calculator-autonomie.html'),
    'svg': _HERO_SVG,
    'css': """.xh-win{fill:#ffd36b;animation:xwin 9s infinite}.xh-lamp{opacity:0;animation:xlamp 9s infinite}.xh-glow{opacity:0;animation:xon 9s infinite}
.xh-bar{transform-origin:17px 0;animation:xbar 9s infinite}.xh-wire{fill:none;stroke:#3ff2b0;stroke-width:3;stroke-dasharray:8 10;opacity:0;animation:xwire 9s infinite,xdash 1s linear infinite}
.xh-led{fill:#3a4656;animation:xled 9s infinite}.xh-cap1,.xh-cap2{font:600 18px Inter,system-ui,sans-serif;fill:#a1a1a6}.xh-cap1{animation:xc1 9s infinite}.xh-cap2{fill:#3ff2b0;opacity:0;animation:xon 9s infinite}
.xh-stars{opacity:0;animation:xstars 9s infinite}
@keyframes xwin{0%,18%{fill:#ffd36b}22%,100%{fill:#121820}}@keyframes xstars{0%,18%{opacity:0}26%,100%{opacity:.8}}
@keyframes xon{0%,34%{opacity:0}42%,92%{opacity:1}100%{opacity:0}}@keyframes xwire{0%,36%{opacity:0}44%,92%{opacity:1}100%{opacity:0}}
@keyframes xlamp{0%,46%{opacity:0}52%,92%{opacity:.55}100%{opacity:0}}@keyframes xled{0%,48%{fill:#3a4656}52%,92%{fill:#3ff2b0}100%{fill:#3a4656}}
@keyframes xbar{0%,40%{transform:scaleX(1)}92%{transform:scaleX(.72)}100%{transform:scaleX(1)}}@keyframes xdash{to{stroke-dashoffset:-18}}
@keyframes xc1{0%,14%{opacity:0}22%,30%{opacity:1}38%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){.xh-win{fill:#121820}.xh-lamp{opacity:.55}.xh-glow,.xh-wire,.xh-cap2{opacity:1}}""",
    'nav': [('#galerie', 'Pe scurt'), ('#cifre', 'Cât ține'), ('#gama', 'Cele 3 stații'), ('#fata-in-fata', 'Față în față'), ('#situatii', 'Situații'), ('#compara', 'Comparator'), ('/ghiduri.html', 'Ghiduri')],
    'gallery_h': 'Pe scurt.', 'gallery_p': '1, 2 sau 3 kWh. Alege după cât de lungă e pana pe care vrei s-o acoperi.',
    'gallery': [('bluetti-premium-100-v2', '1 kWh.', 'Centrala, routerul și frigiderul, ore întregi.'),
                ('ecoflow-delta-3-max', '2 kWh.', 'O noapte întreagă fără curent, fără griji.'),
                ('anker-solix-f3000', '3 kWh.', 'Alimentează aproape orice din casă.')],
    'stats_h': 'Cât ține o stație de 1 kWh?', 'stats_p': 'Mai mult decât crezi. Cifre estimate pentru un singur aparat pornit.',
    'stats': [('87', 'h', 'router Wi-Fi', '10 W'), ('17', 'h', 'frigider', '~50 W în medie'), ('9', 'h', 'pompa centralei', '~100 W'), ('14', 'h', 'laptop', '60 W')],
    'stats_note': 'Estimare: 1.024 Wh × 85% eficiență ≈ 870 Wh utili, împărțiți la consumul mediu al aparatului. Consumul real diferă de la un aparat la altul; pune cifrele tale în calculator.',
    'stats_cta': ('Calculează pentru casa ta', '/calculator-autonomie.html'),
    'line_h': 'Cele 3 stații.', 'line_p': 'Am păstrat doar ce merită: câte una pentru fiecare clasă de capacitate.',
    'line': [('bluetti-premium-100-v2', '1.024 Wh'), ('ecoflow-delta-3-max', '2.048 Wh'), ('anker-solix-f3000', '3.072 Wh')],
    'cmp_h': '1 kWh sau 2 kWh?', 'cmp_p': 'Diferența de preț e mare. Uite ce primești pentru ea.',
    'cmp': [('bluetti-premium-100-v2', [('Capacitate', '1.024 Wh'), ('Putere', '2.000 W'), ('Frigider ~50 W', '~17 h'), ('Centrală ~100 W', '~9 h'), ('Chimie', 'LiFePO4')]),
            ('ecoflow-delta-3-max', [('Capacitate', '2.048 Wh'), ('Putere', '2.400 W'), ('Frigider ~50 W', '~35 h'), ('Centrală ~100 W', '~17 h'), ('Pentru', 'pene lungi')])],
    'sit_h': 'Pentru fiecare situație.', 'sit_p': 'Ghidurile care răspund la întrebările reale.',
    'sit': [('/pana-de-curent-iarna.html', '❄️', 'Pană de curent iarna', 'Ce ții pornit și cât îți trebuie.', '#1f3a5f', '#0b1622'),
            ('/statie-portabila-centrala-termica.html', '🔥', 'Stație pentru centrala termică', 'Centrala pe gaz merge și fără rețea.', '#7a2e14', '#2b0f06'),
            ('/panouri-fotovoltaice-balcon-2026.html', '☀️', 'Panouri de balcon 2026', 'Ce e legal și cât scade factura.', '#0f6b4f', '#04261b'),
            ('/cum-alegi-statie-portabila.html', '🔋', 'Cum alegi stația', 'Wh, W, LiFePO4, explicate simplu.', '#3d3d45', '#121216')],
}

# --- 17 dic 2026: enfoque de nicho: stație portabilă pentru pană de curent acasă
import site_energiemobila as _s_n, site_energiemobila_p as _p_n
_p_n.CFG['title'] = 'Stație portabilă pentru pană de curent: centrală, frigider'
_p_n.CFG['desc'] = ('Ce stație portabilă îți trebuie pentru pană de curent acasă: cât ține centrala termică, frigiderul și routerul, '
                    'cele 3 modele care merită în 2026 și calculator de autonomie.')
_p_n.CFG['h1'] = 'Stație portabilă pentru pană de curent: ce alegi și cât ține'
_s_n.SITE['showcase']['eyebrow'] = 'Stații portabile pentru pană de curent'
_s_n.SITE['showcase']['h1'] = 'Pană de curent? Casa ta nu observă.'
_s_n.SITE['showcase']['sub'] = 'Centrala, frigiderul și routerul merg mai departe. Trei stații portabile, alese pentru casă, nu pentru camping.'
