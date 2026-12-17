<p align="center"><img src="assets/demo.gif" alt="ARA 1182 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1182 logo" width="120"></p>

# ARA 1182 — Diário de Luto

**Um lugar quieto para escrever, lembrar e notar como os dias mudam.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1182/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1182 é um diário de luto quieto: entradas com data, título, humor, etiquetas e contagem de palavras, além de sequências, padrões de humor, etiquetas mais usadas e um convite gentil de escrita rotativo. Escrever é para lembrar, não para encenar progresso.

- Dobras de cortina bordô, cartões de vidro
- Entradas, sequências, padrões de humor, etiquetas e convite rotativo
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística, gráfico SVG do próprio código

## Interface

![ARA 1182](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1182 demo
./bin/ara1182 journal exemplo/diario.json
./bin/ara1182 grafico assets/grafico.svg
./bin/ara1182 serve   # http://127.0.0.1:11820
make check
```

## Demo determinística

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

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline.

```json
{"entries":[{"date":"2026-12-17","title":"The kitchen light","mood":3,"tags":["home"],"words":240}]}
```

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1182","porta":11820}` |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/journal` | analisa seu JSON |

## Testes

Os testes cobrem a lógica principal, os três idiomas da interface (mesmas chaves i18n em EN/PT/ES, seletor, preferência salva, inglês padrão) e os três READMEs. `make check` roda os testes, regenera o gráfico e compara, e executa a demo e o exemplo.

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:11820`, sem rede externa, sem CDN, sem telemetria, sem conta. Seus dados ficam nos arquivos que você fornece.

## Limites honestos

Limites honestos: um organizador local e privado. Não substitui apoio profissional, médico ou psicológico, e não oferece aconselhamento de crise. Se estiver insuportável, procure uma pessoa de confiança ou uma linha de apoio local do seu país.

## Licença

MIT — veja [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
