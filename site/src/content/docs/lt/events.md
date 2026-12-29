---
title: "Įvykio pridėjimas"
description: "Įvykių rūšys, jų laukai ir datos pagal taisyklę arba intervalą."
---

Skiltyje **Nustatymai → Prietaisai ir paslaugos** spustelėkite integracijos plytelę **„Annuals“**, kad atidarytumėte esamų įrašų sąrašą, tada **Pridėti įrašą** – po vieną kartą kiekvienam įvykiui. (**Pridėti integraciją** renkamasi tik vieną kartą, per [sąranką](../setup/); visi vėlesni įvykiai pridedami plytelėje „Annuals“.)

Pirmajame ekrane klausiama, **kokios rūšies tai įvykis**, nes nuo atsakymo priklauso, ko turi klausti tolesnė forma:

| | Rūšis | Apima |
|---|---|---|
| 🎂 | **Metinė data kam nors** | Gimtadienis, Sukaktis, Vardadienis, Vestuvių sukaktis, Atminimas, Gyvūno gimtadienis, Darbo sukaktis |
| ⏳ | **Vienkartinis įvykis** | Vienkartinis įvykis – viena data, automatiškai ištrinama, kai praeina, nebent ją paliekate |
| 🗓️ | **Pasirinktinis įvykis** | Pasirinktinis – jūsų pačių kasmetinė data, konkrečią dieną arba pagal [taisyklę](#datos-pagal-taisyklę-o-ne-dieną) |

Kiekviena rūšis toliau gauna formą tik su savo laukais, o ne vieną formą su visais laukais ir užrašais, kuriems tipams jie netaikomi. Vėliau redaguojant įvykį šis ekranas praleidžiamas: įvykio rūšis jau pasirinkta, todėl **Konfigūruoti** iš karto atidaro jo formą.

![Pirmasis ekranas pridedant įvykį, siūlantis metinę datą kam nors, vienkartinį įvykį arba pasirinktinį įvykį](../../../assets/docs/annuals-add-event.png)

| Laukas | Aprašymas |
|---|---|
| **Vardas** | Kieno tai įvykis (pvz., „Anna“). Tampa įrašo pavadinimu ir subjekto pavadinimu (kartu su pavarde, jei ji nurodyta). |
| **Pavardė** | Neprivaloma, šventėms nesiūloma. Leidžia laikyti vardą ir pavardę atskirai – pvz., kompaktiškoje kortelėje naudoti tik vardą, o kitur visą vardą. Pateikiama kaip jutiklio atributai `last_name` ir `full_name` (vardas + pavardė arba tik vardas, jei pavardė nenurodyta), kaip vietos žymekliai `{last_name}`/`{full_name}` ir kaip atskiri stulpelių tipai [Annuals prietaisų skydelio kortelėje](../card/). |
| **Asmuo** | Neprivaloma, tik septyniems metiniams tipams. Home Assistant asmuo, kurio nuotrauka žymi šį įvykį: jutiklis ją turi kaip savo `entity_picture`, [prietaisų skydelio kortelė](../card/) piešia ją vietoj piktogramos, o [priminimų brėžinys](../blueprint/) prideda prie tiesioginio pranešimo. Pakeitus asmens nuotrauką, ji pasikeičia ir čia. |
| **Įvykio tipas** | Šios rūšies tipai – kiekvienas turi atitinkamą piktogramą ir savo bendrą kalendorių. Vienkartinis ir Pasirinktinis apima tik po vieną tipą, todėl jų išskleidžiamasis sąrašas tik nurodo tipą, o ne siūlo rinktis. Dėl tos pačios priežasties įvykio negalima perkelti iš vienos rūšies į kitą; ištrinkite jį ir pridėkite iš naujo. |
| **Diena** / **Mėnuo** | Pasikartojanti data. Tyčia atskiri laukai vietoj datos parinkiklio – juo tektų spustelėti atgal mėnuo po mėnesio iki tokių gimimo metų kaip 1970. Įvykiui **Pasirinktinis** vietoj dienos galima nurodyti taisyklę – *pirmasis rugsėjo sekmadienis* – žr. žemiau [Datos pagal taisyklę, o ne dieną](#datos-pagal-taisyklę-o-ne-dieną). |
| **Metai** | Įrašykite juos tiesiogiai (kelis klavišus vietoj parinkiklio). Metiniam ar pasirinktiniam įvykiui neprivaloma – jei metų nežinote, palikite tuščius, ir atributas `occurrence_number` bus paslėptas, nes be pradinių metų jo apskaičiuoti negalima. **Vienkartiniam įvykiui** privaloma: tai viena tiksli data, kurios metai negali būti nežinomi. |
| **Pabaigos data** | **Tik vienkartiniams įvykiams**, neprivaloma – žr. [Įvykiai, trunkantys kelias dienas](../one-time/#įvykiai-trunkantys-kelias-dienas). |
| **Laikas** / **Pabaigos laikas** | **Tik vienkartiniams įvykiams**, neprivaloma – žr. [Paros laikas](../one-time/#paros-laikas). |
| **Palikti po datos** / **Kiek dienų palikti** | **Tik vienkartiniams įvykiams**, neprivaloma – žr. [Įvykio palikimas po datos](../one-time/#įvykio-palikimas-po-datos). |
| **Kartojasi** / **...mėnesio savaitės dieną** | **Tik pasirinktiniams įvykiams**, neprivaloma, abu kartu – žr. [Datos pagal taisyklę, o ne dieną](#datos-pagal-taisyklę-o-ne-dieną). |
| **Kartojasi kas** / **...mėnesius arba metus** | **Tik pasirinktiniams įvykiams**, neprivaloma, abu kartu – žr. [Datos, kurios kartojasi kas kelis mėnesius ar metus](#datos-kurios-kartojasi-kas-kelis-mėnesius-ar-metus). |
| **Piktograma** | Neprivaloma. Pačios Home Assistant piktogramų parinkiklis. Palikite tuščią, kad būtų naudojama numatytoji tipo piktograma. |
| **VIP** | Neprivaloma, pagal numatytuosius nustatymus išjungta. Pažymi būtent šį įvykį kaip VIP – nepriklausomai nuo tipo ar pasikartojimo numerio, pvz., artimo šeimos nario gimtadienį, kuris visada turi išsiskirti. Tai tik rodymo žyma: [Annuals prietaisų skydelio kortelė](../card/) gali filtruoti tik VIP įvykius ir rodyti atskirą ženklelį. |
| **Miręs (-usi)** | Neprivaloma, pagal numatytuosius nustatymus išjungta, skirta gimtadieniams, vardadieniams, gyvūnų gimtadieniams ir vestuvių sukaktims: asmuo mirė. Diena lieka ir pažymima – jutiklis turi `deceased: true`, jo priminimas skamba *Būtų šiandien*, o kortelė sako, kokia ta diena būtų buvusi. Žr. [Mirusių žmonių dienos](../special-days/#mirusių-žmonių-dienos). |

| Tipas | Numatytoji piktograma |
|---|---|
| Gimtadienis | `mdi:cake-variant` |
| Sukaktis | `mdi:calendar-star` |
| Vardadienis | `mdi:calendar-account` |
| Vestuvių sukaktis | `mdi:ring` |
| Atminimas | `mdi:candle` |
| Gyvūno gimtadienis | `mdi:paw` |
| Darbo sukaktis | `mdi:briefcase` |
| Pasirinktinis | `mdi:calendar-heart` |
| Vienkartinis įvykis | `mdi:timer-sand` |

**Vienkartinis įvykis** skiriasi nuo visų kitų tipų: jis niekada nesikartoja, todėl jo metai privalomi (o ne pasirenkami), jis neturi pasikartojimo numerio ir jam netaikomi metinių nustatymų jubiliejai. Praėjus jo datai, artimiausią vidurnaktį jis automatiškai ištrinamas – rankomis nieko valyti nereikia. Jis skirtas vienai konkrečiai datai, iki kurios norite skaičiuoti dienas, pvz., užsakytoms šeimos atostogoms, ir kuriai praėjus nėra priežasties likti. Jei tokia priežastis yra – data, nuo kurios norite skaičiuoti praėjusias dienas, – įjunkite [Palikti po datos](../one-time/#įvykio-palikimas-po-datos).

Dar du tipai, **Šventė** ir **Birža**, šioje formoje nesiūlomi – šventė neturi savo vienos dienos / mėnesio / metų (valstybinės šventės data keičiasi pagal šalį ir metus), todėl ji sukuriama tik per [Valstybinės šventės](../holidays/) importą, o biržos diena – per [savo atskirą importą](../stock-exchange/).

Norėdami vėliau redaguoti ar pašalinti įvykį, raskite jo įrašą skiltyje **Nustatymai → Prietaisai ir paslaugos → Annuals** ir naudokite **Konfigūruoti** (redaguoti) arba meniu „⋮“ (ištrinti).

Norėdami pridėti daug įvykių iš karto, o ne po vieną, žr. [Annuals nustatymai](../settings/).

## Datos pagal taisyklę, o ne dieną

Kai kurios datos nėra konkreti data. Motinos diena yra antrasis gegužės sekmadienis, todėl vienais metais ji būna gegužės 10 d., o kitais – gegužės 9 d.; Tėvo diena Australijoje yra pirmasis rugsėjo sekmadienis. Tokios dienos yra minimos, bet nėra valstybinės šventės, todėl duomenų bazėje, iš kurios importuojamos [Valstybinės šventės](../holidays/), jų dažniausiai nėra – o nustatyta diena ir mėnuo tiktų vieniems metams ir būtų klaidingi visais kitais.

Todėl įvykiui **Pasirinktinis** vietoj dienos galima nurodyti taisyklę. Jo forma tam turi dar du laukus: **Kartojasi** (*Pirmą*, *Antrą*, *Trečią*, *Ketvirtą* arba *Paskutinį*) ir **...mėnesio savaitės dieną**. Kartu su aukščiau esančiu lauku **Mėnuo** tai ir yra visa taisyklė. Palikite abu tuščius – taip forma ir atsidaro – ir įvykis išlaikys paprastą įvestą dieną ir mėnesį, lygiai kaip anksčiau.

Šie du laukai yra tik pasirinktinio įvykio formoje ir jokioje kitoje – būtent tam pirmiausia pasirenkama įvykio rūšis. Visų kitų tipų data yra konkretaus žmogaus: gimtadienis būna tą dieną, kai žmogus gimė, o ne kurio nors mėnesio antrąjį sekmadienį.

| Minima diena | Taisyklė |
|---|---|
| Motinos diena (JAV ir dauguma šalių) | Antrasis gegužės sekmadienis |
| Tėvo diena (JAV, Jungtinė Karalystė, Kanada) | Trečiasis birželio sekmadienis |
| Tėvo diena (Australija, Naujoji Zelandija) | Pirmasis rugsėjo sekmadienis |
| Draugystės diena (JAV) | Pirmasis rugpjūčio sekmadienis |
| Sweetest Day (JAV) | Trečiasis spalio šeštadienis |

Keletas pastabų apie ribinius atvejus:

- **Abu laukai eina kartu.** Nustačius vieną, bet ne kitą, forma atmetama, o ne pritaikoma pusiau, todėl įvykis niekada neatsiduria datoje, kurios niekas nepasirinko.
- **Kol nustatyta taisyklė, laukas „Diena“ neskaitomas** – jis lieka toks, kokį įrašėte, todėl panaikinus taisyklę įvykis grįžta į tą datą.
- ***Penktojo* nėra.** Dviem mėnesiais iš trijų penktojo sekmadienio nebūna, todėl toks pasirinkimas daugeliu metų tyliai neduotų nieko. Kas jo ieško, iš tikrųjų nori ***Paskutinį***, ir tai yra atskira taisyklė: *paskutinis gegužės pirmadienis* vienais metais yra ketvirtasis, kitais – penktasis pirmadienis.
- **Valentino diena tam netinka**, nors taip atrodo – ji kasmet yra vasario 14 d. Pridėkite ją kaip pasirinktinį įvykį su diena ir mėnesiu, kaip ir anksčiau.
- **Dviejų dalykų tokia taisykle išreikšti negalima**: datos, skaičiuojamos nuo kitos datos (Black Friday yra diena po Thanksgiving; JAV rinkimų diena yra antradienis po pirmojo lapkričio pirmadienio), ir visko, kas susieta su Velykomis, kurios juda pagal savą skaičiavimą. Abiem vis tiek reikia kasmet nurodyti datą arba atskiro kalendoriaus.
- **Šventėms, kurios *yra* švenčių duomenų bazėje, tai neturi įtakos.** Thanksgiving, Memorial Day ir kitų data kiekvieniems metams jau nustatoma savaime – importuokite jas kaip įprasta, ir niekas iš čia aprašytų dalykų joms netaikoma.

Jutiklis praneša, kur taisyklė nukrito, atribute `next_date`, kaip ir kiekvieno įvykio atveju, o pačią taisyklę turi atributuose `weekday` (pirmadienis = 0) ir `nth` (`-1` – paskutinis). Įvykis be taisyklės neturi nė vieno iš jų ir visais atžvilgiais lieka nepakitęs.

## Datos, kurios kartojasi kas kelis mėnesius ar metus

Ne viskas, iki ko verta skaičiuoti dienas, būna kartą per metus. Odontologas laukia jūsų kas šešis mėnesius, techninė apžiūra – kas dvejus metus, pasas – kas dešimt, o gimtadienio tipo įvykis, kuris kartojasi savo dieną kasmet, to pasakyti negali. Todėl įvykiui **Pasirinktinis** galima nurodyti intervalą: **Kartojasi kas** su skaičiumi, o šalia – **...mėnesius arba metus**. Kartu su aukščiau esančiais dienos, mėnesio ir metų laukais tai ir yra visa taisyklė – *nuo 2026 m. kovo 10 d., kas 6 mėnesius* – ir įvykis tenka 2026 m. rugsėjo 10 d., 2027 m. kovo 10 d. ir taip toliau; mėnesio diena išlaikoma, o mėnesyje, neturinčiame 31 dienos, atitraukiama į paskutinę jo dieną.

Kas iš to išplaukia:

- **Metai būtini.** Intervalas skaičiuojamas nuo išsaugotos datos, o datai be metų nėra nuo ko skaičiuoti – forma tai pasako, o ne spėja.
- **Pasikartojimo numeris skaičiuoja žingsnius**, o ne metus: išsaugota data yra 0, po vieno intervalo – 1. Taip skaito ir kortelės ženklelis, ir jutiklio `occurrence_number`, o pasirinktinių įvykių [jubiliejai](../settings/#metiniai-nustatymai-automatiniai-jubiliejai) jam taikomi kaip bet kuriam kitam numeriui.
- **Ne kartu su taisykle.** *Kas 6 mėnesius* ir *pirmasis mėnesio sekmadienis* yra dvi skirtingos kartojimosi formos; forma neleidžia abiejų iš karto.
- **Kalendorius išvardija kiekvieną į laikotarpį patenkantį žingsnį** – kas šešis mėnesius vykstantį įvykį du kartus per metus, kas penkerius metus – dažniausiai nė karto, – o [prietaisų skydelio kortelės](../card/) [kalendoriaus naršymas](../card-navigation/#kalendoriaus-naršymas) verčiant mėnesius daro tą patį.
- **CSV jį perduoda** dviem stulpeliais, `interval` ir `interval_unit` – žr. [CSV failo importavimas](../import-csv/).

Jutiklis praneša `interval` ir `interval_unit` kaip atributus; įvykiai be intervalo jų neturi. Palikus abu laukus tuščius, įvykis kaip ir anksčiau vyksta savo dieną kartą per metus.
