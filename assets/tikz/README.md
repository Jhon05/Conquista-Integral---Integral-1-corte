# Gráficas TikZ parametrizadas

Las 27 gráficas de preguntas se compilan desde fuentes TikZ/PGFPlots y se sirven como SVG autónomos para conservar compatibilidad offline con SCORM 1.2 y GitHub Pages.

## Estructura

- `source/<ID>.tex`: fuente TikZ exacta asociada a la pregunta `<ID>`.
- `svg/<ID>.svg`: resultado compilado que usa el juego.
- `build_tikz_graphs.py`: generador reproducible. Cada especificación declara parámetros como función, intervalo, número de subintervalos, regla de muestreo, puntos de intersección y resultado.

## Regeneración

En un sistema con `pdflatex`, `pgfplots` y `pdftocairo`:

```bash
python assets/tikz/build_tikz_graphs.py
```

El juego no ejecuta LaTeX en el navegador. Usa los SVG ya compilados, por lo que no depende de CDN, WebAssembly ni conexión a Internet.
