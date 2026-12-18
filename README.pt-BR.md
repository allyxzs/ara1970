# ara1970 · Andean Ingredients Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Quinoa, batatas nativas e tubérculos andinos — água e tempo ajustados pela altitude.**

## O que faz

Planeja grãos e tubérculos andinos (quinoa, cañihua, amaranto, batata nativa, oca, mashua): água de cozimento, tempo ajustado pela altitude, ponto de fervura local, rendimento, porções e proteína, com notas honestas sobre enxaguar saponina e batata verde.

## Demo (determinística, offline)

```bash
./bin/ara1970 demo
./bin/ara1970 andean exemplo/andean.json
```

```json
{
  "ingredient": "quinoa",
  "amount_g": 200.0,
  "water_ml": 360.0,
  "cook_min": 18.8,
  "boiling_c": 91.2,
  "cooked_g": 560.0,
  "portions": 3,
  "protein_g": 28.2,
  "recommended_soak_hours": 0,
  "warnings": [
    "rinse_saponin",
    "altitude"
  ]
}
```

![Screenshot](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1970 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1970 serve        # http://127.0.0.1:19700
./bin/ara1970 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1970","porta":19700}` |
| `GET /api/demo` | resultado determinístico da demo |
| `POST /api/andean` | cálculo principal, corpo JSON como `exemplo/andean.json` |

Todos os endpoints são JSON local; nada sai da sua máquina.

## Testes

```bash
make check
```

Os testes cobrem os cálculos centrais, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES) e os três READMEs.

## Privacidade

Local-first: só escuta em 127.0.0.1, zero dependências, sem CDN, sem telemetria, sem rede externa.

## Limites honestos

Orientação de cozinha caseira, com valores nutricionais aproximados que variam por variedade e solo. Descarte batatas verdes ou amargas (solanina) e enxágue quinoa/cañihua até a água sair limpa. Tempos em altitude são estimativas — confira a maciez. Não é autoridade nutricional nem de segurança alimentar.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (19xx — Comida, Sabor & Origens).
