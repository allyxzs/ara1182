<p align="center"><img src="assets/demo.gif" alt="ARA 1182 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1182 logo" width="120"></p>

# ARA 1182 — Diario de Duelo

**Un lugar tranquilo para escribir, recordar y notar cómo cambian los días.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1182/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1182 es un diario de duelo tranquilo: entradas con fecha, título, ánimo, etiquetas y conteo de palabras, además de rachas, patrones de ánimo, etiquetas más usadas y una invitación amable a escribir que rota. Escribir es para recordar, no para fingir progreso.

- Pliegues de cortina burdeos, tarjetas de cristal
- Entradas, rachas, patrones de ánimo, etiquetas e invitación rotativa
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 1182](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutarlo

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1182 demo
./bin/ara1182 journal exemplo/diario.json
./bin/ara1182 grafico assets/grafico.svg
./bin/ara1182 serve   # http://127.0.0.1:11820
make check
```

## Demo determinista

```text
ARA 1182 — Grief Journal (demo, 2026-12-17)
- The kitchen light                3/5  2026-12-17 · home, morning · 240 words
- Walk by the river                3/5  2026-12-16 · walk, nature · 410 words
- Hard afternoon                   1/5  2026-12-15 · work · 140 words
- Soup like hers                   3/5  2026-12-14 · food, home · 260 words
- A song on the radio              2/5  2026-12-13 · music · 320 words
- First quiet morning              2/5  2026-12-12 · home, morning · 180 words
6 entries · 1550 words · mean mood 2.33 · streak 6d · top tags: home (3), morning (2), food (1), music (1), nature (1)
```

## Ejemplo de entrada

Ver [`exemplo/`](exemplo/): datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

```json
{"entries":[{"date":"2026-12-17","title":"The kitchen light","mood":3,"tags":["home"],"words":240}]}
```

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1182","porta":11820}` |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/journal` | analiza tu JSON |

## Pruebas

Las pruebas cubren la lógica principal, los tres idiomas de la interfaz (mismas claves i18n en EN/PT/ES, selector, preferencia guardada, inglés predeterminado) y los tres README. `make check` ejecuta las pruebas, regenera el gráfico y lo compara, y corre la demo y el ejemplo.

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:11820`, sin red externa, sin CDN, sin telemetría, sin cuenta. Tus datos quedan en los archivos que aportas.

## Límites honestos

Límites honestos: un organizador local y privado. No sustituye el apoyo profesional, médico o psicológico, y no ofrece asesoramiento en crisis. Si se vuelve insoportable, busca a una persona de confianza o una línea de apoyo local de tu país.

## Licencia

MIT — ver [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
