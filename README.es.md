<p align="center"><img src="assets/demo.gif" alt="ARA 1290 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1290 logo" width="120"></p>

# ARA 1290 — Gestor de Marketing Local

**Mapa de campañas del barrio con coste por lead, conversión, ROI y puntuación de eficiencia por campaña y canal — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1290/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1290 organiza procesos e indicadores de marketing local: para cada campaña calcula coste por lead, coste por venta, conversión, ROI, uso del presupuesto y una puntuación de eficiencia con veredicto estrella / estable / observar / pausar, ordena las campañas y agrega resultados por canal y barrio.

- Mapa de campañas del barrio con pines clicables y filtros por canal
- CPL, CAC, conversión, ROI, barras de presupuesto y totales por canal
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinística sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 1290](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutarlo localmente

Sin dependencias externas. Solo biblioteca estándar. (Python 3, standard library only)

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

## Ejemplo de entrada

Mira [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1290","porta":12900}` |
| GET | `/api/demo` | campañas demo determinísticas |
| POST | `/api/campaigns` | analiza `{"campaigns":[...]}` |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Se ejecuta solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Este es un organizador local a partir de números de campaña que aportas. Las puntuaciones y el ROI describen los datos pasados ingresados; **no** garantizan resultados futuros ni sustituyen asesoramiento de marketing, fiscal o jurídico.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
