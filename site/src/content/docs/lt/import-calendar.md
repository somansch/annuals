---
title: "Kalendoriaus arba kontaktų importavimas"
description: "Įvykių įkėlimas iš ICS kalendoriaus arba vCard failo."
---

## ICS kalendorius

1. **Įkelkite** `.ics` failą. Skaitomi tik visos dienos įrašai; įrašai su laiku (ne gimtadienio tipo) automatiškai praleidžiami.
2. **Nustatymai** – trys, visi neprivalomi:
   - **Sukeisti vardą/pavardę visiems įrašams** iš karto, jei šaltinio kalendoriuje pirmiau rašoma pavardė.
   - **Naudoti metus, rastus įrašo aprašyme, vietoj pradžios datos metų.** Daugelyje eksportuotų „Gimtadienių“ kalendorių visiems įvykiams nustatyti tie patys sutartiniai metai, o tikrieji gimimo metai paslėpti aprašyme kaip tekstas, pvz., „gim. 1985“. Ši parinktis ten ieško tikėtinų metų ir juos naudoja, jei randa, o kitu atveju grįžta prie pradžios datos metų.
   - **Įvykio tipas**, kuriuo importuoti – pagal numatytuosius nustatymus Gimtadienis.
3. **Peržiūra** – visi įrašai, dideliems kontaktų sąrašams po vieną puslapį, su siūlomu vardo ir pavardės padalijimu (ties paskutiniu tarpu, pvz., „Anna Maria Miller“ → vardas „Anna Maria“, pavardė „Miller“) ir pačiu gimtadieniu; viskas iš anksto užpildyta ir redaguojama, taip pat yra žymimasis langelis, leidžiantis praleisti nereikalingą įrašą. Viršuje esantis laukas **Grįžti į ankstesnį puslapį** grąžina į ankstesnį puslapį, o iš pirmojo puslapio – į nustatymų žingsnį, neprarandant to, kas jau įvesta. Šio puslapio laukų užrašai rodomi tik angliškai, nepriklausomai nuo jūsų kalbos nustatymo.

Jei įrašo diena / mėnuo ir vardas sutampa su jau turimu (to paties tipo) įvykiu, jis peržiūros žingsnyje iš karto pažymimas kaip galimas dublikatas ir nurodomas esamas įrašas – palikite langelį „sukurti kaip naują įrašą“ nepažymėtą, kad būtų atnaujintas tas esamas įrašas, o ne pridėtas antras, arba pažymėkite jį, kad liktų abu greta.

Kaip ir CSV importo atveju, vėliau paleidus jį iš naujo tam pačiam kalendoriui, tiksliai sutampantys įrašai atnaujinami vietoje (pagal tipą + dieną / mėnesį + vardą), o dublikatai nekuriami – ir viską, ko peržiūros žingsnis nepastebėjo, visada galima vėliau pataisyti to įrašo mygtuku **Konfigūruoti**, kaip ir bet kurio ranka pridėto įvykio.

## vCard (.vcf) failas

Raskite **„Annuals nustatymai“ hub įrašą**, spustelėkite **Konfigūruoti** ir pasirinkite **„Importuoti įvykius“ → „vCard“** – pirmiausia atsidaro pasirinkimas tarp dviejų šakų:

- **Importuoti gimtadienius** – vediklis toks pat kaip ICS importo: įkėlimas, tada nustatymai (sukeisti vardą / pavardę, pasirinkti įvykio tipą), tada puslapiais suskirstyta peržiūra su redaguojamu vardu ir data, dublikatų aptikimu, pasirinkimu „sukurti naują arba atnaujinti esamą“ ir lauku **Grįžti į ankstesnį puslapį**. Skaitomi tik kontaktai su nurodytu gimtadieniu – visi kiti praleidžiami.
- **Importuoti kitas datas (sukaktis, ...)** – nuskaito visas kontakto datas, *išskyrus* gimtadienį: standartinį lauką „Anniversary“ ir visas savo užrašu pažymėtas datas, kurias kontaktų programa leidžia pridėti kiekvienam kontaktui (pvz., „Anniversary“, „Other“ arba ranka įrašytas užrašas). Kadangi tai ne visada tos pačios rūšies įvykiai, iš anksto vieno tipo pasirinkti negalima – nustatymų žingsnis siūlo tik vardo ir pavardės sukeitimo jungiklį, o kiekvienas įrašas peržiūroje turi savo įvykio tipo parinkiklį; pagal numatytuosius nustatymus viskam, kas pažymėta „Anniversary“, parenkama Vestuvių sukaktis, o kitkam – Pasirinktinis (šalia kiekvieno įrašo rodomas aptiktas užrašas, todėl klaidingą spėjimą lengva pastebėti ir pataisyti).

Vėliau paleidus bet kurią šaką iš naujo tiems patiems kontaktams ar datoms, tiksliai sutampantys įrašai atnaujinami vietoje, kaip ir ICS / CSV importo atveju.
