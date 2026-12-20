# Tweede adversariële review van PR #159

**Datum:** 5 december 2026  
**Repository:** [Evolution-by-Emergence](https://github.com/albertjanvanhoek/Evolution-by-Emergence)  
**PR:** [#159 — Chapter 14: primes, reciprocity and the Riemann hypothesis](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/159)  
**Beoordeelde versie:** e794478e2a0f4b7f652a767cdaaadd97a63da572  
**Vorige beoordeelde versie:** 0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7  
**Advies:** gerichte correcties vóór samenvoegen. De oorspronkelijke centrale bezwaren zijn inhoudelijk aangepakt.

Dit is een herbeoordeling van het gewijzigde hoofdstuk, de reactie op de eerste review en het controlescript. Het is geen nieuwe beoordeling van de gehele EbE-theorie of van het aangekondigde Riemann-bewijs.

De herziening is wezenlijk beter. Wederkerigheid, symmetrie, overeenstemming en juistheid worden nu uit elkaar gehouden. De belangrijkste tegenvoorbeelden staan in het hoofdstuk. De experimentele voorstellen meten ook nauwkeurigheid en correctie. Ik vind in de beoordeelde wijzigingen geen resterend probleem van de zwaarte van de oorspronkelijke P1-bevindingen.

Zeven van de tien eerdere bevindingen kan ik afsluiten. Bij R1, R5 en R8 blijven gerichte punten over. Hieronder staan vier P2-correcties: R8 heeft zowel een probleem met de toeschrijving van de voorspelling als met de wiskundige formulering. P2 betekent hier: inhoudelijk corrigeren vóór publicatie; P3: kleinere precisie- of documentatieverbetering.

**Wat is opgelost?**

| Eerdere bevinding | Status | Beoordeling |
| --- | --- | --- |
| R1 — wederkerigheid plus een rem garandeert stabiliteit | Grotendeels opgelost | De kwantitatieve voorwaarde is toegevoegd. Het soort stabiliteit en de reikwijdte van linearisatie moeten explicieter. Zie H2. |
| R2 — tweerichtingsverkeer, symmetrie en niet-oscilleren verwisseld | Opgelost | De vier matrices zijn onderscheiden; ongelijke gewichten, discrete oscillatie en gerichte consensus zijn behandeld. |
| R3 — overeenstemming als maat voor leren/juistheid | Opgelost | Onafhankelijke doelen, nauwkeurigheid en herstel na misleidende informatie zijn opgenomen. |
| R4 — stabiliteit en efficiëntie automatisch behouden bij schaalvergroting | Opgelost | Het producttegenvoorbeeld, de rol van meeschalende demping en de beperkte constructieresultaten staan er nu. |
| R5 — priemgetaleffect verward met grootte en coprimaliteit | Grotendeels opgelost | De theorie is gecorrigeerd; één zin in het experimentele criterium introduceert de verwarring opnieuw. Zie H3. |
| R6 — te algemene Ramanujan-garanties | Opgelost | Proces, bipartiete periodiciteit, asymptotisch karakter en faalmodel zijn begrensd. |
| R7 — universaliteit afgeleid uit wederkerigheid | Opgelost | De algemene causale claim is vervangen door specifieke statistische overeenkomsten. |
| R8 — voorspelling over het bewijs kan niet mislukken | Deels opgelost | Er is een toetsbaar voorstel, maar dat is sterker dan de oorspronkelijke auteursverwachting en technisch nog onvolledig. Zie H1 en H4. |
| R9 — verouderde beschrijving van bewijs en uitleg | Opgelost | De gewijzigde tekst maakt het vereiste onderscheid tussen aankondiging, machinecontroles en onvolledige menselijke uitleg. |
| R10 — epidemische drempel zonder parameters/modelvoorwaarden | Opgelost | Infectie- en herstelparameters en het benaderingskarakter zijn opgenomen. |

“Opgelost” betekent dat het specifieke bezwaar uit de eerste review afdoende is verwerkt. Het betekent niet dat alle hypotheses in die paragraaf empirisch zijn bevestigd.

**H1 — P2: behandel het Hilbert–Pólya-voorstel als een aparte, sterkere hypothese**

Locatie: [Chapter_14.tex, regels 176–182](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e794478e2a0f4b7f652a767cdaaadd97a63da572/Chapters/Chapter_14.tex#L176), herhaald bij [regel 244](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e794478e2a0f4b7f652a767cdaaadd97a63da572/Chapters/Chapter_14.tex#L244).

De tekst presenteert onder “the author's prediction” nu een specifieke verwachting: een onafhankelijk geconstrueerde zelfadjoint operator met een essentiële nulpuntenkoppeling moet onderdeel van het bewijs zijn. Vervolgens staat er dat de huidige uitleg richting weerlegging wijst. Tegelijk vermeldt de tekst terecht dat de oorspronkelijke intuïtie breder was en dat de auteur dit aangescherpte criterium nog niet heeft onderschreven.

Die erkenning is goed, maar lost de gevolgtrekking niet op. De bredere verwachting dat bepaalde mathematische structuren doorslaggevend zijn, impliceert niet dat juist een Hilbert–Pólya-route nodig is. Het ontbreken van die route kan de sterkere hypothese tegenspreken zonder de bredere verwachting te weerleggen.

Ook de gevolgtrekking uit “prime-sum estimate” is te snel. Rubinsteins openingsschema bevat zowel een reductie tot een priemsomschatting als Gram-determinanten en theta-lifts. Een analytische reductie en structurele hulpmiddelen kunnen dus samen voorkomen. Dit bevestigt de brede verwachting evenmin; daarvoor blijft een onderscheidend criterium nodig. Het openingsschema alleen bewijst ook niet dat nergens een bepaalde operator voorkomt. [S1]

**Correctie van mijn eigen eerdere advies:** ik stelde die strengere operatorroute voor als mogelijke operationalisering. Ik had nadrukkelijker moeten zeggen dat dit een aanvullende hypothese is, geen equivalente vertaling van jouw oorspronkelijke intuïtie. Het opvolgen van mijn voorstel maakt die toeschrijving nog niet gerechtvaardigd.

**Voorgestelde wijziging:** label dit als een door de reviewer voorgestelde, sterkere hypothese. Beschrijf de stand als “niet aangetoond in de geraadpleegde gedeeltelijke uitleg”. Als een volledige geaccepteerde uitleg de gespecificeerde route niet gebruikt, is deze specifieke routevoorspelling weerlegd. Laat het oordeel over de bredere auteursverwachting open totdat die zelfstandig is geoperationaliseerd.

De huidige passage hoeft dus niet terug naar een onweerlegbaar criterium. Zij moet de twee verschillende claims uit elkaar houden.

**H2 — P2: de nieuwe stabiliteitsvoorwaarde is juist voor lineaire asymptotische stabiliteit**

Locatie: [Chapter_14.tex, regel 96](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e794478e2a0f4b7f652a767cdaaadd97a63da572/Chapters/Chapter_14.tex#L96), in samenhang met de definitie van J als lokale Jacobiaan op [regel 54](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e794478e2a0f4b7f652a767cdaaadd97a63da572/Chapters/Chapter_14.tex#L54).

Voor het lineaire systeem

\[
\dot x=(A-D)x,\qquad A=A^\top
\]

is de oorsprong asymptotisch, en zelfs exponentieel, stabiel precies als \(D-A\) positief definiet is. De nieuwe kwantitatieve kern is dus correct.

Het ongekwalificeerde “the equilibrium is stable exactly when” is echter te sterk. Het hoofdstuk definieert J bovendien als Jacobiaan van een mogelijk niet-lineair model.

Een klein grensgeval:

\[
J=\begin{pmatrix}-1&1\\1&-1\end{pmatrix}.
\]

De eigenwaarden zijn \(-2\) en \(0\). Het lineaire systeem is Lyapunov-stabiel: kleine verstoringen groeien niet. Langs de consensusrichting blijft een verstoring bestaan. Het evenwicht is niet asymptotisch stabiel, terwijl \(D-A\) slechts positief semidefiniet is.

Voor een niet-lineair systeem geeft een nul-eigenwaarde geen beslissend antwoord. Zelfs met dezelfde positieve demping en koppeling als hierboven is

\[
\dot x=Jx-(x_1^3,x_2^3)
\]

asymptotisch stabiel bij de oorsprong, want voor \(V=\frac12(x_1^2+x_2^2)\) geldt

\[
\dot V=-(x_1-x_2)^2-x_1^4-x_2^4<0
\]

buiten de oorsprong. De Jacobiaan heeft nog steeds een nul-eigenwaarde. Het eenvoudige scalaire voorbeeld \(\dot x=-x^3\) illustreert hetzelfde; met omgekeerd teken is het evenwicht instabiel ondanks dezelfde Jacobiaan nul. [S2]

**Voorgestelde vervanging:**

> For the linear system \(\dot x=(A-D)x\), with A real symmetric, the origin is asymptotically stable exactly when D−A is positive definite. When A−D is the Jacobian of a continuously differentiable nonlinear system, this condition is sufficient for local asymptotic stability; a zero eigenvalue requires further analysis.

Dit verduidelijkt de reikwijdte zonder de belangrijke correctie over de vereiste sterkte van de rem terug te draaien.

**H3 — P2: “dezelfde coprieme stap” corrigeert niet voor groepsgrootte**

Locatie: [Chapter_14.tex, regel 224](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e794478e2a0f4b7f652a767cdaaadd97a63da572/Chapters/Chapter_14.tex#L224).

De paragraaf zegt terecht dat bij coprieme stappen de grootte ertoe doet, maar het priem-zijn geen extra topologie oplevert. De laatste zin noemt betere prestaties van priemringen met dezelfde coprieme stap vervolgens onverklaard door de theorie. Dat klopt zonder correctie voor groepsgrootte niet.

Neem steeds stap \(k=1\). Onder de reeds beschreven dynamiek \(\dot x=-Lx\), met eenheidsgewichten, is de spectrale kloof van een cyclus:

\[
\lambda_2(C_n)=2-2\cos(2\pi/n).
\]

| Groepsgrootte | Type | Stap | Spectrale kloof |
| --- | --- | --- | --- |
| 11 | Priem | 1 | 0,3174929343 |
| 12 | Samengesteld | 1 | 0,2679491924 |
| 13 | Priem | 1 | 0,2290879487 |

De priemring van 11 bereikt dus sneller consensus dan de samengestelde ring van 12. Dat is precies wat de theorie voorspelt door het grootteverschil. De priemring van 13 is juist langzamer. Alle drie hebben dezelfde coprieme stap.

Ook wanneer het totale randgewicht gelijk wordt gemaakt door ieder randgewicht door n te delen, blijft deze rangorde bestaan. Een gelijk communicatiebudget verwijdert het grootte-effect dus niet automatisch.

**Voorgestelde wijziging:** vergelijk de uitkomst met een vooraf gespecificeerde verwachting voor iedere grootte, het gekozen protocol, de budgetnormalisatie en het ruismodel. Alleen een extra voordeel boven die verwachting is kandidaat voor een onverklaard effect. Voor het wiskundige fragmentatieresultaat kunnen de waargenomen fracties verbonden grafen direct worden vergeleken met \(\varphi(n)/(n-1)\), bij een uniform getrokken niet-nulstap.

Er hoeft geen nieuwe simulatiestudie te worden uitgevoerd om deze zin te corrigeren. Wel moet het experimentele criterium voorkomen dat een verwacht grootte-effect als ontdekking wordt geïnterpreteerd.

**H4 — P2: maak de volledige nulpuntenkoppeling expliciet**

Locatie: [Chapter_14.tex, regel 160](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e794478e2a0f4b7f652a767cdaaadd97a63da572/Chapters/Chapter_14.tex#L160) en [regel 178](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e794478e2a0f4b7f652a767cdaaadd97a63da572/Chapters/Chapter_14.tex#L178).

Regel 160 zegt letterlijk dat de eigenwaarden van een zelfadjoint operator de zeta-nulpunten zouden zijn. Die nulpunten zijn complex; eigenwaarden van een zelfadjoint operator zijn reëel. De bedoelde Hilbert–Pólya-koppeling betreft getransformeerde nulpunten.

Regel 178 vraagt alleen correspondentie met de ordinaten, dus de imaginaire delen. Ook dat is onvoldoende om de kritieke-lijn-eigenschap uit zelfadjointheid af te leiden: het imaginaire deel van ieder complex getal is per definitie een reëel getal, ongeacht zijn reële deel.

Een logisch tegenvoorbeeld, nadrukkelijk geen bewering over echte zeta-nulpunten:

\[
f(s)=((s-\tfrac14)^2+1)((s-\tfrac34)^2+1).
\]

Dit heeft nulpunten \(\tfrac14\pm i,\tfrac34\pm i\), allemaal buiten de lijn \(\Re s=\tfrac12\), en voldoet aan \(f(1-s)=f(s)\). Hun ordinaten zijn precies de eigenwaarden van de zelfadjoint matrix \(\operatorname{diag}(1,-1,1,-1)\). Overeenkomst van ordinaten, zelfs inclusief multipliciteiten en een reflectiesymmetrie, dwingt dus geen kritieke lijn af.

Als de bedoeling een Hilbert–Pólya-route is, moet de brug voor **alle niet-triviale nulpunten** de volledige relatie vastleggen:

\[
\rho=\tfrac12+i\lambda,\qquad \lambda\in\operatorname{spec}(H).
\]

Equivalent: de getransformeerde parameters \(-i(\rho-\tfrac12)\) moeten via een bewezen volledige correspondentie het relevante spectrum vormen. Zelfadjointheid maakt die parameters vervolgens reëel. Een constructie die alleen de reeds op de kritieke lijn gevonden nulpunten terugvindt, volstaat niet. De primaire formulering van Endres en Steiner maakt deze transformatie expliciet, met de omgekeerde tekenconventie. [S3]

**Ook dit raakt mijn eerdere review:** daarin gebruikte ik “ordinates” als te korte formulering voor de voorgestelde operatorhypothese. Die suggestie moet eveneens worden gecorrigeerd.

Als de bedoeling slechts een essentiële operator met een ordinatencorrespondentie is, kan dat op zichzelf een andere routevoorspelling zijn. Presenteer die dan niet als de gebruikelijke Hilbert–Pólya-verklaring van waarom alle nulpunten op de kritieke lijn liggen.

**Twee kleinere punten**

- **P3 — een circulant hoeft geen enkelvoudige stapring te zijn.** Bij [regel 32](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e794478e2a0f4b7f652a767cdaaadd97a63da572/Chapters/Chapter_14.tex#L32) is Turners resultaat goed weergegeven, maar “of the kind above” is te nauw. Een circulant mag een verzameling stappen gebruiken. \(K_5\) is vertex-transitief, heeft een priem aantal knopen en is een circulant, maar is geen cyclus \(C_5\): de graden zijn respectievelijk vier en twee. Schrijf: “a cyclic graph defined by a fixed set of steps, possibly more than one”. Leightons eigen bewijs en definitie bevestigen dit. [S4]

- **P3 — de auditbeschrijving overschat de dekking van het script.** [RESPONSE.md, regel 5](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e794478e2a0f4b7f652a767cdaaadd97a63da572/verification/audits/2026-12-05-chapter-14/RESPONSE.md#L5) zegt dat ieder tegenvoorbeeld in R1, R2, R4, R5, R6 en R8 met het script is nagerekend. [Het script](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e794478e2a0f4b7f652a767cdaaadd97a63da572/verification/audits/2026-12-05-chapter-14/check_counterexamples.py#L7) berekent veel daarvan, maar bijvoorbeeld niet de swap-trajecten, de convergentie van de gerichte driecyclus of de randverwijdering bij \(K_{3,3}\). Het print resultaten en booleans zonder ze als assertions af te dwingen. Dat is bruikbaar als rekenhulp; het is geen automatische regressiecontrole van alle genoemde beweringen. Beperk de dekkingsclaim tot de werkelijk uitgevoerde berekeningen, of voeg de ontbrekende controles toe als volledige automatische dekking beoogd is.

**Validatie en grenzen van deze review**

De PR stond bij de laatste controle nog op dezelfde hierboven genoemde commit. Alle tien teruggegeven GitHub-checks waren succesvol. Die bestaande checks controleren onder meer de Lean-ontwikkelingen en repositoryconsistentie. Ze bewijzen niet de nieuwe inhoudelijke claims in dit hoofdstuk; er is geen nieuwe workflow toegevoegd die het controlescript uitvoert.

Een onafhankelijk Python/NumPy-script bij deze review controleerde de matrix met een nul-eigenwaarde, de cycluskloven voor 11, 12 en 13 knopen, het ordinaten-tegenvoorbeeld en het graadverschil tussen \(K_5\) en \(C_5\). Alle ingebouwde assertions slaagden. De niet-lineaire stabiliteitsargumenten hierboven zijn analytisch; eindige numerieke trajecten worden niet als bewijs van asymptotische stabiliteit gebruikt.

Het ongewijzigde repositoryscript kon in deze omgeving niet worden uitgevoerd doordat NetworkX ontbreekt. Dit is een lokale afhankelijkheidsbeperking, geen vastgestelde fout in het script. Een onafhankelijke hoofdstukcompilatie met de bestaande preambule liep vast voordat het hoofdstuk werd verwerkt: de lokale TeX-installatie mist de benodigde format-/cachebestanden. Ik bevestig daarom niet zelfstandig de compilatieclaim van de PR. De PR meldt zelf een geslaagde afzonderlijke hoofdstukcompilatie en een reeds bestaand probleem bij compilatie van het gehele boek.

De broncontrole voor deze ronde richtte zich op de hier betwiste formuleringen. Zij is geen volledige literatuuraudit, geen heruitvoering van alle Lean-checks en geen inhoudelijke verificatie van het aangekondigde Riemann-bewijs.

**Geraadpleegde primaire bronnen voor deze ronde**

- **S1.** Michael O. Rubinstein, [An outline of the shortened proof of the Riemann hypothesis](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf), versie 1.5.7, 29 november 2026. Abstract en openingsschema gelezen voor de samenhang tussen priemsomschatting, Gram-determinanten en theta-lifts. Geen volledige controle van het bewijs geclaimd.
- **S2.** Stephen Boyd, Stanford EE263, [Lecture 10 transcript](https://see.stanford.edu/materials/lsoeldsee263/transcripts/IntroToLinearDynamicalSystems-Lecture10.html). De passage over \(\dot x=-x^3\), \(\dot x=x^3\) en hun identieke linearisatie bij nul gelezen.
- **S3.** Sebastian Endres en Frank Steiner, [The Berry–Keating operator …](https://www.uni-ulm.de/fileadmin/website_uni_ulm/nawi.inst.260/paper/09/tp09-7.pdf), introductie, pagina 2. De expliciete transformatie tussen complexe nulpunten en de spectrale parameters gecontroleerd.
- **S4.** F. T. Leighton, [Circulants and the Characterization of Vertex-Transitive Graphs](https://doi.org/10.6028/jres.088.020), Journal of Research of the National Bureau of Standards 88 (1983), §3, definitie en Theorem 4. Dit artikel bevat een eigen bewijs van Turners resultaat. Het oorspronkelijke artikel uit 1967 is hiermee niet alsnog volledig geaudit.

De herziening maakt van de oorspronkelijke te sterke synthese een beter begrensd hoofdstuk. De resterende correcties vragen vooral om precieze formuleringen en een eerlijk onderscheid tussen de oorspronkelijke intuïtie en het aanvullende toetsvoorstel van de reviewer.

