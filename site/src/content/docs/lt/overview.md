---
title: "Apžvalga"
description: "Ką daro Annuals ir kam ji praverčia."
---

![Šeši tų pačių įvykių vaizdai greta: sąrašas su paieškos lauku, laiko juosta, kompaktiška vienos eilutės kortelė, minimali eilutė, sekamos užduotys ir darbotvarkė, kurios kalendoriaus naršymo juosta yra virš datos blokų, po vieną kiekvienai dienai](../../../assets/docs/annuals-card-summary.png)

Norint nepamiršti gimtadienių, švenčių, sukakčių ir kitų kasmetinių datų, paprastai tenka arba turėti atskirą programą, kurią reikia nepamiršti patikrinti, arba kalendoriaus įrašą, kuriame parašyta tik „Annos gimtadienis“, bet nepasakoma, kad šiemet jis 30-asis. Annuals tai perkelia į Home Assistant, todėl šios datos gali būti rodomos jūsų prietaisų skydelyje, maitinti jau turimus pranešimų automatizavimus ir atsakyti į klausimą „kiek dienų liko iki X ir kelintas kartas tai bus“ – kasmet nieko neskaičiuojant rankomis.

## Kam ji praverčia

- **Daugiau niekada nepraleiskite gimtadienio ar sukakties** – gaukite pranešimą tos dienos rytą arba įspėjimą prieš savaitę iki jubiliejaus, naudodami jau turimą pranešimų sąranką (mobiliąją programėlę, Alexa, TTS ar bet ką, ką jau turite) arba pridedamą [priminimų brėžinį](blueprint/), kuris viską sutvarko už jus be YAML.
- **Iš karto matykite, kelintas tai kartas** – „Annai sukanka 30“, o ne tiesiog „Annos gimtadienis“; tai automatiškai apskaičiuojama iš vieną kartą įvestų metų.
- **Sekite ne tik gimtadienius** – šventes, vardadienius, vestuvių sukaktis, atminimo dienas, gyvūnų gimtadienius, darbo sukaktis ar bet ką savo, kiekvieną su sava piktograma ir bendru kalendoriumi.
- **Importuokite visas šalies valstybines šventes** keliais spustelėjimais, suskirstytas į kategorijas (valstybinės, bankų, mokyklų atostogos, religinės, ...) – ir išsirinkite būtent tas, kurių norite.
- **Žinokite, kada birža uždaryta** – importuokite dienas, kai Niujorko, Londono, Frankfurto, Tokijo ar kita birža uždaryta arba užsidaro anksčiau, kaip [biržų dienas](stock-exchange/) su atskiru kalendoriumi: *New York Stock Exchange užsidaro 13:00*, dienai po Thanksgiving.
- **Paryškinkite tai, kas svarbiausia** – pažymėkite artimą šeimą kaip **VIP**, kad ji visada išsiskirtų, o apvalūs jubiliejai (18-asis, 30-asis, 50-asis, ...) tegul patys pasižymi kaip **Svarbūs** – ir pridedamoje prietaisų skydelio kortelėje, ir jūsų pačių automatizavimuose.
- **Įkelkite visą kontaktų sąrašą iš karto** per CSV, ICS kalendoriaus arba vCard importą, užuot pridėję įrašus po vieną.
- **Skaičiuokite dienas iki vienos datos, kuri nepasikartos** – užsakytų atostogų, susitikimo, pristatymo dienos – su **vienkartiniu įvykiu**, kuris automatiškai pasišalina kitą dieną po to, kai praeina.
- **Matykite, kas dar neatlikta** – nurodykite kortelei savo užduočių sąrašus, ir kiekvienas įvykis su neatlikta užduotimi gaus smeigtuko ženklelį ant piktogramos, kurį spustelėję užduotį pažymėsite kaip atliktą ([Užduotys](card-settings/#užduotys)).
- **Matykite viską vienoje vietoje** – įterpkite jau turimus Home Assistant kalendorius (Google, CalDAV, vietinį kalendorių, ...) greta pačios Annuals įvykių toje pačioje prietaisų skydelio kortelėje: kaip eilučių sąrašą, kompaktišką vienos eilutės sakinį arba horizontalią laiko juostą.

## Kaip tai veikia

Annuals seka kasmet pasikartojančius įvykius – gimtadienius, šventes, sukaktis, vardadienius, vestuvių sukaktis, atminimo dienas ar bet ką savo – ir kiekvienam praneša, kiek dienų liko iki kito pasikartojimo ir kelintas jis bus (pvz., kieno nors 30-asis gimtadienis).

Kiekvienas įvykis yra atskiras konfigūracijos įrašas – tas pats modelis, kurį Home Assistant naudoja „pagalbininkų“ tipo integracijoms (Generic Thermostat, Threshold, Derivative, ...). Todėl vėliau norint rasti ir redaguoti konkretų įvykį šiai integracijai nereikia savo parinkiklio: **Nustatymai → Prietaisai ir paslaugos** jau turi paieškos laukelį, o spustelėjus įrašo mygtuką **Konfigūruoti** atsidaro būtent to įvykio forma, iš anksto užpildyta ir paruošta redaguoti.

**Turite klausimų, atsiliepimų ar tiesiog norite pamatyti, ką su ja daro kiti?** Prisijunkite prie diskusijos [Home Assistant bendruomenės temoje](https://community.home-assistant.io/t/annuals-more-than-just-a-birthday-tracker/1017120).
