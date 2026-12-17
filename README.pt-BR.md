<p align="center"><img src="assets/demo.gif" alt="ARA 1290 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1290 logo" width="120"></p>

# ARA 1290 — Gestor de Marketing Local

**Mapa de campanhas do bairro com custo por lead, conversão, ROI e pontuação de eficiência por campanha e canal — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1290/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1290 organiza processos e indicadores de marketing local: para cada campanha calcula custo por lead, custo por venda, conversão, ROI, uso do orçamento e uma pontuação de eficiência com veredito estrela / estável / observar / pausar, ordena as campanhas e agrega resultados por canal e bairro.

- Mapa de campanhas do bairro com pinos clicáveis e filtros por canal
- CPL, CAC, conversão, ROI, barras de orçamento e totais por canal
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código

## Interface

![ARA 1290](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python 3, standard library only)

```bash
./bin/ara1290 demo
./bin/ara1290 campaigns exemplo/campanhas.json
./bin/ara1290 grafico assets/grafico.svg
./bin/ara1290 serve   # http://127.0.0.1:12900
make check
```

## Demo determinística

```text
ARA 1290 — Local Marketing Manager (demo, 2026-12-17)
- Santa Clara Partnerships     score 100.0 star    partnerships  Santa Clara   CPL 4.21 conv 30.0% ROI 541%
- Mercado Weekend Event        score  92.6 star    events        Mercado       CPL 6.71 conv 24.0% ROI 186%
- Centro Lunch Promo           score  91.3 star    social        Centro        CPL 5.00 conv 20.0% ROI 200%
- Jardim Alto Search           score  84.0 star    search        Jardim Alto   CPL 6.39 conv 21.0% ROI 163%
- Vila Nova Flyers             score  66.1 star    flyers        Vila Nova     CPL 4.52 conv 13.2% ROI 105%
- Porto Velho Radio Spot       score  32.0 pause   radio         Porto Velho   CPL 12.29 conv 9.2% ROI -48%
6 campaigns · spent 15300 · revenue 37940 · leads 2450 · sales 483 · ROI 148% · best Santa Clara Partnerships
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1290","porta":12900}` |
| GET | `/api/demo` | campanhas demo determinísticas |
| POST | `/api/campaigns` | analisa `{"campaigns":[...]}` |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Este é um organizador local a partir de números de campanha que você fornece. Pontuações e ROI descrevem os dados passados inseridos; **não** garantem resultados futuros nem substituem aconselhamento de marketing, fiscal ou jurídico.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
