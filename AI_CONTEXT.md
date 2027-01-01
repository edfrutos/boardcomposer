# AI Context

Nombre del proyecto: BoardComposer.

## Propósito

Generar, validar, puntuar, comparar y explicar composiciones de corte 2D sobre
material disponible. BoardComposer no impone una única respuesta: presenta
alternativas comprensibles para que el usuario decida.

## Estado actual — 2026-10-15

- Fase de producto: Fase 2 Studio (núcleo usable) + Fase 3 plataforma
  entregada (EP-001…003).
- Core base completado y en evolución controlada (kerf IDE-0020; grain
  IDE-0021; Skyline multipanel IDE-0022; freeze/re-pack IDE-0030).
- Vertical multipanel MaxRects **y** Skyline, con compatibilidad de material
  y espesor, órdenes de panel, retales (ADR-016; inventario IDE-0025) y soluciones
  parciales (piezas omitidas en vez de "sin solución").
- Studio funcional con persistencia versionada y migraciones explícitas
  (ADR-015; v3 metadatos, v4 kerf, v5 grain, v6 remnant), importación de inventario,
  movimiento entre paneles, swap (IDE-0019), lista de corte (IDE-0023),
  etiquetas en plano (IDE-0026), secuencia de sierra (IDE-0027),
  freeze/re-pack (IDE-0030), retales a inventario (IDE-0025) y etiquetas
  de retal (IDE-0033).
- Catálogo de materiales / espesores / precio €/m² / medidas L×A
  (IDE-0028/0029/0031; `~/.boardcomposer/material_catalog.json`;
  **Cmd+Alt+T**). Export/import JSON (IDE-0042 `#655`); sin nube.
  Coste = tableros físicos × precio; no puntúa el solver.
- PDF de plano: papel / márgenes / escala (IDE-0034); default ajustar al
  dibujo. Lista de corte y presupuesto siguen A4.
- Exportar lote de candidatas del ranking (IDE-0035); carpeta con
  `boardcomposer-solution-01…`. EP-002 sigue siendo CLI de proyectos.
- Workspace: sugerir hueco (IDE-0036); **Cmd+Alt+G**; drop inválido por
  solape ajusta al hueco más cercano.
- Exportar: cotas L×A del tablero en plano (IDE-0037; `#647`); SVG/PDF/DXF;
  casilla en diálogo y Preferencias. Default: sí.
- Exportar: calidad raster PNG/JPEG (IDE-0038; `#649`); DPI 36–300 (default 96)
  y calidad JPEG 1–100 (default 90).
- Exportar: trazabilidad en plano (IDE-0039; `#651`) y en lista de corte
  / presupuesto PDF (IDE-0043 `#657`); pie versión / algoritmo / fecha.
  CSV de corte no. Casilla Preferencias. Default: sí.
- Inspector: unidades de Preferencias mm/cm/in (IDE-0040 `#653`) en pieza,
  tablero y métricas de layout; disco / JSON siguen mm.
- Comparador: Largo/Ancho y diffs siguen `prefs.units` (IDE-0047 `#662`).
- Lista de corte / presupuesto PDF: TEXT sigue `prefs.units` (IDE-0048);
  CSV/JSON y área m² siguen mm.
- Inspector de pieza: espesor, rotación 0°/90° y veta (IDE-0046).
- Exportar / Workspace: etiquetas de plano usan `prefs.units` (IDE-0044 `#658`);
  geometría y `$INSUNITS` siguen mm.
- Presupuesto PDF: mano de obra opcional (IDE-0045 `#659`) EUR/h × min/pieza
  en Preferencias; 0 omite; material sigue catálogo EUR/m².
- Exportar DXF: capas por rol (IDE-0041 `#654`) PANELS/PIECES/OFFCUTS/DIMS/SEQ/META.
- Docs: mapa en `docs/README.md`; guía usuario `docs/user/GUIA-RAPIDA.md`;
  UAT visual `uat/studio/CHECKLIST-VISUAL.md`; planificación
  `docs/masterplan/REVIEW-2027-01-01-planificacion.md`.
