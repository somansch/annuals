---
title: "Instalação"
description: "Instalar o Annuals pelo Marketplace (HACS) ou manualmente."
---

## Marketplace (HACS)

O caminho recomendado. O Annuals está na lista padrão do Marketplace - a loja que acompanha o Home Assistant 2026.11, o HACS nas versões anteriores - portanto não há repositório a adicionar:

[![Abrir o repositório do Marketplace no My Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=somansch&repository=annuals&category=Integration)

1. Clique no botão acima, ou abra o Marketplace (HACS) no Home Assistant e procure por "Annuals"
2. Clique em **Download**

## Manual

Baixe o `annuals.zip` da [versão mais recente](https://github.com/somansch/annuals/releases/latest) e extraia o conteúdo no diretório `config/custom_components/annuals`:

```bash
mkdir -p custom_components/annuals
cd custom_components/annuals
wget https://github.com/somansch/annuals/releases/latest/download/annuals.zip
unzip annuals.zip
rm annuals.zip
```

Uma instalação manual não precisa de um passo separado de recurso do Lovelace para o [cartão de dashboard próprio](../card/): ele fica na mesma árvore de pastas, e a própria integração o fornece a cada inicialização - inclusive a entrada em **Configurações → Dashboards → Recursos**, que ela mesma grava e mantém atualizada.
