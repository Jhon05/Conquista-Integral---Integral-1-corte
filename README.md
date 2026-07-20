## v12.5.0 — Anulación automática en la quinta incidencia

- La quinta incidencia de integridad termina inmediatamente la campaña y anula el intento.
- La nota final se fuerza a **0.00**, independientemente del desempeño académico alcanzado antes de la anulación.
- SCORM 1.2 registra `cmi.core.score.raw = 0.00`, `cmi.core.lesson_status = failed` y `cmi.core.lesson_location = integrity-disqualified`.
- La quinta incidencia se conserva en `cmi.suspend_data` con la marca de intento anulado.
- La pantalla final muestra **Quiz anulado por integridad** y no permite continuar la campaña.
- El informe HTML identifica la quinta incidencia, la causa de anulación y la nota definitiva de 0.00.
- Las incidencias 1 a 4 mantienen la política anterior: la primera es advertencia y las incidencias 2, 3 y 4 descuentan 0.05 puntos cada una.

## v12.4.0 — Control de integridad, bloqueo de foco y cierre SCORM

- Se bloquean durante la campaña el clic derecho, copiar, cortar, arrastrar, selección de texto y atajos comunes para guardar, imprimir, ver código fuente y abrir herramientas de desarrollo.
- Se detectan salida de pantalla completa, cambio de pestaña, minimización y pérdida de foco; la campaña se pausa hasta regresar al entorno protegido.
- La primera incidencia es una advertencia. Desde la segunda se descuentan 0.05 puntos por incidencia, con un máximo acumulado de 1.00 punto.
- Cada incidencia se registra con fecha, tipo, detalle y efecto; aparece en el informe HTML y se conserva de forma compacta en `cmi.suspend_data`.
- Los temporizadores de la máquina se pausan durante una incidencia y se reanudan al volver a pantalla completa.
- El cierre o recarga de la actividad activa la advertencia del navegador y guarda el intento como `incomplete`.
- Al finalizar se ejecutan `LMSCommit` y `LMSFinish`, después de generar el informe autónomo.
- Se mantiene un único proyecto compatible con GitHub Pages y SCORM 1.2 en Brightspace.

## v12.3.0 — MathJax SVG de alta calidad

- Se unificó el renderizado matemático de las **70 preguntas**, sus opciones, pistas y retroalimentaciones con MathJax SVG local.
- Integrales, sumatorias, fracciones, límites y expresiones extensas se presentan en paneles matemáticos centrados, responsivos y de alto contraste.
- Se corrigió el tratamiento de desigualdades con `<` y `>` dentro de TeX para impedir que el navegador altere las fórmulas.
- Se desactivó el menú contextual de MathJax y se mejoraron precisión geométrica, escalado, espaciado y legibilidad en PC, tableta y celular.
- El informe HTML autónomo usa el mismo procesador matemático y ejecuta MathJax después de construir todo el documento, evitando delimitadores visibles o fórmulas parciales.
- Se añadieron macros matemáticas estables y se corrigió la preservación de barras invertidas al generar el informe desde JavaScript.
- Validación automática: 555 expresiones del banco procesadas sin errores TeX y sin delimitadores residuales.

## v12.2.0 — Informe HTML estilo Batalla por el Tesoro

- El informe final adopta el mismo esquema visual del informe de **Batalla por el Tesoro**: portada, métricas, lectura rápida, desempeño por tema, barras de progreso, plan de mejora, formulario teórico y tarjetas detalladas por pregunta.
- El informe se descarga como un archivo **HTML autónomo** al terminar la campaña y también puede descargarse nuevamente mediante el botón final.
- Las fórmulas se renderizan con **MathJax SVG incrustado**, por lo que el informe conserva la notación matemática de alta calidad sin depender de Internet.
- Las gráficas TikZ/PGFPlots utilizadas durante la partida se incrustan dentro del informe HTML y permanecen asociadas al ID exacto de cada pregunta.
- Cada tarjeta registra: ronda, territorio, tema, modo de juego, enunciado, respuesta del estudiante o de la máquina, juicio correcto, pista utilizada o no utilizada, efecto sobre la campaña y retroalimentación.
- El botón **Imprimir** ahora abre e imprime el informe completo, no la pantalla final del juego.
- Se mantiene el envío de la nota a Brightspace mediante SCORM 1.2.

## v12.1.0 — Gráficas TikZ/PGFPlots exactas y parametrizadas

- Se eliminó el generador SVG aproximado que dibujaba curvas independientes de los datos de las preguntas.
- Cada pregunta con apoyo gráfico ahora carga un SVG propio compilado desde **TikZ + PGFPlots**.
- Las funciones, intervalos, puntos de intersección, particiones, extremos de muestreo, rectángulos, áreas y valores numéricos coinciden con el enunciado correspondiente.
- Se incluyen **27 fuentes `.tex` parametrizadas**, una por pregunta gráfica, además del script reproducible `assets/tikz/build_tikz_graphs.py`.
- Las gráficas funcionan sin Internet tanto en GitHub Pages como dentro del paquete SCORM 1.2.
- Los ejes están numerados y las regiones relevantes aparecen sombreadas con anotaciones matemáticas precisas.

## v12.0.0 — Prioridad obligatoria a NAS y gráficas GeoGebra rediseñadas