- Versión de desarrollo: `0.4.5.dev0` (última estable: `0.4.4` /
  `v0.4.4` publicada).
- Preferencias: export/import JSON de taller (IDE-0049 `#664`); sin rutas
  locales ni ventana; fusionar o reemplazar; sin nube.
- Inspector raíz/categoría: conteos, materiales y área (IDE-0050 `#665`).
- Inspector tablero: aprovechamiento de panel (IDE-0051 `#666`).
- Preview canvas al terminar Calcular layout, sin aplicar (IDE-0052 `#667`).
- Material por defecto de taller (IDE-0053 `#671`): tableros y piezas nuevos;
  no va en el `.bcproj`.
- Perfiles nombrados de preferencias, locales (IDE-0054 `#672`).
- Inspector de pieza: área (IDE-0055 `#673`).
- Zoom del Workspace al 100% (IDE-0056; Cmd+Alt+0).
- Copiar texto del Inspector (IDE-0057; Cmd+Alt+I).
- Marca ● de sin guardar en la barra de ruta (IDE-0058).
- Inspector de tablero: área de una hoja (IDE-0059).
- Barra de estado: piezas colocadas / total (IDE-0060).
- Copiar ruta del `.bcproj` (IDE-0061; Cmd+Alt+Shift+C).
- Clic en la etiqueta de zoom vuelve al 100% (IDE-0062).
- Barra de estado: piezas seleccionadas (IDE-0063).
- Copiar medidas L×A de la pieza seleccionada (IDE-0064; Cmd+Alt+Shift+D).
- Barra de estado: kerf del proyecto (IDE-0065).
- Clic en `n sel.` ajusta el encuadre (IDE-0066).
- Clic en el kerf de la barra abre el espesor de sierra (IDE-0067).
- Copiar medidas L×A de un tablero (IDE-0068; Cmd+Alt+Shift+B).
- Barra de estado: tableros físicos (IDE-0069).
- Clic en colocadas/total encuadra las piezas colocadas (IDE-0070).
- Clic en `n tab.` encuadra todos los tableros (IDE-0071; Cmd+0).
- Copiar el espesor de sierra del proyecto (IDE-0072; Cmd+Alt+Shift+K).
- Barra de estado: espesor del tablero enfocado (IDE-0073).
- Clic en el espesor del tablero abre su edición (IDE-0074).
- Copiar el espesor del tablero de la barra (IDE-0075; Cmd+Alt+Shift+T).
- Barra de estado: material del tablero (IDE-0076).
- Copiar el material del tablero de la barra (IDE-0077; Cmd+Alt+Shift+M).
- Clic en el material del tablero abre su edición (IDE-0078 `#702`).
- Barra de estado: piezas omitidas (IDE-0079 `#706`).
- Clic en las piezas omitidas (IDE-0080 `#707`).
- Barra de estado: aprovechamiento del tablero enfocado (IDE-0081).
- Clic en el aprovechamiento selecciona ese tablero (IDE-0082).
- Copiar el aprovechamiento del tablero de la barra (IDE-0083; Cmd+Alt+Shift+U).
- Barra de estado: material libre del tablero enfocado (IDE-0084).
- Copiar el material libre del tablero de la barra (IDE-0085; Cmd+Alt+Shift+F).
- Clic en el material libre selecciona ese tablero (IDE-0086).
- Copiar las piezas colocadas de la barra (IDE-0087; Cmd+Alt+Shift+P).
- Copiar las piezas omitidas de la barra (IDE-0088; Cmd+Alt+Shift+O).
- Copiar los tableros físicos de la barra (IDE-0089; Cmd+Alt+Shift+N).
- Copiar la selección de la barra (IDE-0090; Cmd+Alt+Shift+S).
- Copiar el zoom de la barra (IDE-0091; Cmd+Alt+Shift+Z).
- Barra de estado: retales de la solución seleccionada (IDE-0092 `#724`).
- Copiar los retales de la barra (IDE-0093 `#725`; Cmd+Alt+Shift+R).
- Clic en los retales selecciona su tablero (IDE-0094).
- Barra de estado: índice de la solución seleccionada (IDE-0095).
- Copiar el índice de la solución de la barra (IDE-0096; Cmd+Alt+Shift+L).
- Clic en el índice de la solución pasa a la siguiente (IDE-0097).
- Barra de estado: huecos internos de la solución seleccionada (IDE-0098).
- Copiar los huecos internos de la barra (IDE-0099; Cmd+Alt+Shift+G).
- Clic en los huecos internos selecciona esa solución (IDE-0100).
- Barra de estado: estrategia de la solución seleccionada (IDE-0103).
- Copiar la estrategia de la barra (IDE-0104; Cmd+Alt+Shift+Y).
- Clic en la estrategia selecciona esa solución (IDE-0105 `#742`).
- Barra de estado: piezas de la solución seleccionada (IDE-0106 `#743`).
- Copiar las piezas de la solución (IDE-0107; Cmd+Alt+Shift+J).
- Clic en las piezas selecciona esa solución (IDE-0108).
- Barra de estado: omitidas de la solución seleccionada (IDE-0109).
- Copiar las omitidas de la solución (IDE-0110; Cmd+Alt+Shift+Q).
- Clic en las omitidas selecciona esa solución (IDE-0111).
- Barra de estado: tableros de la solución seleccionada (IDE-0112).
- Copiar los tableros de la solución (IDE-0113; Cmd+Alt+Shift+W).
- Clic en los tableros selecciona esa solución (IDE-0114).
- Barra de estado: puntuación de la solución seleccionada (IDE-0115).
- Copiar la puntuación de la solución (IDE-0116; Cmd+Alt+Shift+V).
- Clic en la puntuación selecciona esa solución (IDE-0117).
- Barra de estado: tablero libre de la solución seleccionada (IDE-0118).
- Copiar el tablero libre de la solución (IDE-0119; Cmd+Alt+Shift+E).
- Clic en el tablero libre selecciona esa solución (IDE-0120).
- Barra de estado: largo total de la solución seleccionada (IDE-0121).
- Copiar el largo total de la solución (IDE-0122; Cmd+Alt+Shift+H).
- Clic en el largo total selecciona esa solución (IDE-0123).
- Barra de estado: ancho total de la solución seleccionada (IDE-0124).
- Copiar el ancho total de la solución (IDE-0125; Cmd+Alt+Shift+X).
- Clic en el ancho total selecciona esa solución (IDE-0126).
- Barra de estado: área usada de la solución seleccionada (IDE-0127).
- Copiar el área usada de la solución (IDE-0128; Cmd+Alt+Shift+A).
- Clic en el área usada selecciona esa solución (IDE-0129).
- Barra de estado: área de retales de la solución seleccionada (IDE-0130).
- Copiar el área de retales de la solución (IDE-0131; Cmd+Alt+Shift+I).
- Clic en el área de retales selecciona esa solución (IDE-0132).
- Barra de estado: área envolvente de la solución seleccionada (IDE-0133).
- Copiar el área envolvente de la solución (IDE-0134; Cmd+Alt+Shift+1).
- Clic en el área envolvente selecciona esa solución (IDE-0135).
- Barra de estado: área de huecos internos de la solución seleccionada (IDE-0136).
- Copiar el área de huecos internos de la solución (IDE-0137; Cmd+Alt+Shift+2).
- Clic en el área de huecos internos selecciona esa solución (IDE-0138).
- Barra de estado: área de tablero libre de la solución seleccionada (IDE-0139).
- Copiar el área de tablero libre de la solución (IDE-0140; Cmd+Alt+Shift+3).
- Clic en el área de tablero libre selecciona esa solución (IDE-0141).
- Barra de estado: área de tableros consumidos de la solución seleccionada (IDE-0142).
- Copiar el área de tableros consumidos de la solución (IDE-0143; Cmd+Alt+Shift+4).
- Clic en el área de tableros consumidos selecciona esa solución (IDE-0144).
- Barra de estado: aprovechamiento de tableros de la solución seleccionada (IDE-0145).
- Copiar el aprovechamiento de tableros de la solución (IDE-0146; Cmd+Alt+Shift+5).
- Clic en el aprovechamiento de tableros selecciona esa solución (IDE-0147).
- Barra de estado: piezas rotadas de la solución seleccionada (IDE-0148).
- Copiar las piezas rotadas de la solución (IDE-0149; Cmd+Alt+Shift+6).
- Clic en las piezas rotadas selecciona esa solución (IDE-0150).
- Barra de estado: piezas sin rotar de la solución seleccionada (IDE-0151).
- Copiar las piezas sin rotar de la solución (IDE-0152; Cmd+Alt+Shift+7).
- Clic en las piezas sin rotar selecciona esa solución (IDE-0153).
- Barra de estado: porcentaje de piezas rotadas de la solución seleccionada (IDE-0154).
- Copiar el porcentaje de piezas rotadas de la solución (IDE-0155; Cmd+Alt+Shift+8).
- Clic en el porcentaje de piezas rotadas selecciona esa solución (IDE-0156).
- Barra de estado: porcentaje de piezas sin rotar de la solución seleccionada (IDE-0157).
- Copiar el porcentaje de piezas sin rotar de la solución (IDE-0158; Cmd+Alt+Shift+9).
- Clic en el porcentaje de piezas sin rotar selecciona esa solución (IDE-0159).
- Barra de estado: aprovechamiento envolvente de la solución seleccionada (IDE-0160).
- Copiar el aprovechamiento envolvente de la solución (IDE-0161; Cmd+Alt+Shift+0).
- Clic en el aprovechamiento envolvente selecciona esa solución (IDE-0162).
- Barra de estado: porcentaje de retales de la solución seleccionada (IDE-0163).
- Copiar el porcentaje de retales de la solución (IDE-0164; Cmd+Alt+Shift+F1).
- Clic en el porcentaje de retales selecciona esa solución (IDE-0165).
- Barra de estado: puntuación de desperdicio de la solución seleccionada (IDE-0166).
- Copiar la puntuación de desperdicio de la solución (IDE-0167; Cmd+Alt+Shift+F2).
- Clic en la puntuación de desperdicio selecciona esa solución (IDE-0168).
- Barra de estado: puntuación de uso de material de la solución seleccionada (IDE-0169).
- Copiar la puntuación de uso de material de la solución (IDE-0170; Cmd+Alt+Shift+F3).
- Clic en la puntuación de uso de material selecciona esa solución (IDE-0171).
- Barra de estado: puntuación de cortes de la solución seleccionada (IDE-0172).
- Copiar la puntuación de cortes de la solución (IDE-0173; Cmd+Alt+Shift+F4).
- Clic en la puntuación de cortes selecciona esa solución (IDE-0174).
- Barra de estado: puntuación de regularidad de la solución seleccionada (IDE-0175).
- Copiar la puntuación de regularidad de la solución (IDE-0176; Cmd+Alt+Shift+F5).
- Clic en la puntuación de regularidad selecciona esa solución (IDE-0177).
- Barra de estado: puntuación de veta de la solución seleccionada (IDE-0178).
- Copiar la puntuación de veta de la solución (IDE-0179; Cmd+Alt+Shift+F6).
- Clic en la puntuación de veta selecciona esa solución (IDE-0180).
- Barra de estado: completitud de la solución seleccionada (IDE-0181).
- Copiar la completitud de la solución (IDE-0182; Cmd+Alt+Shift+F7).
- Clic en la completitud selecciona esa solución (IDE-0183).
- Barra de estado: área del mayor retal de la solución seleccionada (IDE-0184).
- Copiar el área del mayor retal de la solución (IDE-0185; Cmd+Alt+Shift+F8).
- Clic en el área del mayor retal selecciona esa solución (IDE-0186).
- Barra de estado: área del menor retal de la solución seleccionada (IDE-0187).
- Copiar el área del menor retal de la solución (IDE-0188; Cmd+Alt+Shift+F9).
- Clic en el área del menor retal selecciona esa solución (IDE-0189).
- Barra de estado: dimensiones del mayor retal de la solución seleccionada (IDE-0190).
- Copiar las dimensiones del mayor retal de la solución (IDE-0191; Cmd+Alt+Shift+F10).
- Clic en las dimensiones del mayor retal selecciona esa solución (IDE-0192).
- Barra de estado: dimensiones del menor retal de la solución seleccionada (IDE-0193).
- Copiar las dimensiones del menor retal de la solución (IDE-0194; Cmd+Alt+Shift+F11).
- Clic en las dimensiones del menor retal selecciona esa solución (IDE-0195).
- Barra de estado: área media de retales de la solución seleccionada (IDE-0196).
- Copiar el área media de retales de la solución (IDE-0197; Cmd+Alt+Shift+F12).
- Clic en el área media de retales selecciona esa solución (IDE-0198).
- Barra de estado: área mediana de retales de la solución seleccionada (IDE-0199).
- Copiar el área mediana de retales de la solución (IDE-0200; Cmd+Alt+Shift+-).
- Clic en el área mediana de retales selecciona esa solución (IDE-0201).
- Barra de estado: dimensiones del retal de área mediana (IDE-0202).
- Copiar las dimensiones del retal de área mediana (IDE-0203; Cmd+Alt+Shift+=).
- Clic en las dimensiones del retal de área mediana selecciona esa solución (IDE-0204).
- Barra de estado: dimensiones del retal de área media (IDE-0205; `mdds.`/`avgd`).
- Copiar las dimensiones del retal de área media (IDE-0206; Cmd+Alt+Shift+[).
- Clic en las dimensiones del retal de área media selecciona esa solución (IDE-0207).
- Barra de estado: amplitud de áreas de retales (IDE-0208; `ampr.`/`spno`).
- Copiar la amplitud de áreas de retales (IDE-0209; Cmd+Alt+Shift+]).
- Clic en la amplitud de áreas de retales selecciona esa solución (IDE-0210).
- Barra de estado: cuota del mayor retal (IDE-0211; `cmay.`/`lsh`).
- Copiar la cuota del mayor retal (IDE-0212; Cmd+Alt+Shift+\\).
- Clic en la cuota del mayor retal selecciona esa solución (IDE-0213).
- Barra de estado: cuota del menor retal (IDE-0214; `cmen.`/`ssh`).
- Copiar la cuota del menor retal (IDE-0215; Cmd+Alt+Shift+;).
- Clic en la cuota del menor retal selecciona esa solución (IDE-0216).
- Barra de estado: relación de forma del mayor retal (IDE-0217; `relr.`/`aspr`).
- Copiar la relación de forma del mayor retal (IDE-0218; Cmd+Alt+Shift+').
- Clic en la relación de forma del mayor retal selecciona esa solución (IDE-0219).
- Barra de estado: relación de forma del menor retal (IDE-0220; `relm.`/`asps`).
- Copiar la relación de forma del menor retal (IDE-0221; Cmd+Alt+Shift+\`).
- Clic en la relación de forma del menor retal selecciona esa solución (IDE-0222).
- Barra de estado: relación de forma del retal de área mediana (IDE-0223; `reln.`/`aspm`).
- Copiar la relación de forma del retal de área mediana (IDE-0224; Cmd+Alt+Shift+,).
- Clic en la relación de forma del retal de área mediana selecciona esa solución (IDE-0225).
- Barra de estado: relación de forma del retal de área media (IDE-0226; `rela.`/`aspa`).
- Copiar la relación de forma del retal de área media (IDE-0227; Cmd+Alt+Shift+.).
- Clic en la relación de forma del retal de área media selecciona esa solución (IDE-0228).
- Barra de estado: amplitud de relaciones de forma de retales (IDE-0229; `arel.`/`spna`).
- Copiar la amplitud de relaciones de forma de retales (IDE-0230; Cmd+Alt+Shift+/).
- Clic en la amplitud de relaciones de forma selecciona esa solución (IDE-0231).
- Barra de estado: relación de forma media de retales (IDE-0232; `relp.`/`asav`).
- Copiar la relación de forma media de retales (IDE-0233; Cmd+Alt+Shift+?).
- Clic en la relación de forma media selecciona esa solución (IDE-0234).
- Barra de estado: mediana de relaciones de forma de retales (IDE-0235;
  `mrel.`/`mdas`).
- Copiar la mediana de relaciones de forma de retales (IDE-0236;
  Cmd+Alt+Shift+{).
- Clic en la mediana de relaciones de forma selecciona esa solución
  (IDE-0237).
- Barra de estado: desviación típica de relaciones de forma de retales
  (IDE-0238; `drel.`/`sdas`).
- Copiar la desviación típica de relaciones de forma (IDE-0239;
  Cmd+Alt+Shift+}).
- Clic en la desviación típica de relaciones de forma selecciona esa
  solución (IDE-0240).
- Barra de estado: media geométrica de relaciones de forma de retales
  (IDE-0241; `grel.`/`gmas`).
- Copiar la media geométrica de relaciones de forma (IDE-0242;
  Cmd+Alt+Shift+|).
- Clic en la media geométrica de relaciones de forma selecciona esa
  solución (IDE-0243).
- Barra de estado: relación de forma máxima de retales
  (IDE-0244; `xrel.`/`mxas`).
- Copiar la relación de forma máxima (IDE-0245; solo menú, sin atajo).
- Clic en la relación de forma máxima selecciona esa solución
  (IDE-0246).
- Próximo: ola 57 (ciclo `1.0.0.dev0`): métricas en el Inspector
  (IDE-0247), barra reducida a siete indicadores (IDE-0248) y limpieza
  (IDE-0249), en ese orden; no
  añadir más métricas a la barra; IDE-0101 e IDE-0102
  diferidas, sin costes. Bloqueados sin reanudar: DT-0006 C, IDE-0008,
  LLM; piloto DT-0006 D; Issues = 0; eval IDE-0007 cerrada; LLM /
  plugins / C bloqueados. Ops MAS: `0.4.4`/46 pendiente de
  revisión; exprés concedida el 2026-12-31 (**no cancelar el envío**).
  Snapshot: `REVIEW-2027-01-01-planificacion.md`.

## Fuentes de verdad

1. Código y tests vigentes.
2. `docs/masterplan/MASTERPLAN.md`.
3. ADR aceptados en `docs/masterplan/adr/`.
4. Roadmap y backlog del masterplan.
5. Documentación técnica de `docs/`.

## Reglas

- El Core no depende de Studio, Qt, Flask ni IA.
- Toda colocación multipanel usa coordenadas locales y `PanelReference`.
- Mantener compatibilidad de proyectos y formatos cuando sea posible.
- Añadir tests en interfaces públicas antes de ampliar comportamiento.
- Registrar decisiones relevantes mediante ADR/DECISIONS.
- Actualizar CHANGELOG, MASTERPLAN y documentación con cada hito.
- Ejecutar Ruff, type checking y Pytest antes de cerrar un bloque.
