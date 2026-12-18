# ara1970 · Andean Ingredients Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Quinua, papas nativas y tubérculos andinos: agua y tiempo ajustados por la altitud.**

## Qué hace

Planifica granos y tubérculos andinos (quinua, cañihua, amaranto, papa nativa, oca, mashua): agua de cocción, tiempo ajustado por la altitud, punto de ebullición local, rendimiento, porciones y proteína, con notas honestas sobre enjuagar la saponina y la papa verde.

## Demo (determinista, sin conexión)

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

Gráfico generado por la propia herramienta (`./bin/ara1970 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1970 serve        # http://127.0.0.1:19700
./bin/ara1970 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1970","porta":19700}` |
| `GET /api/demo` | resultado determinista de la demo |
| `POST /api/andean` | cálculo principal, cuerpo JSON como `exemplo/andean.json` |

Todos los endpoints son JSON local; nada sale de tu máquina.

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos centrales, la validación, el determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres READMEs.

## Privacidad

Local-first: solo escucha en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Guía de cocina casera, con valores nutricionales aproximados que varían según variedad y suelo. Descarta papas verdes o amargas (solanina) y enjuaga la quinua/cañihua hasta que el agua salga clara. Los tiempos en altitud son estimaciones: comprueba la ternura. No es una autoridad nutricional ni de seguridad alimentaria.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (19xx — Comida, Sabor y Orígenes).
