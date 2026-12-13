---
title: "Instalacja"
description: "Instalacja Annuals przez Marketplace (HACS) lub ręcznie."
---

## Marketplace (HACS)

Zalecany sposób. Annuals jest na domyślnej liście Marketplace – sklepu dołączonego do Home Assistant 2026.11, a we wcześniejszych wersjach HACS – więc nie trzeba dodawać żadnego repozytorium:

[![Otwórz repozytorium Marketplace w My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Kliknij przycisk powyżej albo otwórz Marketplace (HACS) w Home Assistant i wyszukaj „Annuals”
2. Kliknij **Pobierz**

## Ręcznie

Pobierz `annuals.zip` z [najnowszego wydania](https://github.com/somansch/annuals/releases/latest) i rozpakuj jego zawartość do katalogu `config/custom_components/annuals`:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

Instalacja ręczna nie wymaga osobnego kroku z zasobem Lovelace dla [własnej karty panelu](../card/): karta leży w tym samym drzewie katalogów, a integracja sama udostępnia ją przy każdym uruchomieniu – łącznie z wpisem w **Ustawienia → Panele → Zasoby**, który sama tworzy i aktualizuje.
