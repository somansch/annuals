---
title: "Diegimas"
description: "Annuals diegimas per Marketplace (HACS) arba rankiniu būdu."
---

## Marketplace (HACS)

Rekomenduojamas būdas. Annuals yra numatytajame Marketplace sąraše – tai parduotuvė, kurią turi Home Assistant 2026.11, o ankstesnėse versijose – HACS, – todėl jokios saugyklos pridėti nereikia:

[![Atidaryti Marketplace saugyklą per My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Spustelėkite aukščiau esantį mygtuką arba Home Assistant atidarykite Marketplace (HACS) ir ieškokite „Annuals“
2. Spustelėkite **Atsisiųsti**

## Rankiniu būdu

Atsisiųskite `annuals.zip` iš [naujausio leidimo](https://github.com/somansch/annuals/releases/latest) ir išskleiskite jo turinį į katalogą `config/custom_components/annuals`:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

Diegiant rankiniu būdu atskiro Lovelace ištekliaus žingsnio [Annuals prietaisų skydelio kortelei](../card/) nereikia: ji yra tame pačiame kataloge, o integracija ją pati pateikia kiekvieno paleidimo metu – kartu su įrašu skiltyje **Nustatymai → Prietaisų skydeliai → Ištekliai**, kurį ji pati įrašo ir palaiko atnaujintą.