- La máquina debe intentar conquistar primero a **NAS — John Nash** desde **CAR — Carathéodory** mientras NAS siga disponible y la máquina aún no lo posea.
- Se reforzó además un bono estratégico permanente para NAS como territorio-puente.
- Las gráficas asociadas a las preguntas fueron rediseñadas con una apariencia más cercana a GeoGebra: ejes numerados más claros, cuadrícula de mayor calidad, zonas sombreadas mejor definidas, marcadores y anotaciones visuales más precisas.
- Se mejoró el contraste y la legibilidad de los apoyos visuales dentro de la ventana de preguntas.

## v11.9.3 — Gráficas GeoGebra de alta calidad y estrategia de expansión

- Se reemplazaron las gráficas por apoyos visuales tipo GeoGebra de mayor resolución y detalle.
- Cada gráfica ahora es explícitamente alusiva a la pregunta: función, intervalo, método y región relevante.
- Se añadieron diagramas específicos para sumas de Riemann izquierda/derecha, punto medio, áreas con signo, áreas entre curvas, simetría, tiras verticales y horizontales, demanda-oferta y acumulación de tasas.
- La máquina ahora prioriza mejor territorios-puente que abren nuevos frentes. En particular, NAS recibe una prioridad estratégica alta para expandirse hacia nuevos territorios.

## v11.8.9 — Auditoría visible de la máquina

- La máquina elige automáticamente el territorio objetivo.
- Después se abre obligatoriamente la pregunta de auditoría.
- Se muestran la pregunta completa y sus cuatro opciones originales.
- La opción elegida por la máquina queda resaltada y marcada como **Elegida**.
- El jugador debe decidir explícitamente entre **La máquina acierta** y **La máquina se equivoca**.
- La retroalimentación aparece únicamente después del juicio del jugador.

## v11.8.9 — IA territorial estratégica y animación de pensamiento

- La máquina analiza el mapa antes de actuar y muestra una animación visible de “La máquina está pensando…”.
- Siempre elige automáticamente su objetivo; el usuario no puede intervenir durante ese turno.
- Prioriza territorios del estudiante sobre territorios neutrales cuando ambos están disponibles.
- La decisión pondera fronteras propias, presión sobre territorios del estudiante, rutas de expansión y posiciones de estrangulamiento.
- El territorio escogido queda seleccionado, resaltado y bloqueado antes de abrir la auditoría.

# Conquista Integral v11.7 — mapa territorial corregido

Proyecto único y plano, listo para publicarse en **GitHub Pages** y cargarse como **SCORM 1.2 en Brightspace**.

## Correcciones de esta versión

- Se mantienen **58 territorios matemáticos**.
- El continente ahora contiene **52 territorios**.
- Quedan exactamente **6 islas exteriores conquistables**: BAN, TAR, CHA, BRA, LIO y CAR.
- TAY y HUY fueron integrados correctamente al continente para evitar archipiélagos amontonados en el costado izquierdo.
- Todas las islas fueron ampliadas, separadas del continente y distribuidas con margen suficiente para que no se superpongan ni se recorten.
- Cada territorio tiene **un único marcador de estado**, ubicado debajo de su símbolo.
- Se eliminaron marcadores duplicados y se redujo el tamaño de las insignias en zonas estrechas para evitar colisiones.
- Las insignias y sus puntos también funcionan como áreas táctiles/clicables, facilitando la selección en celular y tableta.
- La adyacencia entre continente e islas ahora es bidireccional, por lo que ambos jugadores pueden atacar o recuperar correctamente esos territorios.
- Los cuatro mapas conservan formas continentales diferentes y cuentan con vistas previas actualizadas.
- El encuadre fue ampliado para que ninguna costa, isla o marcador quede fuera de la pantalla.

## Dinámica conservada

- Estudiante en azul y máquina en rojo.
- Territorios neutrales en verde y territorios disputados en dorado.
- Conquista mediante dos respuestas correctas consecutivas.
- Turno de auditoría de las respuestas de la máquina.
- Nota sobre 5.0, informe HTML y comunicación SCORM 1.2 con Brightspace.
- Interfaz adaptable a PC, tableta y celular.

## Uso

### GitHub Pages
Descomprime el ZIP y sube directamente todos los archivos a la raíz del repositorio. No subas una carpeta contenedora adicional.

### Brightspace
Carga el ZIP cerrado como paquete SCORM 1.2. `index.html` e `imsmanifest.xml` se encuentran directamente en la raíz.


## v11.8.9 — MathJax visible HQ

- MathJax SVG cargado localmente desde `mathjax/tex-svg-full.js`.
- Banco completo de 70 preguntas normalizado a TeX explícito.
- Renderizado consistente en preguntas, opciones, pistas y retroalimentación.
- Tamaños matemáticos responsivos para escritorio, tableta y móvil.
- Eliminada la regla CSS que reducía el contenido matemático a `1.05em`.
- Compatible con GitHub Pages y paquete SCORM 1.2 sin depender de CDN.


## Corrección v11.8.9
- Se preservan correctamente las barras invertidas de TeX dentro de las cadenas JavaScript.
- Preguntas, opciones, pistas y retroalimentaciones se renderizan con MathJax SVG local.
- Las fórmulas principales se presentan en modo display, grandes y centradas.
- Se corrigieron fórmulas dañadas, marcadores residuales y notación inconsistente en el banco de 70 preguntas.
- El mismo paquete funciona en GitHub Pages y como SCORM 1.2 en Brightspace.
