# CHANGELOG — BoardComposer

## Unreleased — 1.0.0.dev0 — 2026-11-26

### Cambiado

- Primer arranque: el idioma de la interfaz sigue el idioma preferido de
  macOS (`QLocale.system().uiLanguages()`); inglés si el sistema no usa
  español ni inglés. Las preferencias guardadas no cambian. Respuesta a
  App Review (Guidelines 4.3 / 4.2.6).
- Versión de distribución MAS `1.0.0` (build `47`); ciclo `1.0.0.dev0`
  sustituye a `0.4.5.dev0`. Nombre de ficha unificado: **BoardComposer
  Studio** (ES/EN).
- Inspector de solución: métricas agrupadas en Resumen, Áreas, Rotación,
  Puntuación y Retales (IDE-0247). Incorpora 41 valores que solo estaban
  en la barra de estado, con nombres completos y el mismo formato. La
  sección Retales no aparece si no hay. **Cmd+Alt+I** copia todo el texto.
  La barra de estado no cambia. Sin bump `.bcproj`; no cambia el solver.
- Copyright (`NSHumanReadableCopyright`) y `organizationName` de Qt pasan
  de «EDF Developer» al *Seller name* de App Store Connect: Eugenio de
  Frutos Sanchez.

### Añadido

- Clic en la relación de forma máxima de retales selecciona esa
  solución (IDE-0246). Cursor mano si está visible. Selecciona
  `solution:{index}` en el explorador; no avanza ni aplica el layout;
  arrastre no. Cierra la quincuagésima sexta ola (0244…0246).
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la relación de forma máxima de retales de la solución
  (IDE-0245; menú Editar, sin atajo). Copia el valor, sin `xrel.` (en
  inglés sin `mxas`). Deshabilitado si la etiqueta está oculta. No
  avanza ni aplica el layout.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: relación de forma máxima de retales (IDE-0244;
  `xrel.` / `mxas`). Máximo de `max(L,A)/min(L,A)` de todos los
  retales: la tira más alargada. Distinta de `relr.` (retal de mayor
  área) y de `arel.` (máximo − mínimo). Oculta si no hay retales.
  `1.00` si todos cuadrados. No sigue las unidades. Cursor flecha.
  Sin clic. Abre la quincuagésima sexta ola (0244…0246).
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la media geométrica de relaciones de forma de retales
  selecciona esa solución (IDE-0243). Cursor mano si está visible.
  Selecciona `solution:{index}` en el explorador; no avanza ni aplica
  el layout; arrastre no. Cierra la quincuagésima quinta ola
  (0241…0243).
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la media geométrica de relaciones de forma de retales de la
  solución (IDE-0242; **Ctrl+Alt+Shift+|**). Copia el valor, sin
  `grel.` (en inglés sin `gmas`). Deshabilitado si la etiqueta está
  oculta. No avanza ni aplica el layout.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: media geométrica de relaciones de forma de retales
  (IDE-0241; `grel.` / `gmas`). Media geométrica de
  `max(L,A)/min(L,A)` de todos los retales. Distinta de `arel.`,
  `relp.`, `mrel.` y `drel.`. Oculta si no hay retales. `1.00` si
  todos cuadrados. No sigue las unidades. Cursor flecha. Sin clic.
  Abre la quincuagésima quinta ola (0241…0243).
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la desviación típica de relaciones de forma de retales
  selecciona esa solución (IDE-0240). Cursor mano si está visible.
  Selecciona `solution:{index}` en el explorador; no avanza ni aplica
  el layout; arrastre no. Cierra la quincuagésima cuarta ola
  (0238…0240).
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la desviación típica de relaciones de forma de retales de la
  solución (IDE-0239; **Ctrl+Alt+Shift+}**). Copia el valor, sin
  `drel.` (en inglés sin `sdas`). Deshabilitado si la etiqueta está
  oculta. No avanza ni aplica el layout.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: desviación típica de relaciones de forma de retales
  (IDE-0238; `drel.` / `sdas`). Desviación típica poblacional de
  `max(L,A)/min(L,A)` de todos los retales. Distinta de `arel.`,
  `relp.` y `mrel.`. Oculta si no hay retales. Con un retal muestra
  `0.00`. No sigue las unidades. Cursor flecha. Sin clic. Abre la
  quincuagésima cuarta ola (0238…0240).
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la mediana de relaciones de forma de retales selecciona esa
  solución (IDE-0237). Cursor mano si está visible. Selecciona
  `solution:{index}` en el explorador; no avanza ni aplica el layout;
  arrastre no. Cierra la quincuagésima tercera ola (0235…0237).
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la mediana de relaciones de forma de retales de la solución
  (IDE-0236; **Ctrl+Alt+Shift+{**). Copia el valor, sin `mrel.`
  (en inglés sin `mdas`). Deshabilitado si la etiqueta está
  oculta. No avanza ni aplica el layout.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: mediana de relaciones de forma de retales
  (IDE-0235; `mrel.` / `mdas`). Mediana de `max(L,A)/min(L,A)` de
  todos los retales (n par → el inferior de los dos centrales).
  Distinta de `reln.`/`aspm` y de `relp.`/`asav`. Oculta si no hay
  retales. `1.00` si todos cuadrados. No sigue las unidades. Cursor
  flecha. Sin clic. Abre la quincuagésima tercera ola (0235…0237).
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la relación de forma media de retales selecciona esa
  solución (IDE-0234). Cursor mano si está visible. Selecciona
  `solution:{index}` en el explorador; no avanza ni aplica el layout;
  arrastre no. Cierra la quincuagésima segunda ola (0233…0234).
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la relación de forma media de retales de la solución
  (IDE-0233; **Ctrl+Alt+Shift+?**). Copia el valor, sin `relp.`
  (en inglés sin `asav`). Deshabilitado si la etiqueta está
  oculta. No avanza ni aplica el layout. Abre la quincuagésima
  segunda ola (0233…0234).
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: relación de forma media de retales
  (IDE-0232; `relp.` / `asav`). Media aritmética de
  `max(L,A)/min(L,A)` de todos los retales. Oculta si no hay retales.
  `1.00` si todos son cuadrados. No sigue las unidades. Distinta de
  `rela.`/`aspa`. Cursor flecha. Sin clic. Cierra la quincuagésima
  primera ola (0229…0232).
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la amplitud de relaciones de forma de retales selecciona esa
  solución (IDE-0231). Cursor mano si está visible. Selecciona
  `solution:{index}` en el explorador; no avanza ni aplica el layout;
  arrastre no. Cierra el trío 0229…0231.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la amplitud de relaciones de forma de retales de la solución
  (IDE-0230; **Ctrl+Alt+Shift+/**). Copia el valor, sin `arel.`
  (en inglés sin `spna`). Deshabilitado si la etiqueta está
  oculta. No avanza ni aplica el layout.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: amplitud de relaciones de forma de retales
  (IDE-0229; `arel.` / `spna`). `max(aspect) − min(aspect)` sobre los
  retales de la solución seleccionada. Oculta si no hay retales. Con un
  retal muestra `0.00`. No sigue las unidades. Distinta de `ampr.`,
  `relr.`, `relm.`, `reln.` y `rela.`. Cursor flecha. Sin clic.
  Sin bump `.bcproj`; no cambia el solver.

### Cambiado

- Docs ciclo (`AI_CONTEXT`, MASTERPLAN, ROADMAP) alineados con `0.4.5.dev0`.

### Documentación

- Snapshot de planificación `REVIEW-2027-01-01-planificacion.md`: abre la ola 57
  (IDE-0247…0249) con el inventario de los 62 indicadores de la barra de
  estado y su reparto entre barra e Inspector.
- Snapshot de planificación `REVIEW-2026-11-23-planificacion.md`:
  ola 55 abierta (0241 🟢 `#929`; 0242 🟡 `#930`; residual 0243);
  Issues = 0; **sin IDE nuevas** (cola no vacía). Ops MAS: `0.4.4`/46
  TestFlight; Review 4.3/4.2.6 respondida 16 nov; esperando Apple.
  `REVIEW-2026-11-21` histórico.

## 0.4.4 — 2026-11-12

## Añadido

- Clic en la relación de forma del retal de área media selecciona esa
  solución (IDE-0228). Cursor mano si está visible. Selecciona
  `solution:{index}` en el explorador; no avanza ni aplica el layout;
  arrastre no. Cierra la quincuagésima ola (0227…0228) y el ciclo `0.4.4`
  con simetría 100% en la barra de estado.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la relación de forma del retal de área media de la solución
  (IDE-0227; **Ctrl+Alt+Shift+.**). Copia el valor, sin `rela.`
  (en inglés sin `aspa`). Deshabilitado si la etiqueta está
  oculta. No avanza ni aplica el layout.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: relación de forma del retal de área media
  (IDE-0226; `rela.` / `aspa`). Mismo retal que `mdds.`: el de área
  más próxima a la media (empate: menor largo y ancho). `1.00` si es
  cuadrado. Oculta si no hay retales. No sigue las unidades. Cursor
  mano si está visible. Cierra la cuadragésima novena ola 0223…0226.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la relación de forma del retal de área mediana selecciona esa
  solución (IDE-0225). Cursor mano si está visible. Selecciona
  `solution:{index}` en el explorador; no avanza ni aplica el layout;
  arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la relación de forma del retal de área mediana de la solución
  (IDE-0224; **Ctrl+Alt+Shift+,**). Copia el valor, sin `reln.`
  (en inglés sin `aspm`). Deshabilitado si la etiqueta está
  oculta. No avanza ni aplica el layout.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: relación de forma del retal de área mediana
  (IDE-0223; `reln.` / `aspm`). Mismo retal que `mdnd.`: orden
  `(área, largo, ancho)`; n impar el del medio, n par el inferior
  de los dos centrales. `1.00` si es cuadrado. Oculta si no hay
  retales. No sigue las unidades. Cursor flecha. Sin clic.
  Abre la cuadragésima novena ola 0223…0226. Sin bump `.bcproj`;
  no cambia el solver.
- Clic en la relación de forma del menor retal selecciona esa
  solución (IDE-0222). Cursor mano si está visible. Selecciona
  `solution:{index}` en el explorador; no avanza ni aplica el layout;
  arrastre no. Cierra la cuadragésima octava ola 0219…0222.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la relación de forma del menor retal de la solución
  (IDE-0221; **Ctrl+Alt+Shift+\`**). Copia el valor, sin `relm.`
  (en inglés sin `asps`). Deshabilitado si la etiqueta está
  oculta. No avanza ni aplica el layout.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: relación de forma del menor retal de la
  solución seleccionada (IDE-0220). `relm. {value}`
  (en inglés `asps {value}`) es el lado largo partido por el
  lado corto del retal de menor área. Empate por largo y ancho,
  como `mind.`. Oculta si no hay retales. Un cuadrado muestra
  `1.00`. No sigue las unidades de Preferencias. Distinta de
  `mind.` y de `relr.`. Cursor flecha. Sin clic.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la relación de forma del mayor retal selecciona esa
  solución (IDE-0219). Cursor mano si está visible. Selecciona
  `solution:{index}` en el explorador; no avanza ni aplica el layout;
  arrastre no. Abre la cuadragésima octava ola 0219…0222.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la relación de forma del mayor retal de la solución
  (IDE-0218; **Ctrl+Alt+Shift+'**). Copia el valor, sin `relr.`
  (en inglés sin `aspr`). Deshabilitado si la etiqueta está
  oculta. No avanza ni aplica el layout.
  Cierra la cuadragésima séptima ola 0215…0218.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: relación de forma del mayor retal de la
  solución seleccionada (IDE-0217). `relr. {value}`
  (en inglés `aspr {value}`) es el lado largo partido por el
  lado corto del retal de mayor área. Empate por largo y ancho,
  como `maxd.`. Oculta si no hay retales. Un cuadrado muestra
  `1.00`. No sigue las unidades de Preferencias. Distinta de
  `maxd.`. Cursor flecha. Sin clic.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la cuota del menor retal selecciona esa solución
  (IDE-0216). Cursor mano si está visible. Selecciona
  `solution:{index}` en el explorador; no avanza ni aplica el layout;
  arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la cuota del menor retal de la solución
  (IDE-0215; **Ctrl+Alt+Shift+;**). Copia el porcentaje,
  sin `cmen.` (en inglés sin `ssh`). Deshabilitado si la
  etiqueta está oculta. No avanza ni aplica el layout.
  Abre la cuadragésima séptima ola 0215…0218.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: cuota del menor retal sobre el área total de
  retales de la solución seleccionada (IDE-0214). `cmen. {value}`
  (en inglés `ssh {value}`) es la menor área partida por la suma.
  Oculta si no hay retales (como `minr.`; distinta de `cmay.`,
  `minr.` y `retár.`). Con un retal se muestra `100.0%`.
  No sigue las unidades de Preferencias. Cursor flecha. Sin clic.
  Cierra la cuadragésima sexta ola 0211…0214.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la cuota del mayor retal selecciona esa solución
  (IDE-0213). Cursor mano si está visible. Selecciona
  `solution:{index}` en el explorador; no avanza ni aplica el layout;
  arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la cuota del mayor retal de la solución
  (IDE-0212; **Ctrl+Alt+Shift+\\**). Copia el porcentaje,
  sin `cmay.` (en inglés sin `lsh`). Deshabilitado si la
  etiqueta está oculta. Con un retal copia `100.0%`. No avanza.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: cuota del mayor retal sobre el área total de
  retales de la solución seleccionada (IDE-0211). `cmay. {value}`
  (en inglés `lsh {value}`) es la mayor área partida por la suma.
  Oculta si no hay retales (como `maxr.`; distinta de `maxr.`,
  `retár.`, `ret%` y `ampr.`). Con un retal se muestra `100.0%`.
  No sigue las unidades de Preferencias. Cursor flecha. Sin clic.
  Abre la cuadragésima sexta ola 0211…0214 (0212 copiar,
  Ctrl+Alt+Shift y barra invertida; 0213 clic; 0214 cuota del
  menor retal `cmen.`/`ssh`).
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la amplitud de áreas de retales selecciona esa
  solución (IDE-0210). Cursor mano si está visible. Selecciona
  `solution:{index}` en el explorador; no avanza ni aplica el layout;
  arrastre no. Cierra la cuadragésima quinta ola 0207…0210.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la amplitud de áreas de retales de la solución
  (IDE-0209; **Ctrl+Alt+Shift+]**). Copia el área con unidad,
  sin `ampr.` (en inglés sin `spno`). Deshabilitado si la
  etiqueta está oculta. Con un retal copia `0`. No avanza.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: amplitud de áreas de retales de la solución
  seleccionada (IDE-0208). `ampr. {area}` (en inglés `spno {area}`)
  es la mayor área de retal menos la menor. Oculta si no hay
  retales (como `n ret.`; distinta de `maxr.`, `minr.` y `retár.`).
  Con un solo retal se muestra `0`. Cursor flecha. Sin clic.
  Sigue las unidades de Preferencias.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en las dimensiones del retal de área media selecciona esa
  solución (IDE-0207). Cursor mano si está visible. Selecciona
  `solution:{index}` en el explorador; no avanza ni aplica el layout;
  arrastre no.
  Abre la cuadragésima quinta ola 0207…0210 (0208 amplitud de áreas
  `ampr.`/`spno`; 0209 copiar; 0210 clic).
  Sin bump `.bcproj`; no cambia el solver.
- Copiar las dimensiones del retal de área media
  (IDE-0206; **Ctrl+Alt+Shift+[**). Copia el L×A con unidad,
  sin `mdds.`. Deshabilitado si la etiqueta está oculta. No
  avanza. Sigue las unidades de Preferencias.
  Cierra la cuadragésima cuarta ola 0203…0206.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: dimensiones del retal de área media
  (IDE-0205). `mdds. {size}` (en inglés `avgd {size}`) vía
  `_format_size` del retal cuya área está más próxima a la media
  (empate: menor largo y, si persiste, menor ancho). Oculta si no
  hay retales (como `n ret.` y `medr.`; distinta de `medr.`,
  `mdnd.`, `maxd.` y `mind.`). Cursor flecha. Sin clic. Sigue las
  unidades de Preferencias.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en las dimensiones del retal de área mediana selecciona esa
  solución (IDE-0204). Cursor mano si está visible. Selecciona
  `solution:{index}` en el explorador; no avanza ni aplica el layout;
  arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar las dimensiones del retal de área mediana
  (IDE-0203; **Ctrl+Alt+Shift+=**). Copia el L×A con unidad,
  sin `mdnd.`. Deshabilitado si la etiqueta está oculta. No
  avanza. Sigue las unidades de Preferencias.
  Abre la cuadragésima cuarta ola 0203…0206 (0204 clic mdnd.;
  0205/0206 dimensiones del retal de área media).
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: dimensiones del retal de área mediana
  (IDE-0202). `mdnd. {size}` (en inglés `medd {size}`) vía
  `_format_size` del retal de área mediana (orden área, largo,
  ancho; n impar → medio; n par → el inferior de los dos
  centrales). Oculta si no hay retales (como `n ret.` y `mdnr.`;
  distinta de `mdnr.`, `maxd.` y `mind.`). Cursor flecha. Sin
  clic. Sigue las unidades de Preferencias.
  Cierra la cuadragésima tercera ola 0199…0202.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el área mediana de retales selecciona esa solución
  (IDE-0201). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el área mediana de retales de la solución
  (IDE-0200; **Ctrl+Alt+Shift+-**). Copia el área con unidad,
  sin `mdnr.`. Deshabilitado si la etiqueta está oculta. No
  avanza. Sigue las unidades de Preferencias.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: área mediana de retales de la solución
  seleccionada (IDE-0199). `mdnr. {area}` (en inglés `medo {area}`)
  mediana de las áreas de retales. Oculta si no hay retales
  (como `n ret.` y `medr.`; distinta de `medr.`, `minr.`, `maxr.`
  y `retár.`). Cursor flecha. Sin clic. Sigue las unidades
  de Preferencias.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el área media de retales selecciona esa solución
  (IDE-0198). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no.
  Cierra la cuadragésima segunda ola 0195…0198.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el área media de retales de la solución
  (IDE-0197; **Ctrl+Alt+Shift+F12**). Copia el área con unidad,
  sin `medr.`. Deshabilitado si la etiqueta está oculta. No
  avanza. Sigue las unidades de Preferencias.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: área media de retales de la solución
  seleccionada (IDE-0196). `medr. {area}` (en inglés `avgo {area}`)
  media de las áreas de retales. Oculta si no hay retales
  (como `n ret.` y `minr.`; distinta de `minr.`, `maxr.`,
  `retár.` y `ret%`). Cursor flecha. Sin clic. Sigue las unidades
  de Preferencias.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en las dimensiones del menor retal selecciona esa solución
  (IDE-0195). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no.
  Abre la cuadragésima segunda ola 0195…0198.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar las dimensiones del menor retal de la solución
  (IDE-0194; **Ctrl+Alt+Shift+F11**). Copia el L×A con unidad,
  sin `mind.`. Deshabilitado si la etiqueta está oculta. No
  avanza. Sigue las unidades de Preferencias.
  Cierra la cuadragésima primera ola 0191…0194.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: dimensiones del menor retal de la solución
  seleccionada (IDE-0193). `mind. {size}` (en inglés `mind {size}`)
  desde `_format_size` del retal de menor área. Oculta si no hay
  retales (como `n ret.` y `minr.`; distinta de `minr.`, `maxd.`,
  `retár.` y `ret%`). Cursor flecha. Sin clic. Sigue las unidades
  de Preferencias.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en las dimensiones del mayor retal selecciona esa solución
  (IDE-0192). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar las dimensiones del mayor retal de la solución
  (IDE-0191; **Ctrl+Alt+Shift+F10**). Copia el L×A con unidad,
  sin `maxd.`. Deshabilitado si la etiqueta está oculta. No
  avanza. Sigue las unidades de Preferencias.
  Abre la cuadragésima primera ola 0191…0194.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: dimensiones del mayor retal de la solución
  seleccionada (IDE-0190). `maxd. {size}` (en inglés `maxd {size}`)
  desde `_format_size` del retal de mayor área. Oculta si no hay
  retales (como `n ret.` y `maxr.`; distinta de `maxr.`, `minr.`,
  `retár.` y `ret%`). Cursor flecha. Sin clic. Sigue las unidades
  de Preferencias. Cierra la cuadragésima ola 0187…0190.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el área del menor retal selecciona esa solución
  (IDE-0189). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el área del menor retal de la solución (IDE-0188;
  **Ctrl+Alt+Shift+F9**). Copia el área con unidad, sin
  `minr.`. Deshabilitado si la etiqueta está oculta. No
  avanza. Sigue las unidades de Preferencias.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: área del menor retal de la solución
  seleccionada (IDE-0187). `minr. {area}` (en inglés `mino {area}`)
  desde `_format_area(min(offcut.area_mm2))`. Oculta si no hay
  retales (como `n ret.` y `maxr.`; distinta de `maxr.`, `retár.`
  y `ret%`). Cursor flecha. Sin clic. Sigue las unidades de
  Preferencias. Abre la cuadragésima ola 0187…0190.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el área del mayor retal selecciona esa solución
  (IDE-0186). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no.
  Cierra la trigésima novena ola 0183…0186.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el área del mayor retal de la solución (IDE-0185;
  **Ctrl+Alt+Shift+F8**). Copia el área con unidad, sin
  `maxr.`. Deshabilitado si la etiqueta está oculta. No
  avanza. Sigue las unidades de Preferencias.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: área del mayor retal de la solución
  seleccionada (IDE-0184). `maxr. {area}` (en inglés `maxo {area}`)
  desde `_format_area(max(offcut.area_mm2))`. Oculta si no hay
  retales (como `n ret.`; distinta de `retár.` y `ret%`). Cursor
  flecha. Sin clic. Sigue las unidades de Preferencias.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la completitud selecciona esa solución
  (IDE-0183). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no.
  Abre la trigésima novena ola 0183…0186.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la completitud de la solución (IDE-0182;
  **Ctrl+Alt+Shift+F7**). Copia el valor (`sí`, `no` / `yes`, `no`), sin
  `comp.`. Deshabilitado si la etiqueta está oculta. No
  avanza. Cierra la trigésima octava ola 0179…0182.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: completitud de la solución seleccionada
  (IDE-0181). `comp. {value}` (en inglés `full {value}`) desde
  `solution.is_complete` (`sí`/`yes` o `no`). La misma visibilidad
  que el índice (distinto de `fuera`). Cursor flecha. Sin clic.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la puntuación de veta selecciona esa solución
  (IDE-0180). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la puntuación de veta de la solución (IDE-0179;
  **Ctrl+Alt+Shift+F6**). Copia el valor (`0.00`, `0.40`), sin
  `ptsv.`. Deshabilitado si la etiqueta está oculta. No
  avanza.
  Abre la trigésima octava ola 0179…0182.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: puntuación de veta de la solución
  seleccionada (IDE-0178). `ptsv. {value}` (en inglés `ptsg {value}`)
  desde `f"{solution.score.grain_score:.2f}"`. La misma
  visibilidad que el índice (distinto de `pts.`, `ptsh.`, `ptsu.`,
  `ptsc.` y `ptsr.`). `0.00` se muestra. Cursor flecha. Sin clic.
  Cierra la trigésima séptima ola 0175…0178.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la puntuación de regularidad selecciona esa solución
  (IDE-0177). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la puntuación de regularidad de la solución (IDE-0176;
  **Ctrl+Alt+Shift+F5**). Copia el valor (`0.00`, `0.40`), sin
  `ptsr.`. Deshabilitado si la etiqueta está oculta. No
  avanza.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: puntuación de regularidad de la solución
  seleccionada (IDE-0175). `ptsr. {value}` (en inglés `ptsr {value}`)
  desde `f"{solution.score.regularity_score:.2f}"`. La misma
  visibilidad que el índice (distinto de `pts.`, `ptsh.`, `ptsu.` y
  `ptsc.`). `0.00` se muestra. Cursor flecha. Sin clic.
  Abre la trigésima séptima ola 0175…0178.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la puntuación de cortes selecciona esa solución
  (IDE-0174). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no.
  Cierra la trigésima sexta ola 0171…0174.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la puntuación de cortes de la solución (IDE-0173;
  **Ctrl+Alt+Shift+F4**). Copia el valor (`0.00`, `0.75`), sin
  `ptsc.`. Deshabilitado si la etiqueta está oculta. No
  avanza.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: puntuación de cortes de la solución
  seleccionada (IDE-0172). `ptsc. {value}` (en inglés `ptsc {value}`)
  desde `f"{solution.score.cuts_score:.2f}"`. La misma
  visibilidad que el índice (distinto de `pts.`, `ptsh.` y `ptsu.`).
  `0.00` se muestra. Cursor flecha. Sin clic.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la puntuación de uso de material selecciona esa solución
  (IDE-0171). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no.
  Abre la trigésima sexta ola 0171…0174.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la puntuación de uso de material de la solución (IDE-0170;
  **Ctrl+Alt+Shift+F3**). Copia el valor (`0.00`, `0.25`), sin
  `ptsu.`. Deshabilitado si la etiqueta está oculta. No
  avanza. Cierra la trigésima quinta ola 0167…0170.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: puntuación de uso de material de la solución
  seleccionada (IDE-0169). `ptsu. {value}` (en inglés `ptsu {value}`)
  desde `f"{solution.score.material_usage_score:.2f}"`. La misma
  visibilidad que el índice (distinto de `pts.` y `ptsh.`). `0.00` se
  muestra. Cursor flecha. Sin clic.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la puntuación de desperdicio selecciona esa solución (IDE-0168).
  Cursor mano si está visible. Selecciona `solution:{index}` en el
  explorador; no avanza ni aplica el layout; arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la puntuación de desperdicio de la solución (IDE-0167;
  **Ctrl+Alt+Shift+F2**). Copia el valor (`0.00`, `0.50`), sin
  `ptsh.` ni `ptsw`. Deshabilitado si la etiqueta está oculta. No
  avanza. Abre la trigésima quinta ola 0167…0170.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: puntuación de desperdicio de la solución
  seleccionada (IDE-0166). `ptsh. {value}` (en inglés `ptsw {value}`)
  desde `f"{solution.score.waste_score:.2f}"`. La misma visibilidad que
  el índice (distinto de `pts.`). `0.00` se muestra. Cursor flecha. Sin
  clic. Cierra la trigésima cuarta ola 0163…0166.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el porcentaje de retales selecciona esa solución (IDE-0165).
  Cursor mano si está visible. Selecciona `solution:{index}` en el
  explorador; no avanza ni aplica el layout; arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el porcentaje de retales de la solución (IDE-0164;
  **Ctrl+Alt+Shift+F1**). Copia el porcentaje (`0.0%`, `4.0%`), sin
  `ret%` ni `off%`. Deshabilitado si la etiqueta está oculta. No avanza.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: porcentaje de retales de la solución seleccionada
  (IDE-0163). `ret% {value}` (en inglés `off% {value}`) desde
  `f"{services.layout.board_offcut_ratio(solution):.1%}"`. La misma
  visibilidad que el índice (distinto de `n ret.` y `retár.`). `0.0%`
  se muestra. Cursor flecha. Sin clic. Abre la trigésima cuarta ola
  0163…0166.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el aprovechamiento envolvente selecciona esa solución
  (IDE-0162). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no. Cierra
  la trigésima tercera ola 0159…0162.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el aprovechamiento envolvente de la solución (IDE-0161;
  **Ctrl+Alt+Shift+0**). Copia el porcentaje (`0.0%`, `50.0%`), sin
  `env%` ni `bnd%`. Deshabilitado si la etiqueta está oculta. No avanza.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: aprovechamiento envolvente de la solución
  seleccionada (IDE-0160). `env% {value}` (en inglés `bnd% {value}`)
  desde `1.0 - solution.waste_ratio` (`0.0%` si no hay envolvente).
  La misma visibilidad que el índice (distinto de `aprv.` y `uso`).
  `0.0%` se muestra. Cursor flecha. Sin clic.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el porcentaje de piezas sin rotar selecciona esa solución
  (IDE-0159). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no. Abre la
  trigésima tercera ola 0159…0162.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el porcentaje de piezas sin rotar de la solución (IDE-0158;
  **Ctrl+Alt+Shift+9**). Copia el porcentaje (`0.0%`, `75.0%`), sin
  `nrot%` ni `unrot%`. Deshabilitado si la etiqueta está oculta. No
  avanza. Cierra la trigésima segunda ola 0155…0158.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: porcentaje de piezas sin rotar de la solución
  seleccionada (IDE-0157). `nrot% {value}` (en inglés `unrot% {value}`)
  desde `unrotated / len(placements)` (`0.0%` si no hay colocadas).
  La misma visibilidad que el índice (distinto de `nrot. {n}`). `0.0%`
  se muestra. Cursor flecha. Sin clic.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el porcentaje de piezas rotadas selecciona esa solución
  (IDE-0156). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el porcentaje de piezas rotadas de la solución (IDE-0155;
  **Ctrl+Alt+Shift+8**). Copia el porcentaje (`0.0%`, `50.0%`), sin
  `rot%`. Deshabilitado si la etiqueta está oculta. No avanza.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: porcentaje de piezas rotadas de la solución
  seleccionada (IDE-0154). `rot% {value}` (en inglés `rot% {value}`)
  desde `rotated / len(placements)` (`0.0%` si no hay colocadas).
  La misma visibilidad que el índice (distinto de `rot. {n}`). `0.0%`
  se muestra. Cursor flecha. Sin clic. Cierra la trigésima primera ola
  0151…0154.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en las piezas sin rotar selecciona esa solución (IDE-0153).
  Cursor mano si está visible. Selecciona `solution:{index}` en el
  explorador; no avanza ni aplica el layout; arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar las piezas sin rotar de la solución (IDE-0152;
  **Ctrl+Alt+Shift+7**). Copia el número (`0`, `2`), sin `nrot.` ni
  `unrot`. Deshabilitado si la etiqueta está oculta. No avanza.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: piezas sin rotar de la solución seleccionada
  (IDE-0151). `nrot. {n}` (en inglés `unrot {n}`) desde
  `sum(1 for p in solution.placements if not p.rotated)`. La misma
  visibilidad que el índice (distinto de `rot. {n}`). `0` se muestra.
  Cursor flecha. Sin clic. Abre la trigésima primera ola 0151…0154.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en las piezas rotadas selecciona esa solución (IDE-0150).
  Cursor mano si está visible. Selecciona `solution:{index}` en el
  explorador; no avanza ni aplica el layout; arrastre no. Cierra la
  trigésima ola 0147…0150.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar las piezas rotadas de la solución (IDE-0149;
  **Ctrl+Alt+Shift+6**). Copia el número (`0`, `2`), sin `rot.` ni
  `rot`. Deshabilitado si la etiqueta está oculta. No avanza.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: piezas rotadas de la solución seleccionada
  (IDE-0148). `rot. {n}` (en inglés `rot {n}`) desde
  `sum(1 for p in solution.placements if p.rotated)`. La misma
  visibilidad que el índice (distinto de `n pza`). `0` se muestra.
  Cursor flecha. Sin clic.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el aprovechamiento de tableros selecciona esa solución
  (IDE-0147). Cursor mano si está visible. Selecciona `solution:{index}`
  en el explorador; no avanza ni aplica el layout; arrastre no. Abre la
  trigésima ola 0147…0150.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el aprovechamiento de tableros de la solución (IDE-0146;
  **Ctrl+Alt+Shift+5**). Copia el porcentaje (`0.0%`, `24.0%`), sin
  `aprv.` ni `util.`. Deshabilitado si la etiqueta está oculta. No
  avanza. Cierra la vigesimonovena ola 0143…0146.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: aprovechamiento de tableros de la solución
  seleccionada (IDE-0145). `aprv. {value}` (en inglés `util. {value}`)
  desde `f"{services.layout.board_utilization_ratio(solution):.1%}"`.
  La misma visibilidad que el índice (distinto de `uso`). `0.0%` se
  muestra. Cursor flecha. Sin clic.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el área de tableros consumidos selecciona esa solución (IDE-0144).
  Cursor mano si está visible. Selecciona `solution:{index}` en el
  explorador; no avanza ni aplica el layout; arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el área de tableros consumidos de la solución (IDE-0143;
  **Ctrl+Alt+Shift+4**). Copia el área con unidad (`0 mm²`, `500000 mm²`,
  `5000 cm²`), sin `panár.` ni `pnlar.`. Deshabilitado si la etiqueta
  está oculta. No avanza. Abre la vigesimonovena ola 0143…0146.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: área de tableros consumidos de la solución seleccionada
  (IDE-0142). `panár. {area}` (en inglés `pnlar. {area}`) desde
  `_format_area(services.layout.board_total_area_mm2(solution))`. La
  misma visibilidad que el índice (distinto de `pan. {n}`). `0 mm²` se
  muestra. Sigue las unidades de Preferencias. Cursor flecha. Sin clic.
  Cierra la vigesimoctava ola 0139…0142.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el área de tablero libre selecciona esa solución (IDE-0141).
  Cursor mano si está visible. Selecciona `solution:{index}` en el
  explorador; no avanza ni aplica el layout; arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el área de tablero libre de la solución (IDE-0140;
  **Ctrl+Alt+Shift+3**). Copia el área con unidad (`0 mm²`, `380000 mm²`,
  `3800 cm²`), sin `sbrár.` ni `remar.`. Deshabilitado si la etiqueta
  está oculta. No avanza.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: área de tablero libre de la solución seleccionada
  (IDE-0139). `sbrár. {area}` (en inglés `remar. {area}`) desde
  `_format_area(services.layout.board_waste_area_mm2(solution))`. La
  misma visibilidad que el índice (distinto de `sbr. n%`). `0 mm²` se
  muestra. Sigue las unidades de Preferencias. Cursor flecha. Sin clic.
  Abre la vigesimoctava ola 0139…0142.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el área de huecos internos selecciona esa solución (IDE-0138).
  Cursor mano si está visible. Selecciona `solution:{index}` en el
  explorador; no avanza ni aplica el layout; arrastre no. Cierra la
  vigesimoséptima ola 0135…0138.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el área de huecos internos de la solución (IDE-0137;
  **Ctrl+Alt+Shift+2**). Copia el área con unidad (`0 mm²`, `30000 mm²`,
  `300 cm²`), sin `hueár.` ni `gapar.`. Deshabilitado si la etiqueta
  está oculta. No avanza.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: área de huecos internos de la solución seleccionada
  (IDE-0136). `hueár. {area}` (en inglés `gapar. {area}`) desde
  `_format_area(solution.waste_area_mm2)`. La misma visibilidad que el
  índice (distinto de `hueco n%`). `0 mm²` se muestra. Sigue las
  unidades de Preferencias. Cursor flecha. Sin clic.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el área envolvente selecciona esa solución (IDE-0135).
  Cursor mano si está visible. Selecciona `solution:{index}` en el
  explorador; no avanza ni aplica el layout; arrastre no. Abre la
  vigesimoséptima ola 0135…0138.
  Sin bump `.bcproj`; no cambia el solver.

## Documentación

- Snapshot de planificación `REVIEW-2026-11-12-planificacion.md`:
  IDE-0223…0226 🟢 `#886`/`#888`/`#889`/`#890`; cola vacía + Issues = 0 →
  **nueva ola** IDE-0227…0228 🔵 (quincuagésima; IDs de `#891`; tip
  fuera de `main`; luego corte `0.4.4`). `#887` /
  `REVIEW-2026-11-11` queda histórico.
- Snapshot de planificación `REVIEW-2026-11-11-planificacion.md`:
  IDE-0219…0222 🟢 `#882`/`#883`/`#884`/`#885`; residual IDE-0223 🟡
  `#886` + IDE-0224…0226 🔵 (cuadragésima novena; IDs de `#886`);
  Issues = 0; **sin IDE nuevas** del cron (cola no vacía). `#881` /
  `REVIEW-2026-11-10` queda histórico.
- Snapshot de planificación `REVIEW-2026-11-10-planificacion.md`:
  IDE-0216…0218 🟢 `#878`/`#879`/`#880`; cola vacía + Issues = 0 →
  **nueva ola** IDE-0219…0222 🔵 (cuadragésima octava; clic `relr.` →
  `relm.`/`asps` show/copy/click). `#877` / `REVIEW-2026-11-09`
  queda histórico.
- Snapshot de planificación `REVIEW-2026-11-09-planificacion.md`:
  IDE-0212…0215 🟢 `#872`/`#874`/`#875`/`#876`; residual IDE-0216…0218
  🔵 (cuadragésima séptima ola); Issues = 0; PRs abiertos = 0;
  **sin IDE nuevas** del cron (IDs ya fijados). `#873` /
  `REVIEW-2026-11-08` queda histórico.
- Snapshot de planificación `REVIEW-2026-11-08-planificacion.md`:
  IDE-0208…0211 🟢 `#866`/`#868`/`#869`/`#870`; residual IDE-0212 🟡
  `#872` + IDE-0213…0214 🔵 (cuadragésima sexta ola); Issues = 0;
  **sin IDE nuevas** del cron (IDs ya fijados). `#871` /
  `REVIEW-2026-11-07` queda histórico.
- Snapshot de planificación `REVIEW-2026-11-07-planificacion.md`:
  IDE-0208…0211 🟢 `#866`/`#868`/`#869`/`#870`; residual IDE-0212…0214
  🔵 (cuadragésima sexta ola); Issues = 0; PRs abiertos = 0;
  **sin IDE nuevas** del cron (IDs ya fijados). `#867` /
  `REVIEW-2026-11-06` queda histórico.
- Snapshot de planificación `REVIEW-2026-11-06-planificacion.md`:
  IDE-0199…0207 🟢 `#857`…`#865`; producto `#866` IDE-0208 🟡 +
  IDE-0209…0210 🔵 (cuadragésima quinta ola); Issues = 0;
  **sin IDE nuevas** del cron (IDs ya fijados). `#856` /
  `REVIEW-2026-11-05` queda histórico.
- Snapshot de planificación `REVIEW-2026-11-05-planificacion.md`:
  IDE-0195…0198 🟢 `#850`/`#852`/`#853`/`#855`; cola vacía + Issues = 0 →
  cuadragésima tercera ola IDE-0199…0202 🔵 (área mediana `mdnr.`/`medo`
  show/copy/clic + dimensiones `mdnd.`/`medd`). `#854` /
  `REVIEW-2026-11-04` queda histórico.
- Snapshot de planificación `REVIEW-2026-11-01-planificacion.md`:
  IDE-0185…0187 🟢 `#838`/`#840`/`#841`; producto `#842` IDE-0188 🟡 +
  IDE-0189…0190 🔵 (cuadragésima ola); Issues = 0;
  **sin IDE nuevas** del cron (IDs ya fijados). `#839` /
  `REVIEW-2026-10-31` queda histórico.
- Snapshot de planificación `REVIEW-2026-10-31-planificacion.md`:
  IDE-0181…0184 🟢 `#833`…`#837`; producto `#838` IDE-0185 🟡 +
  IDE-0186 🔵 (trigésima novena ola); Issues = 0;
  **sin IDE nuevas** del cron (IDs ya fijados). `#834` /
  `REVIEW-2026-10-30` queda histórico.
- Snapshot de planificación `REVIEW-2026-10-30-planificacion.md`:
  IDE-0171…0180 🟢 `#822`…`#832`; producto `#833` IDE-0181 🟡 +
  IDE-0182 🔵 (trigésima octava ola); Issues = 0;
  **sin IDE nuevas** del cron (IDs ya fijados). `#823` /
  `REVIEW-2026-10-29` queda histórico.
- Snapshot de planificación `REVIEW-2026-10-29-planificacion.md`:
  IDE-0165…0170 🟢 `#816`…`#821`; producto `#822` IDE-0171 🟡 abre
  trigésima sexta ola 0171…0174 (0172…0174 🔵); Issues = 0;
  **sin IDE nuevas** del cron (IDs ya fijados por `#822`). `#815` /
  `REVIEW-2026-10-28` queda histórico.
- Snapshot de planificación `REVIEW-2026-10-28-planificacion.md`:
  IDE-0159…0164 🟢 `#808`…`#814`; residual IDE-0165…0166 🔵
  (trigésima cuarta ola); Issues = 0; **sin IDE nuevas** del cron
  (IDs ya fijados por `#813`). `#809` / `REVIEW-2026-10-27` queda
  histórico.
- Snapshot de planificación `REVIEW-2026-10-27-planificacion.md`:
  IDE-0155…0158 🟢 `#804`…`#807`; producto `#808` IDE-0159 🟡 abre
  trigésima tercera ola 0159…0162 (0160…0162 🔵); Issues = 0;
  **sin IDE nuevas** del cron (IDs ya fijados). `#803` /
  `REVIEW-2026-10-26` queda histórico.
- Snapshot de planificación `REVIEW-2026-10-26-planificacion.md`:
  IDE-0149…0154 🟢 `#796`…`#802`; cola vacía + Issues = 0 →
  trigésima segunda ola IDE-0155…0158 🔵 (copy/clic `rot%` +
  show/copy `nrot%`). `#797` / `REVIEW-2026-10-25` queda histórico.
- Snapshot de planificación `REVIEW-2026-10-25-planificacion.md`:
  IDE-0140…0148 🟢 `#787`…`#795`; producto `#796` IDE-0149 🟡;
  residual IDE-0150 🔵 (trigésima ola); Issues = 0; **sin IDE nuevas**.
  `#786` / `REVIEW-2026-10-24` queda histórico.
- Snapshot de planificación `REVIEW-2026-10-24-planificacion.md`:
  IDE-0139 🟢 `#784`; residual IDE-0140…0142 🔵 (vigesimoctava ola);
  Issues = 0; **sin IDE nuevas**. `#785` / `REVIEW-2026-10-23` queda
  histórico.
- Snapshot de planificación `REVIEW-2026-10-23-planificacion.md`:
  IDE-0137/0138 🟢 `#782`/`#783`; producto `#784` abre
  vigesimoctava ola IDE-0139…0142 (0139 🟡; 0140…0142 🔵);
  Issues = 0; **sin IDE nuevas** del cron (IDs ya fijados).
  `#781` / `REVIEW-2026-10-22` queda histórico.
- Snapshot de planificación `REVIEW-2026-10-22-planificacion.md`:
  IDE-0135/0136 🟢 `#779`/`#780`; residual IDE-0137…0138 🔵
  (vigesimoséptima ola); Issues = 0; **sin IDE nuevas**.
  `#778` / `REVIEW-2026-10-21` queda histórico.
- Snapshot de planificación `REVIEW-2026-10-21-planificacion.md`:
  IDE-0132…0134 🟢 `#775`…`#777`; cola vacía + Issues = 0 →
  vigesimoséptima ola IDE-0135…0138 🔵 (clic envolvente + área
  huecos `waste_area_mm2`). `#774` / `REVIEW-2026-10-20` queda histórico.
- Snapshot de planificación `REVIEW-2026-10-20-planificacion.md`:
  sin merges de producto desde `#772`; residual IDE-0132…0134 🔵
  (vigesimosexta ola); Issues = 0; **sin IDE nuevas**.
  `#773` / `REVIEW-2026-10-19` queda histórico.
- Snapshot de planificación `REVIEW-2026-10-19-planificacion.md`:
  IDE-0127…0130 🟢 `#768`…`#771`; IDE-0131 🟢 `#772`; residual
  IDE-0132…0134 🔵 (vigesimosexta ola); Issues = 0; **sin IDE nuevas**.
  `#767` / `REVIEW-2026-10-18` queda histórico.
- Snapshot de planificación `REVIEW-2026-10-18-planificacion.md`:
  IDE-0121…0126 🟢 `#761`…`#766`; cola vacía + Issues = 0 →
  vigesimoquinta ola IDE-0127…0130 🔵 (área usada + área retales).
  `#760` / `REVIEW-2026-10-17` queda histórico.
- Snapshot de planificación `REVIEW-2026-10-17-planificacion.md`:
  IDE-0120 🟢 `#759`; cola residual IDE-0121…0122 🔵; Issues = 0;
  sin IDE nuevas. Hueco `#749` / 2026-10-16 cubierto como histórico.

## Corregido

- Cambiar de tema ya no sustituye el estilo Fusion si ya está activo.
  En CI offscreen eso borraba el estilo con widgets vivos y el test
  acababa en segfault (139). La hoja nueva se instala vaciando el
  proxy y creando otro: repulir el proxy vivo superaba el timeout.
  Un índice de solución fuera de rango ya no lanza IndexError al
  repintar: el filtro de eventos leía esa solución.
- Preferencias ya no desborda el alto de la pantalla. Los grupos
  desplazan; OK, Cancelar y Restaurar quedan visibles.

## Añadido2

- Copiar el área envolvente de la solución (IDE-0134; **Ctrl+Alt+Shift+1**).
  Copia el área con unidad (`0 mm²`, `60000 mm²`, `600 cm²`), sin
  `env.` ni `bnd.`. Deshabilitado si la etiqueta está oculta. No
  avanza. Cierra la vigesimosexta ola 0131…0134.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: área envolvente de la solución seleccionada
  (IDE-0133). `env. {area}` (en inglés `bnd. {area}`) desde
  `_format_area(solution.bounding_area_mm2)`. La misma visibilidad
  que el índice. `0 mm²` se muestra. Sigue las unidades de
  Preferencias. Cursor flecha. Sin clic.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el área de retales selecciona esa solución (IDE-0132).
  Cursor mano si está visible. Selecciona `solution:{index}` en el
  explorador; no avanza ni aplica el layout; arrastre no.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el área de retales de la solución (IDE-0131; **Ctrl+Alt+Shift+I**).
  Copia el área con unidad (`0 mm²`, `20000 mm²`, `200 cm²`), sin
  `retár.` ni `offar.`. Deshabilitado si la etiqueta está oculta. No
  avanza. Abre la vigesimosexta ola 0131…0134.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: área de retales de la solución seleccionada
  (IDE-0130). `retár. {area}` (en inglés `offar. {area}`) desde
  `_format_area(solution.total_offcut_area_mm2)`. La misma visibilidad
  que el índice (distinto de `n ret.`). `0 mm²` se muestra. Sigue las
  unidades de Preferencias. Cursor flecha. Sin clic. Cierra la
  vigesimoquinta ola 0127…0130 (`#771`).
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el área usada selecciona esa solución (IDE-0129).
  Elige `solution:{index}` en el explorador. Arrastre no. No avanza
  ni aplica el layout. Siguiente: IDE-0130.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el área usada de la solución (IDE-0128). Ctrl+Alt+Shift+A.
  Copia el área con unidad (`0 mm²`, `20000 mm²`, `200 cm²`), sin `ár.`
  ni `area`. Deshabilitado si la etiqueta está oculta. No avanza.
  Siguiente: IDE-0129.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: área usada de la solución seleccionada (IDE-0127).
  `ár. {area}` (en inglés `area {area}`) desde
  `_format_area(solution.used_area_mm2)`. La misma visibilidad que el
  índice. `0 mm²` se muestra. Sigue las unidades de Preferencias.
  Cursor flecha. Sin clic. Abre la vigesimoquinta ola 0127…0130.
  Siguiente: IDE-0128.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el ancho total selecciona esa solución (IDE-0126).
  Elige `solution:{index}` en el explorador. Arrastre no. No avanza
  ni aplica el layout. Cierra la vigesimocuarta ola 0123…0126.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el ancho total de la solución (IDE-0125). Ctrl+Alt+Shift+X.
  Copia el ancho con unidad (`0 mm`, `300 mm`, `30 cm`), sin `anc.` ni
  `wid.`. Deshabilitado si la etiqueta está oculta. No avanza.
  Siguiente: IDE-0126.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: ancho total de la solución seleccionada (IDE-0124).
  `anc. {length}` (en inglés `wid. {length}`) desde
  `_format_length(solution.total_width_mm)`. La misma visibilidad que
  el índice. `0 mm` se muestra. Sigue las unidades de Preferencias.
  Cursor flecha. Sin clic. Siguiente: IDE-0125.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el largo total selecciona esa solución (IDE-0123).
  Elige `solution:{index}` en el explorador. Arrastre no. No avanza
  ni aplica el layout. Abre la vigesimocuarta ola 0123…0126.
  Siguiente: IDE-0124.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el largo total de la solución (IDE-0122). Ctrl+Alt+Shift+H.
  El largo con unidad (`0 mm`, `400 mm`, `40 cm`), sin `lrg.`.
  Deshabilitado si la etiqueta está oculta. No avanza. Cierra la
  vigesimotercera ola 0119…0122. Cola implementable vacía. IDE-0101 e
  IDE-0102 siguen diferidas: sin costes.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: largo total de la solución seleccionada (IDE-0121).
  `lrg. 0 mm` / `len. 400 mm`. La misma visibilidad que el índice. `0 mm`
  se muestra. Sigue las unidades de Preferencias. Cursor flecha. Sin clic.
  Siguiente: IDE-0122.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el tablero libre selecciona esa solución (IDE-0120).
  Elige `solution:{index}` en el explorador. Arrastre no. No avanza
  ni aplica el layout. Siguiente: IDE-0121.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el tablero libre de la solución (IDE-0119). Ctrl+Alt+Shift+E.
  El porcentaje (`0.0%`, `76.0%`), sin `sbr.`. Deshabilitado si la
  etiqueta está oculta. No avanza. Abre la vigesimotercera ola 0119…0122.
  Siguiente: IDE-0120.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: tablero libre de la solución seleccionada (IDE-0118).
  `sbr. 0.0%` / `rem. 76.0%`. La misma visibilidad que el índice. `0.0%` se
  muestra. Distinto de `libre`. Cursor flecha. Sin clic. Cierra la
  vigesimosegunda ola 0115…0118. Cola implementable vacía. IDE-0101 e
  IDE-0102 siguen diferidas: sin costes.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la puntuación selecciona esa solución (IDE-0117).
  Elige `solution:{index}` en el explorador. Arrastre no. No avanza
  ni aplica el layout. Siguiente: IDE-0118.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la puntuación de la solución (IDE-0116). Ctrl+Alt+Shift+V.
  El valor (`0.00`, `0.75`), sin `pts.`. Deshabilitado si la etiqueta
  está oculta. No avanza. Siguiente: IDE-0117.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: puntuación de la solución seleccionada (IDE-0115).
  `pts. 0.00` / `pts 0.75`. La misma visibilidad que el índice. `0.00` se
  muestra. Cursor flecha. Sin clic. Abre la vigesimosegunda ola 0115…0118.
  Siguiente: IDE-0116. IDE-0101 e IDE-0102 siguen diferidas: sin costes.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en los tableros selecciona esa solución (IDE-0114).
  Elige `solution:{index}` en el explorador. Arrastre no. No avanza
  ni aplica el layout. Cierra la vigesimoprimera ola 0111…0114.
  Cola implementable vacía. IDE-0101 e IDE-0102 siguen diferidas: sin costes.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar los tableros de la solución (IDE-0113). Ctrl+Alt+Shift+W.
  El número (`0`, `2`), sin `pan.`. Deshabilitado si la etiqueta está
  oculta. No avanza. Siguiente: IDE-0114.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: tableros de la solución seleccionada (IDE-0112).
  `pan. 0` / `pnl 2`. La misma visibilidad que el índice. `0` se muestra.
  Distinto de `n tab.`. Cursor flecha. Sin clic. Siguiente: IDE-0113.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en las omitidas selecciona esa solución (IDE-0111).
  Elige `solution:{index}` en el explorador. Arrastre no. No avanza
  ni aplica el layout. Abre la vigesimoprimera ola 0111…0114.
  Siguiente: IDE-0112. IDE-0101 e IDE-0102 siguen diferidas: sin costes.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar las omitidas de la solución (IDE-0110). Ctrl+Alt+Shift+Q.
  El número (`0`, `2`), sin `fuera`. Deshabilitado si la etiqueta está
  oculta. No avanza. Cierra la vigésima ola 0107…0110.
  Cola implementable vacía. IDE-0101 e IDE-0102 siguen diferidas: sin costes.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: omitidas de la solución seleccionada (IDE-0109).
  `fuera 0` / `out 2`. La misma visibilidad que el índice. `0` se muestra.
  Distinto de `n om.`. Cursor flecha. Sin clic. Siguiente: IDE-0110.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en las piezas selecciona esa solución (IDE-0108).
  Elige `solution:{index}` en el explorador. Arrastre no. No avanza
  ni aplica el layout. Siguiente: IDE-0109.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar las piezas de la solución (IDE-0107). Ctrl+Alt+Shift+J.
  El número (`0`, `2`), sin `pza`. Deshabilitado si la etiqueta está
  oculta. No avanza. Abre la vigésima ola 0107…0110.
  Siguiente: IDE-0108.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: piezas de la solución seleccionada (IDE-0106).
  `0 pza` / `2 pcs`. La misma visibilidad que el índice. `0` se muestra.
  Distinto de colocadas/total. Cursor flecha. Sin clic.
  Cierra la decimonovena ola 0103…0106. Cola implementable vacía.
  IDE-0101 e IDE-0102 siguen diferidas: sin costes.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en la estrategia selecciona esa solución (IDE-0105).
  Elige `solution:{index}` en el explorador. Arrastre no. No avanza
  ni aplica el layout. Siguiente: IDE-0106.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la estrategia de la barra (IDE-0104). Ctrl+Alt+Shift+Y.
  El nombre (`material`, `desconocida`), sin `est.`. Deshabilitado si
  la etiqueta está oculta. No avanza. Siguiente: IDE-0105.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: estrategia de la solución seleccionada (IDE-0103).
  `est. material` / `str. material`. La misma visibilidad que el índice.
  Sin nombre: `est. desconocida` / `str. unknown`; se muestra.
  Cursor flecha. Sin clic. Abre la decimonovena ola 0103…0106.
  Siguiente: IDE-0104.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en los huecos internos selecciona esa solución (IDE-0100).
  Elige `solution:{index}` en el explorador. Arrastre no. No avanza
  ni aplica el layout. IDE-0101 e IDE-0102 quedan diferidas: sin
  costes por ahora. Cola implementable vacía.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar los huecos internos de la barra (IDE-0099). Ctrl+Alt+Shift+G.
  El porcentaje (`0.0%`, `33.3%`), sin `hueco`. Deshabilitado si la
  etiqueta está oculta. No avanza. Abre la decimoctava ola 0099…0102.
  Siguiente: IDE-0100.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: huecos internos de la solución seleccionada (IDE-0098).
  `hueco 0.0%` / `gap 33.3%`. La misma visibilidad que el índice.
  `0.0%` se muestra. Sin clic. Cierra la decimoséptima ola 0095…0098.
  Cola vacía.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el índice de la solución pasa a la siguiente (IDE-0097).
  Cursor mano si se ve. Arrastre no. No aplica el layout ni cambia
  el zoom. Una sola solución no cambia el índice.
  Siguiente: IDE-0098.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el índice de la solución de la barra (IDE-0096).
  **Ctrl+Alt+Shift+L**. Copia `1/2`, sin `sol.`.
  Deshabilitado si el rótulo está oculto. No avanza.
  Siguiente: IDE-0097.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: índice de la solución seleccionada (IDE-0095).
  `1/2 sol.`. Índice con base 1. Oculto si no hay solución o si el
  índice no mapea. Sin clic. Abre la decimoséptima ola 0095…0098.
  Siguiente: IDE-0096.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en los retales selecciona su tablero (IDE-0094).
  El tablero cuyo índice es `stock_panel_index`. Cursor mano si se ve.
  Arrastre no. No encuadra ni promociona. Cierra la decimosexta ola
  0091…0094. Cola vacía.
  Sin bump `.bcproj`; no cambia el solver.
- Docs planificación 2026-10-13: snapshot
  `docs/masterplan/REVIEW-2026-10-13-planificacion.md`; Issues = 0;
  `#725` (IDE-0093) en `main`; IDE-0094 🟡 `#731` (CI test fallo) →
  **sin IDE nuevas**. Histórico 2026-10-08…10-12 desde PRs `#726` /
  `#727` / `#728` / `#729` / `#730` (draft/open).
- Docs planificación 2026-10-12: snapshot
  `docs/masterplan/REVIEW-2026-10-12-planificacion.md`; Issues = 0;
  `#724` (IDE-0092) en `main`; IDE-0093 🟡 `#725` (CI verde);
  residual IDE-0094 🔵 → **sin IDE nuevas**. Histórico 2026-10-08…
  10-11 desde PRs `#726` / `#727` / `#728` / `#729` (draft).
- Docs planificación 2026-10-11: snapshot
  `docs/masterplan/REVIEW-2026-10-11-planificacion.md`; Issues = 0;
  `#724` (IDE-0092) en `main`; IDE-0093 🟡 `#725` (CI verde);
  residual IDE-0094 🔵 → **sin IDE nuevas**. Histórico 2026-10-08…
  10-10 desde PRs `#726` / `#727` / `#728` (draft).
- Docs planificación 2026-10-10: snapshot
  `docs/masterplan/REVIEW-2026-10-10-planificacion.md`; Issues = 0;
  `#724` (IDE-0092) en `main`; IDE-0093 🟡 `#725`; residual
  IDE-0094 🔵 → **sin IDE nuevas**. Histórico 2026-10-08 / 10-09
  desde PRs `#726` / `#727` (draft).
- Docs planificación 2026-10-09: snapshot
  `docs/masterplan/REVIEW-2026-10-09-planificacion.md`; Issues = 0;
  `#724` (IDE-0092) en `main`; IDE-0093 🟡 `#725`; residual
  IDE-0094 🔵 → **sin IDE nuevas**. Histórico 2026-10-08 desde PR
  `#726` (draft).
- Docs planificación 2026-10-08: snapshot
  `docs/masterplan/REVIEW-2026-10-08-planificacion.md`; Issues = 0;
  `#724` (IDE-0092) en `main`; IDE-0093 🟡 `#725`; residual
  IDE-0094 🔵 → **sin IDE nuevas**. Histórico 2026-10-07 desde PR
  `#723`.
- Copiar los retales de la barra (IDE-0093).
  **Ctrl+Alt+Shift+R**. Copia el número (`2`), sin `ret.`.
  Deshabilitado si el rótulo está oculto. No promociona.
  Siguiente: IDE-0094.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: retales de la solución seleccionada (IDE-0092).
  `2 ret.`. Cuenta los retales de esa solución. Oculto si no hay
  solución o si es 0. Sin clic. Siguiente: IDE-0093.
  Sin bump `.bcproj`; no cambia el solver.
- Docs planificación 2026-10-07: snapshot
  `docs/masterplan/REVIEW-2026-10-07-planificacion.md`; Issues = 0;
  `#721` (IDE-0091) en `main`; residual IDE-0092…0094 🔵 →
  **sin IDE nuevas**. Histórico 2026-10-06 desde PR `#722` (draft).
- Docs planificación 2026-10-06: snapshot
  `docs/masterplan/REVIEW-2026-10-06-planificacion.md`; Issues = 0;
  `#721` (IDE-0091) en `main`; residual IDE-0092…0094 🔵 →
  **sin IDE nuevas**. Histórico 2026-10-05 desde PR `#719`.
- Copiar el zoom de la barra (IDE-0091).
  **Ctrl+Alt+Shift+Z**. Copia el mismo texto del rótulo (`48%`, `100%`).
  Siempre habilitado. No vuelve al 100%.
  Abre la decimosexta ola 0091…0094. Siguiente: IDE-0092.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar la selección de la barra (IDE-0090).
  **Ctrl+Alt+Shift+S**. Copia el número (`2`), sin `sel.`.
  Deshabilitado si el rótulo está oculto. No encuadra.
  Cierra la decimoquinta ola 0087…0090. Cola vacía.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar los tableros físicos de la barra (IDE-0089).
  **Ctrl+Alt+Shift+N**. Copia el número (`5`), sin `tab.`.
  Deshabilitado si el rótulo está oculto. No encuadra.
  Siguiente: IDE-0090.
  Sin bump `.bcproj`; no cambia el solver.
- Docs planificación 2026-10-05: snapshot
  `docs/masterplan/REVIEW-2026-10-05-planificacion.md`; Issues = 0;
  `#716` (IDE-0088) en `main`; IDE-0089 🟡 `#718`; residual
  0090 🔵 → **sin IDE nuevas**. Histórico 2026-10-04 desde PR `#717`.
  Realinea docs tras merge de `#717` sobre `#716`.
- Copiar las piezas omitidas de la barra (IDE-0088).
  **Ctrl+Alt+Shift+O**. Copia el número (`1`), sin `om.`.
  Deshabilitado si el rótulo está oculto. No las selecciona.
  Siguiente: IDE-0089.
  Sin bump `.bcproj`; no cambia el solver.
- Docs planificación 2026-10-04: snapshot
  `docs/masterplan/REVIEW-2026-10-04-planificacion.md`; Issues = 0;
  `#715` (IDE-0087) en `main`; IDE-0088 🟡 `#716`; residual
  0089…0090 🔵 → **sin IDE nuevas**. Histórico 2026-10-03 desde PR `#708`.
- Copiar las piezas colocadas de la barra (IDE-0087).
  **Ctrl+Alt+Shift+P**. Copia `1/2`, como el rótulo. También `0/0`.
  No encuadra. Abre la decimoquinta ola 0087…0090. Siguiente: IDE-0088.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el material libre selecciona ese tablero (IDE-0086).
  El tablero enfocado que muestra `libre …`. Cursor mano si se ve.
  Arrastre no. Abre el Inspector y el Explorador. Cierra la
  decimocuarta ola 0083…0086. Cola vacía.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el material libre del tablero de la barra (IDE-0085).
  **Ctrl+Alt+Shift+F**. Copia `76.0%`, sin el prefijo `libre`. Solo el
  tablero enfocado, y solo si el rótulo se ve. No selecciona.
  Siguiente: IDE-0086.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: material libre del tablero enfocado (IDE-0084).
  `libre 76.0%`. Complemento del aprovechamiento. La misma visibilidad.
  Cursor flecha. Sin clic. Siguiente: IDE-0085.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el aprovechamiento del tablero de la barra (IDE-0083).
  **Ctrl+Alt+Shift+U**. Copia `24.0%`, sin el prefijo `uso`. Solo el
  tablero enfocado, y solo si el rótulo se ve. No selecciona.
  Abre la decimocuarta ola 0083…0086. Siguiente: IDE-0084.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el aprovechamiento selecciona ese tablero (IDE-0082).
  El tablero enfocado que muestra `uso …`. Cursor mano si se ve.
  Arrastre no. Abre el Inspector y el Explorador. Cierra la
  decimotercera ola 0079…0082. Cola vacía.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: aprovechamiento del tablero enfocado (IDE-0081).
  `uso 24.0%`. La misma fórmula que el Inspector. Oculto sin foco,
  sin layout o si el tablero no tiene piezas. Sin clic.
  Siguiente: IDE-0082.
  Sin bump `.bcproj`; no cambia el solver.
- Docs planificación 2026-10-03: snapshot
  `docs/masterplan/REVIEW-2026-10-03-planificacion.md`; Issues = 0;
  `#706` (IDE-0079) en `main`; IDE-0080 🟡 `#707`; residual
  0081…0082 🔵 → **sin IDE nuevas**. Histórico 2026-10-02 desde PR `#705`.
- Barra de estado: piezas omitidas (IDE-0079). `2 om.` junto a
  colocadas/total. Inventario sin colocación; un id ajeno no cuenta.
  Oculta si es 0. Sin clic. Siguiente: IDE-0080.
  Sin bump `.bcproj`; no cambia el solver.
- Docs planificación 2026-10-02: snapshot
  `docs/masterplan/REVIEW-2026-10-02-planificacion.md`; Issues = 0;
  `#702` (IDE-0078) en `main`; decimotercera ola IDE-0079…0082 🔵
  sin PR de producto → **sin IDE nuevas**. Histórico 2026-10-01 /
  2026-09-30 desde PRs `#704`/`#703`.
- Docs planificación 2026-10-01: snapshot
  `docs/masterplan/REVIEW-2026-10-01-planificacion.md`; Issues = 0;
  `#702` (IDE-0078) en `main`; cola previa vacía → decimotercera ola
  IDE-0079…0082 🔵 (omitidas + aprovechamiento en barra). Histórico
  2026-09-30 desde PR `#703`.
- Docs planificación 2026-09-29: snapshot
  `docs/masterplan/REVIEW-2026-09-29-planificacion.md`; Issues = 0;
  revisión previa a la entrega de IDE-0070 (`#693`).
- Clic en el material del tablero abre su edición (IDE-0078).
  El mismo tablero que `mat. …`. Arrastre no abre el diálogo.
  Cursor mano si la etiqueta se ve. Cierra la duodécima ola
  0075…0078.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el material del tablero de la barra (IDE-0077).
  **Ctrl+Alt+Shift+M** y menú Editar. El mismo texto que `mat. …`.
  Deshabilitado si esa etiqueta está oculta. No abre el diálogo.
  Siguiente: IDE-0078.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: material del tablero (IDE-0076). `mat. Demo`.
  El mismo tablero que el espesor. Oculta si no hay tablero o el
  material está vacío. Sin clic. Siguiente: IDE-0077.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el espesor del tablero de la barra (IDE-0075).
  **Ctrl+Alt+Shift+T** y menú Editar. El enfocado, o el único tipo.
  Unidades de Preferencias. No abre el diálogo. Abre la duodécima ola
  0075…0078. Siguiente: IDE-0076.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el espesor del tablero abre su edición (IDE-0074).
  El tablero enfocado, o el único tipo. Arrastre fuera no abre el diálogo.
  Cierra la undécima ola 0071…0074. Cola vacía.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: espesor del tablero (IDE-0073). `esp. 19 mm` /
  `thk. 19 mm` del tablero enfocado, o del único tipo si no hay foco.
  Oculto si hay varios y ninguno enfocado.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar el espesor de sierra del proyecto (IDE-0072). **Ctrl+Alt+Shift+K**
  y menú Proyecto. Unidades de Preferencias; kerf 0 también se copia.
  No abre el diálogo.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en `n tab.` encuadra todos los tableros (IDE-0071). Misma acción
  que **Ctrl+0**. Cursor mano si hay tableros. Arrastre fuera no
  dispara. Abre la undécima ola 0071…0074.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en colocadas/total encuadra las piezas colocadas (IDE-0070).
  No encuadra el tablero ni la selección. Cursor mano si hay colocadas.
  Arrastre fuera no dispara. Cierra la décima ola 0067…0070.
  Sin bump `.bcproj`; no cambia el solver.
- Barra de estado: tableros físicos (IDE-0069). `3 tab.` suma las
  cantidades; los tipos no cuentan aparte. Oculta si no hay tableros.
  Sin clic. Sin bump `.bcproj`; no cambia el solver.
- Copiar medidas L×A de un tablero (IDE-0068). **Ctrl+Alt+Shift+B**
  y menú Editar / contextual de tablero. Una hoja; la cantidad no
  multiplica. Unidades de Preferencias; sin grosor.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en el kerf de la barra abre el espesor de sierra (IDE-0067).
  Misma acción que **Ctrl+Alt+K**. Cursor mano si hay proyecto.
  Arrastre fuera no abre el diálogo. Abre la décima ola 0067…0070.
  Sin bump `.bcproj`; no cambia el solver.
- Clic en `n sel.` ajusta el encuadre (IDE-0066). Misma acción que
  **Ctrl+Shift+0**. Cursor mano si hay selección. Arrastre fuera no
  dispara. Cierra la novena ola 0063…0066. Sin bump `.bcproj`; no
  cambia el solver.
- Barra de estado: kerf del proyecto (IDE-0065). `kerf 3.2 mm` con las
  unidades de Preferencias. Oculta si no hay proyecto. Sin clic.
  Sin bump `.bcproj`; no cambia el solver.
- Copiar medidas L×A de una sola pieza (IDE-0064). **Ctrl+Alt+Shift+D**
  y menú Editar / contextual de pieza en el Explorador. Unidades de
  Preferencias; sin grosor. Deshabilitado con varias o ninguna.
  Sin bump `.bcproj`; no cambia el solver.
- Docs planificación 2026-09-28: snapshot
  `docs/masterplan/REVIEW-2026-09-28-planificacion.md`; Issues = 0;
  `#684`/`#686` (IDE-0062/0063) en `main`; duodécima ola, siguiente
  duodécima ola cerrada (0078 en esta entrega). Histórico 2026-09-27 desde PR `#679`.
- Barra de estado: piezas seleccionadas (IDE-0063). `1 sel.` / `2 sel.`
  si hay selección en el Workspace; oculta si no hay. Abre la novena
  ola 0063…0066. Sin bump `.bcproj`; no cambia el solver.
- Clic en el % de zoom vuelve al 100% (IDE-0062). No mueve el centro.
  Si ya está al 100%, el cursor no es mano y el clic avisa. Cierra la
  octava ola 0059…0062. Sin bump `.bcproj`.
- Copiar ruta del `.bcproj` (IDE-0061). **Ctrl+Alt+Shift+C** y menú
  Proyecto / contextual del Explorador. Deshabilitado si aún no hay
  archivo. Sin nube. Sin bump `.bcproj`.
- Barra de estado: piezas colocadas / total (IDE-0060). Cuenta
  piezas del inventario con colocación, no placements ajenos. Tooltip
  en el idioma de la interfaz. Sin bump `.bcproj`; no cambia el solver.
- Inspector de tablero: área de una hoja (IDE-0059). L×A, sin
  multiplicar la cantidad. mm en mm² enteros. Abre octava ola
  0060…0062. Solo lectura. Sin bump `.bcproj`; no cambia el solver.
- Marca de sin guardar en la barra de ruta (IDE-0058). El nombre del
  `.bcproj` lleva `●` si hay cambios. El título de la ventana ya lo
  tenía. Cierra la séptima ola 0055…0058. Sin bump `.bcproj`.
- Docs planificación 2026-09-27: snapshot
  `docs/masterplan/REVIEW-2026-09-27-planificacion.md`; Issues = 0;
  séptima ola 0055…0058 cerrada (IDE-0058 `#678` en `main`). Sin IDE
  nuevas.
  Histórico 2026-09-26 desde PR `#677`.
- Copiar texto del Inspector (IDE-0057). **Ctrl+Alt+I**. Copia el texto
  visible, métricas incluidas. Deshabilitado si el dock está vacío.
  Sin bump `.bcproj`; no cambia el solver.
- Docs planificación 2026-09-26: snapshot
  `docs/masterplan/REVIEW-2026-09-26-planificacion.md`; Issues = 0;
  `#673`/`#675`/`#676` (IDE-0055/0056/0057) en `main`; siguiente:
  IDE-0058. Histórico 2026-09-25 desde PR `#674`.
- Zoom del Workspace al 100% (IDE-0056). **Ctrl+Alt+0**. No mueve el
  centro. Deshabilitado si ya está al 100%. Sin bump `.bcproj`; no
  cambia el solver.
- Inspector de pieza: área (IDE-0055). L×A en unidades de Preferencias.
  mm usa mm² enteros. Abre séptima ola 0056…0058. Solo lectura. Sin bump
  `.bcproj`; no cambia el solver.
- Docs planificación 2026-09-25: snapshot
  `docs/masterplan/REVIEW-2026-09-25-planificacion.md`; Issues = 0;
  `#673` (IDE-0055) en `main`; siguiente cola de ciclo: **IDE-0056…0058**
  (0056 zoom 100%; 0057 copiar Inspector; 0058 marca sin guardar).
  Histórico 2026-09-24 desde PR `#670`.
- Perfiles nombrados de preferencias (IDE-0054). Preferencias → Avanzado:
  guardar, aplicar y eliminar un perfil local. El perfil guarda el taller
  (sin carpetas ni ventana). Aplicar carga el diálogo; OK persiste.
  Archivo `preference_profiles.json`. Sin nube ni bump `.bcproj`. Cierra
  sexta ola 0051…0054.
- Docs planificación 2026-09-24: snapshot
  `docs/masterplan/REVIEW-2026-09-24-planificacion.md`; Issues = 0;
  `#671` (IDE-0053) en `main`; CI `#669` mergeado; residual IDE-0054 →
  **sin IDE nuevas** (cola implementable abierta). Histórico 2026-09-23
  plegado desde PR `#668`.
- Material por defecto de taller (IDE-0053). Preferencias → Avanzado:
  combo editable del catálogo. Tableros y piezas nuevos lo heredan.
  Semilla «Melamina blanca». No se guarda en el `.bcproj`; Nuevo
  proyecto sigue siendo nombre + unidades. Editar conserva el material
  del ítem. Sin bump `.bcproj`; no cambia el solver.
- Docs planificación 2026-09-23: snapshot
  `docs/masterplan/REVIEW-2026-09-23-planificacion.md`; Issues = 0;
  `#661`…`#667` (IDE-0046…0052) en `main`; residual IDE-0053…0054 →
  **sin IDE nuevas** (cola implementable abierta). Histórico 2026-09-22
  plegado desde PR `#660`.
- Preview del Workspace al terminar Calcular layout (IDE-0052). Muestra
  la mejor candidata en el canvas sin aplicar; no escribe
  `placements`. Piezas sin colocar aparecen en preview. Sin bump
  `.bcproj`; no cambia el solver.
- Inspector de tablero: aprovechamiento (IDE-0051). Instancias usadas,
  piezas, % uso / material libre y retales del panel (solución
  seleccionada o placements aplicados). Abre sexta ola 0052…0054.
  Sin bump `.bcproj`; no cambia el solver.
- Inspector: resumen rico de proyecto y categorías (IDE-0050). Raíz:
  conteos de tableros/piezas/soluciones, materiales y área de stock.
  Categorías: tipos/físicos/retales, colocadas/sin colocar, candidatas.
  Solo lectura. Cierra quinta ola 0047…0050. Sin bump `.bcproj`; no
  cambia el solver.
- Exportar/importar preferencias JSON (IDE-0049): taller entre PCs,
  fusionar o reemplazar; sin rutas locales ni geometría de ventana; sin
  nube. Recuerda última carpeta. OK del diálogo guarda. Sin bump
  `.bcproj`; no cambia el solver.
- Unidades de Preferencias en lista de corte PDF y presupuesto PDF
  (IDE-0048): LxW, espesor, kerf, posición y pasos de sierra siguen
  `prefs.units`. CSV/JSON y área m² siguen mm. Default mm no cambia
  el texto. Sin bump `.bcproj`; no cambia el solver.
- Unidades de Preferencias en Comparador (IDE-0047): Largo/Ancho de
  tabla y diffs (métricas + placements). mm no cambia el texto actual;
  cm/in convierten. Disco / JSON siguen mm. Abre quinta ola 0048…0050.
  Sin bump `.bcproj`; no cambia el solver.
- Inspector de pieza: espesor, rotación y veta (IDE-0046). Espesor en
  unidades de Preferencias; rotación 0°/90° (— si no colocada); veta
  libre o fija. Sin bump `.bcproj`; no cambia el solver.
- Docs planificación 2026-09-22: snapshot
  `docs/masterplan/REVIEW-2026-09-22-planificacion.md`; Issues = 0;
  `#655`/`#657`/`#658`/`#659` (IDE-0042…0045) en `main`; residual
  IDE-0046 → **sin IDE nuevas** (cola implementable abierta). Histórico
  2026-09-21 plegado desde PR `#656`.
- Mano de obra en presupuesto PDF (IDE-0045): tarifa EUR/h y minutos
  por pieza colocada en Preferencias (default 0 = omitir). Total =
  material (catálogo EUR/m²) + labor. JSON de métricas no. Sin bump
  `.bcproj`; no cambia el solver.
- Unidades de Preferencias en etiquetas de plano (IDE-0044): piezas,
  retales y cotas de tablero en SVG/PDF/DXF/raster y Workspace siguen
  `prefs.units` (mm/cm/in). Geometría, JSON/CSV y `$INSUNITS` siguen mm.
  Default mm no cambia el texto actual. Sin casilla extra ni bump
  `.bcproj`; no cambia el solver.
- Trazabilidad en lista de corte PDF y presupuesto PDF (IDE-0043);
  mismo pie que el plano; casilla Preferencias; CSV de corte no.
  Sin bump `.bcproj`; no cambia el solver.
- Exportar/importar catálogo de materiales (IDE-0042): JSON entre PCs,
  fusionar o reemplazar; sin nube. Recuerda última carpeta. Sin bump
  `.bcproj`; no cambia el solver.
- Docs planificación 2026-09-21: snapshot
  `docs/masterplan/REVIEW-2026-09-21-planificacion.md`; Issues = 0;
  `#653` (IDE-0040) y `#654` (IDE-0041) en `main`; `#655` (IDE-0042)
  🟡 → **sin IDE nuevas** (cola implementable abierta). Histórico
  2026-09-20 plegado desde PR `#652`.
- Exportar DXF: capas por rol (IDE-0041) `PANELS` / `PIECES` / `OFFCUTS`
  / `DIMS` / `SEQ` / `META` declaradas en tabla LAYER; `$INSUNITS` mm.
  Etiquetas van en la capa del rol (no `LABELS`). CAD/CNC puede ocultar
  cotas o meta. Sin bump `.bcproj`; no cambia el solver.
- Inspector: unidades de Preferencias mm/cm/in (IDE-0040) en pieza,
  tablero, kerf, posición y métricas de layout (largo, ancho, área de
  retales). Persistencia `.bcproj` / JSON sigue en mm. Sin bump de
  esquema; no cambia el solver.
- Docs planificación 2026-09-20: snapshot
  `docs/masterplan/REVIEW-2026-09-20-planificacion.md`; Issues = 0;
  `#651` (IDE-0039) en `main`; residual IDE-0040…0042 → **sin IDE
  nuevas** (cola implementable abierta). Histórico 2026-09-19 plegado
  desde PR `#650`.
- Exportar: trazabilidad en plano (IDE-0039); pie
  `BoardComposer {versión} · {algoritmo} · YYYY-MM-DD HH:MM` en
  SVG/PDF/DXF (raster vía SVG); casilla en Exportar y Preferencias;
  plantillas y batch EP-002. Default: sí. JSON/CSV no. Capa DXF
  `META`. Sin bump `.bcproj`; no cambia el solver.
- Docs planificación 2026-09-19: snapshot
  `docs/masterplan/REVIEW-2026-09-19-planificacion.md`; Issues = 0;
  `#647` (IDE-0037) y `#649` (IDE-0038) en `main`; tercera ola restante
  IDE-0039…0042 → **sin IDE nuevas** (cola implementable abierta).
  Histórico 2026-09-18 plegado desde PR `#648`.
- Exportar: calidad raster PNG/JPEG (IDE-0038); DPI 36–300 (default 96)
  y calidad JPEG 1–100 (default 90); casilla/spins en Exportar y
  Preferencias; plantillas. Lado mayor acotado a 16384 px. SVG/PDF/DXF
  no. Sin bump `.bcproj`; no cambia el solver.
- Exportar: cotas L×A del tablero en plano (IDE-0037); líneas de
  dimensión overall en SVG/PDF/DXF (raster vía SVG); casilla en
  Exportar y Preferencias; plantillas y batch EP-002. Default: sí.
  JSON/CSV no. Sin bump `.bcproj`; no cambia el solver.
- Docs planificación 2026-09-18: snapshot
  `docs/masterplan/REVIEW-2026-09-18-planificacion.md`; Issues = 0;
  cola 0031…0036 vacía en `main` → tercera ola IDE-0037…0042;
  `#647` 🟡 al corte.
- Docs planificación 2026-09-17: snapshot
  `docs/masterplan/REVIEW-2026-09-17-planificacion.md`; Issues = 0;
  `v0.4.3` publicada; segunda ola 0031…0036 en `main` (`#644`/`#645`)
  → **sin IDE nuevas** (cola vacía al merge de este snapshot).
- Workspace: colocación manual asistida (IDE-0036); **Ctrl+Alt+G**
  sugiere un hueco MaxRects en el mismo panel (pieza colocada) o en el
  tablero enfocado (sin colocar); un drop inválido por solape ajusta al
  hueco más cercano (incompatibilidad sigue revirtiendo). Respeta veta y
  kerf. Sin bump `.bcproj`; no cambia el solver.
- Exportar: lote de candidatas del ranking (IDE-0035); casilla en
  Exportar; escribe `boardcomposer-solution-01…` en una carpeta.
  Default: solo la seleccionada. No es el CLI EP-002 de proyectos.
  Sin bump `.bcproj`.
- Exportar: papel / márgenes / escala en PDF de plano (IDE-0034);
  A4/A3/Letter o ajustar al dibujo; escala fit o 1:n; márgenes mm.
  Default: página a tamaño del dibujo (igual que antes). Lista de
  corte y presupuesto siguen en A4. Sin bump `.bcproj`.
- Exportar: presupuesto de material PDF (IDE-0032); **Ctrl+Alt+Q**;
  tableros físicos × €/m² del catálogo; no cambia el solver. Sin bump
  `.bcproj`.
- Exportar: etiquetas de retales en plano (IDE-0033); LxW mm en SVG/PDF/DXF
  (PDF también dibuja el retal punteado); casilla en el diálogo y
  Preferencias. Default: sí. JSON/Inspector siguen mostrando el área.
- Exportar: etiquetas de piezas en plano (IDE-0026); id y medidas LxW mm
  en SVG/PDF/DXF/raster; casilla en el diálogo y Preferencias; Workspace
  muestra el mismo texto.
- Taller: secuencia de corte por panel (IDE-0027); orden de sierra
  guillotina (o por posición) en lista CSV/PDF; números de paso en
  plano SVG/PDF/DXF.
- Layout: congelar colocaciones OK y re-empaquetar omitidas (IDE-0030);
  **Ctrl+Alt+F**; no mueve las piezas ya colocadas.
- Inventario: retales de la candidata a tableros remnant (IDE-0025);
  **Ctrl+Alt+R**; `.bcproj` v6 `remnant`; no descuenta tableros origen.
- Estudio: catálogo de materiales y espesores (IDE-0028);
  `~/.boardcomposer/material_catalog.json`; combo en tablero/pieza;
  **Ctrl+Alt+T**; aprende al aceptar el diálogo. Sin bump `.bcproj`.
- Estudio: coste estimado de material (IDE-0029); precio opcional €/m²
  en el catálogo; Comparador / Inspector / JSON usan área de tableros
  físicos consumidos, no de piezas. 0 = sin precio; no cambia el solver.
- Estudio: medidas típicas de tablero en el catálogo (IDE-0031); L×A
  por material (`2800×2070`); combo en Nuevo tablero; aprende al
  aceptar. Sin bump `.bcproj`.
- Docs planificación 2026-09-16: snapshot
  `docs/masterplan/REVIEW-2026-09-16-planificacion.md`; Issues = 0;
  ola 1 IDE-0025…0030 cerrada (`#638`); segunda ola IDE-0031…0036
  (medidas tablero, etiquetas retal, presupuesto PDF, papel, lote,
  hueco asistido).
- Docs planificación 2026-09-15: snapshot
  `docs/masterplan/REVIEW-2026-09-15-planificacion.md`; cola producto
  IDE-0019…0024 cerrada (Skyline `#623` en `0.4.3`); Issues = 0 →
  nuevas ideas IDE-0025…0030 (retales inventario, etiquetas plano,
  secuencia corte, catálogo materiales, coste, freeze/re-pack).

### Cambiado

- Docs ciclo (`AI_CONTEXT`, MASTERPLAN, ROADMAP) alineados con
  `0.4.4.dev0` y snapshot 2026-09-22.

## 0.4.3 — 2026-09-14

### Añadido1

- Docs planificación 2026-09-14: snapshot
  `docs/masterplan/REVIEW-2026-09-14-planificacion.md`; cola restante
  IDE-0022 (PR `#623`) sin IDE nuevas (Issues = 0; producto #621 lista
  de corte + #622 veta en `main`; planning #620 mergeado; eval IDE-0007
  cerrada; piloto DT-0006 D).
- Skyline: packing multipanel (IDE-0022); mismo contrato ADR-014 que
  MaxRects (inventario, material/espesor, veta, retales); el pipeline
  compara ambas candidatas cuando hay más de un panel físico.
- Piezas: veta fija / orientación de fibra (IDE-0021); `.bcproj` v5;
  checkbox «Permitir rotación» persistido; el cálculo y Rotar (R) no
  giran piezas con veta fija.
- Exportar: lista de corte / informe de taller (IDE-0023); **Ctrl+Alt+C**;
  CSV o PDF de piezas y tableros de la solución del Comparador; recuerda
  carpeta y formato.
- Docs planificación 2026-09-11: snapshot
  `docs/masterplan/REVIEW-2026-09-11-planificacion.md`; cola
  IDE-0019…0024 sin IDE nuevas (Issues = 0; PR abierto `#614` tip
  Añadir tablero/stock; planning #613 en `main`; sin merges de producto
  09-10→09-11; residuales eval/piloto).
- Docs planificación 2026-09-12: snapshot
  `docs/masterplan/REVIEW-2026-09-12-planificacion.md` (+ histórico
  `REVIEW-2026-09-11-planificacion.md` desde PR #615 draft); cola
  IDE-0019…0024 sin IDE nuevas (Issues = 0; PRs abiertos #614 tip +
  #615 plegado; planning #613 en `main`; sin merges de producto
  09-10→09-12; residuales eval/piloto).
- Docs planificación 2026-09-11: snapshot
  `docs/masterplan/REVIEW-2026-09-11-planificacion.md` (histórico desde
  PR #615 draft); cola IDE-0019…0024 sin IDE nuevas.
- Docs planificación 2026-09-13: snapshot
  `docs/masterplan/REVIEW-2026-09-13-planificacion.md` (+ históricos
  `REVIEW-2026-09-11` / `REVIEW-2026-09-12` desde PRs #615/#616);
  cola restante IDE-0023 → 0021 → 0022 sin IDE nuevas (Issues = 0;
  producto #617–#619 + tip #614 en `main`; eval IDE-0007 cerrada;
  piloto DT-0006 D).
- Packing: espesor de sierra / kerf (IDE-0020); **Ctrl+Alt+K**; `.bcproj` v4;
  hueco entre piezas al calcular y al mover; default en Preferencias solo
  para proyectos nuevos.
- Workspace: intercambiar dos piezas colocadas (IDE-0019); **Ctrl+Alt+X**;
  undo; no-op si no caben o el material/espesor no coincide.
- Proyecto: metadatos cliente / referencia / notas (IDE-0024); diálogo
  **Ctrl+Alt+M**; persistidos en `.bcproj` v3; undo.
- Docs planificación 2026-09-10: snapshot
  `docs/masterplan/REVIEW-2026-09-10-planificacion.md`; cola
  IDE-0019…0024 sin IDE nuevas (Issues/PRs abiertos = 0; planning
  #612 en `main`; sin merges de producto 09-09→09-10; residuales
  eval/piloto).
- Docs planificación 2026-09-09: snapshot
  `docs/masterplan/REVIEW-2026-09-09-planificacion.md`; cola
  IDE-0019…0024 sin IDE nuevas (Issues/PRs abiertos = 0; tips
  #603–#607/#609–#611 + planning #602/#608 en `main`; residuales
  eval/piloto).
- Docs planificación 2026-09-08: snapshot
  `docs/masterplan/REVIEW-2026-09-08-planificacion.md`; cola
  IDE-0019…0024 sin IDE nuevas (Issues = 0; PR abierto #607 tip
  cantidad→ids; tips #603–#606 + planning #602 en `main`; residuales
  eval/piloto).
- Docs planificación 2026-09-07: snapshot
  `docs/masterplan/REVIEW-2026-09-07-planificacion.md`; cola
  IDE-0019…0024 sin IDE nuevas (Issues = 0; PRs abiertos = 0; tip #601
  Añadir pieza + planning #600 en `main`; residuales eval/piloto).
- Docs planificación 2026-09-06: snapshot
  `docs/masterplan/REVIEW-2026-09-06-planificacion.md`; cola
  IDE-0019…0024 sin IDE nuevas (Issues = 0; PRs abiertos = 0; tip #599
  Añadir tablero + planning #598 en `main`; residuales eval/piloto).
- Docs planificación 2026-09-05: snapshot
  `docs/masterplan/REVIEW-2026-09-05-planificacion.md` (+ históricos
  `REVIEW-2026-09-03` / `REVIEW-2026-09-04` desde PRs #596/#597 draft);
  cola IDE-0019…0024 sin IDE nuevas (Issues = 0; PRs abiertos #596/#597
  plegados; tip #593 + planning #594/#595 en `main`; residuales
  eval/piloto; sin merges de producto 09-03→09-05).
- Docs planificación 2026-09-04: snapshot
  `docs/masterplan/REVIEW-2026-09-04-planificacion.md` (histórico desde
  PR #597 draft); cola IDE-0019…0024 sin IDE nuevas.
- Docs planificación 2026-09-03: snapshot
  `docs/masterplan/REVIEW-2026-09-03-planificacion.md` (histórico desde
  PR #596 draft); cola IDE-0019…0024 sin IDE nuevas.
- Docs planificación 2026-09-02: snapshot
  `docs/masterplan/REVIEW-2026-09-02-planificacion.md` (+ histórico
  `REVIEW-2026-09-01-planificacion.md` desde PR #594 draft); cola
  IDE-0019…0024 sin IDE nuevas (Issues = 0; PRs abiertos #593 tip
  import-boards + #594; residuales eval/piloto; sin merges nuevos
  09-01→09-02; tips #589–#592 + planning #588 en `main`).
- Docs planificación 2026-09-01: snapshot
  `docs/masterplan/REVIEW-2026-09-01-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues = 0; PR abierto #593 tip import-boards; residuales
  eval/piloto; tips #589–#592 + planning #588 en `main`).
- Docs planificación 2026-08-31: snapshot
  `docs/masterplan/REVIEW-2026-08-31-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues/PRs abiertos = 0; residuales eval/piloto; tips
  #583/#585–#587 + planning #582/#584 en `main`).
- Docs planificación 2026-08-30: snapshot
  `docs/masterplan/REVIEW-2026-08-30-planificacion.md` (+ histórico
  `REVIEW-2026-08-29-planificacion.md`); cola IDE-0019…0024 sin IDE nuevas
  (Issues abiertos = 0; residuales eval/piloto; tips #576/#578–#581 en
  `main`; PRs abiertos #582 draft + #583 tip Quitar selección).
- Docs planificación 2026-08-28: snapshot
  `docs/masterplan/REVIEW-2026-08-28-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues abiertos = 0; residuales eval/piloto; tips
  Timeline ←/→/lista #572/#574/#575 mergeados; PR #576 Guardar abierto).
- Docs planificación 2026-08-27: snapshot
  `docs/masterplan/REVIEW-2026-08-27-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues abiertos = 0; residuales eval/piloto; tips
  Timeline replay-reset #570 mergeado; PR #572 replay-back abierto).
- Docs planificación 2026-08-26: snapshot
  `docs/masterplan/REVIEW-2026-08-26-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues abiertos = 0; residuales eval/piloto; tips
  Comparar ant./sig. + Timeline Play #567–#569 mergeados; PR #570 abierto).
- Docs planificación 2026-08-25: snapshot
  `docs/masterplan/REVIEW-2026-08-25-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues abiertos = 0; residuales eval/piloto; tips
  Abrir carpeta/barra estado #562–#565 mergeados; sin PRs abiertos).
- Docs planificación 2026-08-24: snapshot
  `docs/masterplan/REVIEW-2026-08-24-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues abiertos = 0; residuales eval/piloto; tips
  #557–#560 mergeados; sin PRs abiertos).
- Docs planificación 2026-08-23: snapshot
  `docs/masterplan/REVIEW-2026-08-23-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues abiertos = 0; residuales eval/piloto; tips
  Vista docks #554–#556 mergeados; sin PRs abiertos).
- Docs planificación 2026-08-22: snapshot
  `docs/masterplan/REVIEW-2026-08-22-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues abiertos = 0; residuales eval/piloto; tips
  #548–#552 mergeados; sin PRs abiertos).
- Docs planificación 2026-08-21: snapshot
  `docs/masterplan/REVIEW-2026-08-21-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues abiertos = 0; residuales eval/piloto; tips
  Timeline #539–#547; PR #548 abierto).
- Docs planificación 2026-08-20: snapshot
  `docs/masterplan/REVIEW-2026-08-20-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues abiertos = 0; residuales eval/piloto; tips
  #537–#538; PR #539 abierto).
- Docs planificación 2026-08-19: snapshot
  `docs/masterplan/REVIEW-2026-08-19-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues abiertos = 0; residuales eval/piloto; tips
  #519…#535).
- Docs planificación 2026-08-16: snapshot
  `docs/masterplan/REVIEW-2026-08-16-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues abiertos = 0; residuales eval/piloto; tips
  #511…#517).
- Docs planificación 2026-08-15: snapshot
  `docs/masterplan/REVIEW-2026-08-15-planificacion.md`; cola IDE-0019…0024
  sin IDE nuevas (Issues abiertos = 0; residuales eval/piloto).
- Barra de estado: clic en el basename abre la carpeta del `.bcproj`
  (mismo flujo que Ctrl+Shift+R); tooltip con ruta + hint.
- Barra de estado: basename del `.bcproj` (tooltip = ruta completa).
- Archivo → Abrir recientes: tips del submenú (anclar / carpeta / quitar)
  incluyen la ruta completa.
- Archivo → Abrir recientes: submenú por proyecto (Abrir / anclar / carpeta /
  quitar); misma gestión que Welcome.
- Tema `system`: secundarios Welcome/empty/Explain sin `min-height`/`padding`
  en QSS (evita pisar alturas polish_* / regresión CI 42px).
- Archivo → Abrir recientes: etiqueta = basename (★ si pin); tip sigue con ruta.
- Archivo → Abrir recientes: statusTip/tooltip con ruta (y «anclado» si pin).
- Welcome: tooltip de fila reciente honesto (ruta + clic abre · menú
  anclar/carpeta/quitar).
- Welcome: menú contextual de recientes → **Mostrar en carpeta** (sin abrir
  el proyecto).
- Welcome: anclar / desanclar proyectos recientes (★ arriba; JSON v2
  `files` + `pinned`).
- Welcome: quitar un reciente (Delete / Backspace / menú contextual).
- Welcome: abrir proyecto reciente con un clic (Enter sigue activo).
- Welcome: CTAs **Atajos…** / **Acerca de…** (fila help; mismos flujos que F1 /
  Ctrl+Shift+A).
- Tras **Exportar backup de revisiones…**, diálogo Abrir / Mostrar en carpeta
  (mismo patrón que export solución y Timeline).
- Backup de revisiones recuerda la última carpeta de destino
  (`last_backup_directory`).
- Atajos **Ctrl+Alt+B** (Exportar backup de revisiones) y **Ctrl+Alt+E**
  (Explicar candidata).
- Explicar candidata: tip en botón **Copiar**.
- Comparador: banner de soluciones desactualizadas incluye CTA **Calcular
  layout** (mismo flujo que Ctrl+Return).
- UAT / FLW-006 / RELEASE-SMOKE alineados con CTA banner outdated y ciclo
  `0.4.3.dev0`.
- Aplicar layout con soluciones desactualizadas: tip y diálogo recomiendan
  recalcular (banner / Ctrl+Return); guía rápida documenta el banner.
- Diálogo Aplicar outdated: **Calcular layout** (default) / Aplicar de todos
  modos / Cancelar.
- Exportar solución con outdated: tip honesto + diálogo **Calcular layout**
  (default) / Exportar de todos modos / Cancelar (mismo patrón que Aplicar).
- Explicar candidata con outdated: tip honesto + cabecera del diálogo avisa
  que describe la candidata vieja (sin bloquear; solo lectura).
- Comparador con outdated: tips de Re/Av Pág y Fijar referencia avisan que
  se navega/diff sobre candidatas viejas.
- Tema `system`: conserva tipografía de marca Welcome/About (`#welcomeBrand`
  Archivo 42px) sin cargar el QSS Industrial completo.
- Tema `system`: también conserva tipografía del empty Workspace
  (`#workspaceEmptyTitle` / `#workspaceEmptyBlurb`).
- Tema `system`: empty Workspace usa superficie/tinta LIGHT (contraste OK
  sobre canvas taller aunque la OS sea dark).
- Tema `system`: banner outdated usa danger/window LIGHT (aviso visible sin
  QSS Industrial completo).
- Tema `system`: `#welcomeClearRecent` conserva hover/focus LIGHT (anillo
  acento + tipografía UI) sin QSS Industrial completo.
- Tema `system`: `#welcomeRecentList` usa superficie/borde LIGHT (misma
  columna recientes que Clear Recent, contraste OK si la OS es dark).
- Tema `system`: `#welcomeRecentLabel` conserva tipografía SemiBold + muted
  LIGHT (cabecera de la columna recientes).
- Tema `system`: `#welcomeRoot` usa ventana LIGHT; tinta brand/subtitle/tagline
  scoped al root (contraste OK si la OS es dark).
- Tema `system`: `#welcomeRecentList` usa tinta + selección LIGHT (filas
  legibles sobre superficie parchment si la OS es dark).
- Tema `system`: CTAs `#primaryButton` de Welcome/empty/About/WhatsNew/
  Shortcuts/Explain usan ámbar LIGHT scoped (sin chrome Industrial global).
- Tema `system`: botones secundarios de Welcome/empty/Explain usan panel/borde
  LIGHT scoped (Open/Import/demo… / Copiar; Clear Recent conserva reglas
  propias).
- Tema `system`: `#aboutRoot` usa ventana LIGHT + tinta brand scoped; OK
  (`#primaryButton`) ámbar LIGHT.
- Tema `system`: `#whatsNewRoot` / `#shortcutsRoot` usan ventana LIGHT +
  heading/body/tabla LIGHT; OK ámbar.
- Tema `system`: `#explainSolutionRoot` usa ventana LIGHT + heading/body
  LIGHT; OK ámbar y **Copiar** secondary panel LIGHT (Preferences sigue
  chrome OS).
- Explorador: columna estirada al ancho del dock (sin `resizeColumnToContents`
  que sacaba el hit-test fuera del viewport en docks estrechos / CI offscreen).
- Calcular layout / CTA banner outdated: tip honesto
  (`tip.solve_layout_outdated`; mismo atajo Ctrl+Return).
- Vista previa de solución (Explorador) con outdated: tip honesto
  (`tip.preview_solution_outdated`; candidata vieja, sin bloquear).
- About reusa `#welcomeSubtitle` / `#welcomeTagline` para versión y blurb
  (misma jerarquía tipográfica que Welcome bajo system/light/dark).
- Import CSV/Excel recuerda la última carpeta de origen
  (`last_import_directory`; mismo patrón silencioso que export/backup).
- Abrir / Guardar como / recientes recuerdan carpeta de proyecto
  (`last_project_directory`).
- Comparar revisiones `.bcproj` recuerda la última carpeta examinada
  (`last_diff_directory`; mismo patrón silencioso que import/proyecto).
- Pack de plantillas de exportación (exportar/importar JSON) recuerda la
  última carpeta (`last_export_templates_directory`).

### Cambiado2

- Guía rápida y smoke de release: atajos de taller **Ctrl+Alt+M / K / X / C**
  (metadatos, kerf, intercambio, lista de corte) y veta en pieza; español de
  España (`puedes`, no `podés`).
- UAT Studio / algoritmos: checklist taller 0019–0024; Skyline en el
  pipeline multipanel; eval IDE-0007 marcada cerrada.
- Inventario: tip Añadir tablero aclara que la cantidad es stock de paneles, no varios IDs.
- Importar: tip piezas aclara que si hay plantilla de mapeo aplicable, la aplica.
- Importar: tip tableros aclara que si hay plantilla de mapeo aplicable, la aplica.
- Importar: tip piezas aclara que si cantidad > 1, crea varias con IDs únicos.
- Inventario: tip Añadir pieza aclara que si cantidad > 1, crea varias con IDs únicos.
- Edición: tip Duplicar aclara que si no está colocada y hay tableros, la coloca en el primero.
- Importar: tip piezas aclara que si hay tableros, las coloca en el primero.
- Inventario: tip Añadir pieza aclara que si hay tableros, la coloca en el primero.
- Edición: tip Duplicar aclara que si la pieza está colocada, la copia también.
- Inventario: tip Añadir pieza aclara que crea un proyecto vacío si no hay.
- Inventario: tip Añadir tablero aclara que crea un proyecto vacío si no hay.
- Importar: tip piezas aclara que crea un proyecto vacío si no hay.
- Timeline: tip exportar aclara que el formato JSON/CSV se recuerda.
- Exportar: tip solución aclara que las opciones se recuerdan entre sesiones.
- Proyecto: tip Nuevo aclara que las unidades se recuerdan entre sesiones.
- Proyecto: tip demo aclara que restaura Máx. soluciones si es 1 (se recuerda).
- Ayuda: tip Explicar candidata usa puedes (español de España).
- Edición: tip Invertir selección aclara que conserva el tablero de colocación.
- Edición: tip Quitar selección aclara que conserva el tablero de colocación.
- Edición: tip Seleccionar todas aclara que conserva el tablero de colocación.
- Ayuda: tip Explicar candidata aclara que la explicación es determinista (sin IA en red).
- Vista: tip del zoom en barra de estado aclara que Ctrl+0 ignora la selección.
- Vista: tip del zoom en barra de estado aclara que Ctrl+0 ajusta a todos los tableros.
- Proyecto: tip Guardar aclara que recuerda la última carpeta al pedir ruta.
- Timeline: tip de la lista aclara que el replay no aplica la candidata.
- Timeline: tip paso adelante aclara que no aplica la candidata.
- Timeline: tip paso atrás aclara que no aplica la candidata.
- Timeline: tip Inicio replay aclara que no aplica la candidata.
- Timeline: tip Play/Pausa aclara que no aplica la candidata.
- Comparar: tip solución siguiente aclara que no aplica la candidata.
- Comparar: tip solución anterior aclara que no aplica la candidata.
- Proyecto: status carpeta no disponible aclara que abre el explorador de archivos.
- Barra de estado: tip sin guardar aclara que abre el explorador de archivos.
- Barra de estado: tip del basename aclara que abre el explorador de archivos.
- Proyecto: tip Abrir carpeta aclara que abre el explorador de archivos.
- Calcular layout: tip aclara que la lista de candidatas no se puede deshacer.
- Calcular layout: tip aclara que sustituye las candidatas anteriores.
- Vista: tip Comparador aclara que se recuerda entre sesiones.
- Vista: tip Timeline aclara que se recuerda entre sesiones.
- Vista: tip Inspector aclara que se recuerda entre sesiones.
- Vista: tip Explorador aclara que se recuerda entre sesiones.
- Vista: tip barra de herramientas aclara que se recuerda entre sesiones.
- Vista: tip cuadrícula aclara que se recuerda entre sesiones.
- Recientes: tip Anclar aclara que se recuerda entre sesiones.
- Timeline: tip Limpiar filtros aclara que se recuerda entre sesiones.
- Timeline: tip velocidad replay aclara que se recuerda entre sesiones.
- Timeline: tip modo replay aclara que se recuerda entre sesiones.
- Timeline: tip Solo marcadores aclara que se recuerda entre sesiones.
- Timeline: tip Solo movimientos aclara que se recuerda entre sesiones.
- Timeline: tip Evento aclara que se recuerda entre sesiones.
- Timeline: tip Algoritmo aclara que se recuerda entre sesiones.
- Timeline: tip Periodo aclara que se recuerda entre sesiones.
- Timeline: tip Seguir aclara que se recuerda entre sesiones.
- Calcular layout: tip aclara que muestra progreso y se puede cancelar.
- CI: `apt-get` evita el mirror Azure (timeout; `archive.ubuntu.com`).
- Importar piezas: tip aclara que si Excel tiene varias hojas, pide cuál.
- Importar tableros: tip aclara que si Excel tiene varias hojas, pide cuál.
- Rehacer: tip aclara que cubre piezas, tableros o colocaciones.
- Deshacer: tip aclara que cubre piezas, tableros o colocaciones.
- Preferencias: tip Restaurar valores aclara que se aplica al aceptar.
- Importar piezas: tip aclara que ofrece guardar el mapeo como plantilla.
- Importar tableros: tip aclara que ofrece guardar el mapeo como plantilla.
- Eliminar: tip aclara que al borrar un tablero las piezas se conservan.
- Nuevo desde plantilla: tip aclara que pregunta si restaurar colocaciones.
- Aplicar layout: tip aclara que no se puede deshacer.
- Restaurar revisión: tip aclara que los cambios sin guardar se pierden.
- Timeline: tip Vaciar aclara que no se puede deshacer.
- Ayuda: tip Documentación aclara fallback a índice de docs o README.
- Preferencias: tip Abrir carpeta de configuración aclara que la crea si no existe.
- Ayuda: tip Novedades aclara que prioriza Añadido de Unreleased.
- Comparador: tip Fijar referencia aclara que se pierde al recalcular.
- Comparador: tip Solo completas aclara que el filtro es solo de esta sesión.
- Comparador: tip Ordenar aclara que el criterio es solo de esta sesión.
- Vista: tip Ajustar a tableros aclara que ignora la selección.
- Guardar como: tip aclara que si el archivo existe deja revisión en el anillo.
- Guardar: tip aclara que si el archivo existe deja revisión en el anillo.
- Timeline: tip Exportar historial aclara que ofrece abrir el archivo.
- Exportar: tip solución del Comparador aclara que ofrece abrir el archivo.
- Guardar como: tip aclara que pasa a ser el archivo actual.
- Preferencias: tip aclara que los cambios se aplican al aceptar.
- Backup de revisiones: tip aclara que ofrece abrir la carpeta exportada.
- Vista: tip Ajustar a selección aclara piezas seleccionadas o tablero enfocado.
- Exportar: tip pack de plantillas menciona JSON y filtro de cliente.
- Copiar ID: tip aclara Explorador, selección única o tablero enfocado.
- Diff .bcproj: tip menciona el diálogo y que puede restaurar una revisión del anillo.
- Timeline: tip Exportar historial menciona JSON/CSV y filtros actuales.
- Exportar: tip solución del Comparador menciona opciones de formato y vista previa.
- Importar piezas: tip menciona mapeo de columnas y vista previa.
- CI: cache de pip y cancela runs de PR supersedidos.
- Importar tableros: tip menciona mapeo de columnas y vista previa.
- Exportar: tip Importar pack menciona fusionar o reemplazar el catálogo.
- Ventana: tip Restablecer disposición aclara que guarda esa disposición.
- Recientes: tip fila Welcome anclada menciona confirmación si hay cambios sin guardar.
- Recientes: tip fila Welcome menciona confirmación si hay cambios sin guardar.
- Recientes: tip Quitar del menú aclara que no borra el archivo del disco.
- Recientes: tip Abrir menciona confirmación si hay cambios sin guardar.
- Abrir: tip Ctrl+O menciona confirmación si hay cambios sin guardar.
- Aplicar layout: tip aclara que sustituye las colocaciones actuales.
- Recientes: tip Quitar aclara que no borra el archivo del disco.
- Calcular layout: tip aclara que hace falta inventario de tableros y piezas.
- Aplicar layout: tip outdated menciona diálogo recalcular/aplicar/cancelar.
- Exportar solución: tip outdated menciona diálogo recalcular/exportar/cancelar.
- Restaurar revisión local: tip Ctrl+Alt+Y menciona confirmación.
- Renombrar selección: tip F2 menciona diálogo de nombre o ID.
- Importación: tip Eliminar plantilla de mapeo menciona confirmación.
- Exportar: tip Guardar plantilla menciona diálogo del nombre.
- Exportar: tip Eliminar plantilla menciona confirmación.
- Rotar: tip R aclara que la pieza debe estar colocada en un tablero.
- Plantilla: tip Renombrar menciona diálogo del nuevo nombre.
- Plantilla: tip Eliminar del catálogo menciona confirmación.
- Duplicar: tip aclara que asigna un ID único.
- Editar selección: tip menciona diálogo de ID y dimensiones.
- Añadir pieza: tip menciona diálogo de ID, dimensiones y cantidad.
- Añadir tablero: tip menciona diálogo de ID y dimensiones.
- Guardar: tip aclara que sin archivo en disco pide ruta (como Guardar como).
- Renombrar proyecto: tip menciona diálogo del nuevo nombre.
- Eliminar: tip menciona confirmación antes de borrar pieza o tablero.
- Preferencias: tip lista secciones globales (idioma/tema/unidades/cuadrícula/
  algoritmos/exportación).
- Pantalla de inicio: tip aclara que no cierra el proyecto abierto.
- Atajos: tip F1 menciona diálogo + filas contextuales del Timeline.
- Acerca de: tip menciona diálogo con la versión de Studio.
- Documentación: tip aclara guía rápida local abierta en la app del sistema.
- Novedades: tip aclara diálogo con highlights del CHANGELOG (no abre el archivo).
- Salir: tip menciona confirmación si hay cambios sin guardar.
- Recientes: tip Vaciar lista menciona confirmación (no borra archivos del disco).
- Plantilla: tip Guardar como plantilla menciona nombre + opción de colocaciones.
- Nuevo proyecto: tip menciona diálogo nombre/unidades + confirmación si hay
  cambios sin guardar.
- Plantilla: tip Nuevo desde plantilla menciona selector + confirmación si hay
  cambios sin guardar.
- Demo: tip menciona inventario de ejemplo + confirmación si hay cambios sin
  guardar.
- Comparador: tip «Solo soluciones completas» explica omitidas vs parciales.
- Guía rápida: sección Disposición (docks Ctrl+1…4, toolbar, restablecer
  Ctrl+Shift+W).
- Explorador / Comparador: tip Vista previa aclara que no aplica y apunta a
  Ctrl+Shift+Return para conservar.
- Comparador: tip Ordenar por lista criterios (ranking / piezas / huecos /
  tablero libre / puntuación).
- Timeline: tip Marcador menciona diálogo de nota (+ paso/algoritmo de replay);
  guía rápida documenta el botón.
- Guía rápida: sección Pantalla de inicio (CTAs, recientes, atajos Welcome).
- Guía rápida: sección Plantillas de proyecto (guardar / nuevo, colocaciones,
  vs plantillas de exportación).
- Guía rápida: sección Preferencias (pestañas globales, cuadrícula,
  carpeta de config); Consejos dejan de duplicar tema/idioma.
- Guía rápida: sección Exportar (formatos, plantillas, pack, abrir carpeta,
  banner desactualizado).
- Guía rápida: sección Workspace (overlay vacío, pan, zoom, nudge, selección);
  Consejos dejan de duplicar pan/nudge/selección.
- Guía rápida: sección Inspector (selección, métricas de layout, retales
  informativos, banner desactualizado).
- Guía rápida: sección Explorador (doble clic, menú contextual, colocar,
  vista previa).
- Guía rápida: sección Comparador (ordenar, completas, referencia, navigate,
  banner desactualizado, explicar).
- Timeline: tip Vaciar menciona confirmación; tip de lista (atajos + Ctrl+C)
  y tips del menú contextual copiar línea / payload.
- F1 Atajos: fila contextual Timeline Ctrl+C (copiar línea de evento) e intro;
  guía rápida alinea Ctrl+C = línea (payload vía menú contextual).
- F1 Atajos: filas contextuales de replay Timeline (Espacio / Inicio / ← / →)
  e intro que las menciona.
- Guía rápida: sección Timeline (Seguir, filtros, replay, export) y atajos
  contextuales de reproducción.
- Timeline: tips en combos de filtro (evento / algoritmo / periodo) y replay
  (modo / velocidad).
- Timeline: tips honestos en Seguir / Solo movimientos / Solo marcadores
  (ya no repiten solo la etiqueta).
- Barra de estado y tip Export del dock Timeline: atajos vía
  `with_native_shortcuts` (⌘ en macOS, no Ctrl+ literal).
- Guía rápida: **Ctrl+Shift+W** / **Ctrl+Shift+F2** / **Ctrl+Shift+L**,
  más **Acerca de** (**Ctrl+Shift+A**) y **Salir** (**Ctrl+Q**).
- Guía rápida: atajos de selección/edición (**Ctrl+A** / **Escape** /
  **Ctrl+Shift+I**, **Return**, **Ctrl+Shift+C**).
- Guía rápida: nudge de pieza con flechas / Shift+flechas; atajos de
  plantilla (**Ctrl+Shift+N** / **Ctrl+Shift+M**).
- Guía rápida: pan de cámara (medio / derecho / Espacio+arrastre) y Eliminar
  con Backspace o Delete.
- Tips Zoom +/− (menú/toolbar): mencionan rueda además del atajo
  (paridad con tip del % en barra).
- Guía rápida: barra de estado (basename, clic → carpeta, tip sin guardar,
  zoom) y atajo **Ctrl+Shift+R**.
- Tip del basename en barra de estado sin guardar: indica Guardar (Ctrl+S)
  para poder abrir la carpeta.
- Tip del % de zoom en barra de estado: incluye rueda y atajos
  (Ctrl+= / Ctrl+- / Ctrl+0).
- Docs: Preferencias bajo tema `system` = chrome OS (sin `#preferencesRoot`);
  DESIGN / SCR-006 / guía rápida + asserts.
- Docs planificación 2026-08-13: snapshot
  `docs/masterplan/REVIEW-2026-08-13-planificacion.md`; cola IDE-0019…0024
  vigente (sin IDE nuevas: residuales + backlog abierto; ola tips honesty
  Archivo/Edición/Ayuda/plantillas/outdated PRs ~457–490); ROADMAP /
  DOC-003 / DOC-004 / DOC-006 / MASTERPLAN / AI_CONTEXT / INDEX alineados.
- Docs planificación 2026-08-12: snapshot
  `docs/masterplan/REVIEW-2026-08-12-planificacion.md`; cola IDE-0019…0024
  vigente (sin IDE nuevas: residuales + backlog abierto; ola tips honesty
  Archivo/Edición/Ayuda/plantillas PRs ~457–473); ROADMAP / DOC-003 /
  DOC-004 / DOC-006 / MASTERPLAN / AI_CONTEXT / INDEX alineados.
- Docs planificación 2026-08-10: snapshot
  `docs/masterplan/REVIEW-2026-08-10-planificacion.md`; cola IDE-0019…0024
  vigente (sin IDE nuevas: residuales + backlog abierto; avance tips honesty
  Comparador/plantillas/demo + guía Disposición); ROADMAP / DOC-003 /
  DOC-004 / DOC-006 / MASTERPLAN / AI_CONTEXT / INDEX alineados.
- Docs planificación 2026-08-09: snapshot
  `docs/masterplan/REVIEW-2026-08-09-planificacion.md`; cola IDE-0019…0024
  vigente (sin IDE nuevas: residuales + backlog abierto; avance guía rápida
  Welcome…Explorador); ROADMAP / DOC-003 / DOC-004 / DOC-006 / MASTERPLAN /
  AI_CONTEXT / INDEX alineados.
- Docs planificación 2026-08-08: snapshot
  `docs/masterplan/REVIEW-2026-08-08-planificacion.md`; cola IDE-0019…0024
  vigente (sin IDE nuevas: residuales + backlog abierto; avance QoL Timeline/
  guía); ROADMAP / DOC-003 / DOC-004 / DOC-006 / MASTERPLAN / AI_CONTEXT /
  INDEX alineados.
- Docs planificación 2026-08-07: snapshot
  `docs/masterplan/REVIEW-2026-08-07-planificacion.md`; cola IDE-0019…0024
  vigente (sin IDE nuevas: residuales + backlog abierto); ROADMAP / DOC-003 /
  DOC-004 / DOC-006 / MASTERPLAN / AI_CONTEXT / INDEX alineados.
- Docs planificación 2026-08-06: snapshot
  `docs/masterplan/REVIEW-2026-08-06-planificacion.md`; cola IDE-0019…0024
  vigente (sin IDE nuevas: residuales + backlog abierto); ROADMAP / DOC-003 /
  DOC-004 / DOC-006 / MASTERPLAN / AI_CONTEXT / INDEX alineados.
- Docs planificación 2026-08-05: snapshot
  `docs/masterplan/REVIEW-2026-08-05-planificacion.md`; backlog IDE-0019…0024
  (swap, kerf, veta, Skyline multipanel, lista de corte, metadatos proyecto);
  ROADMAP / DOC-003 / DOC-004 / MASTERPLAN / AI_CONTEXT / INDEX alineados.
- Tips de Abrir / Guardar como / Import / Diff / Export solución·Timeline /
  pack plantillas avisan «recuerda la última carpeta» (mismo honesty que
  backup; prefs `last_*_directory` ya activas).
- Docs ciclo (`AI_CONTEXT`, MASTERPLAN, ROADMAP) alineados con `0.4.3.dev0`.
- Diálogo post-export: si destino es carpeta, copy «Carpeta creada» + **Abrir
  carpeta** (sin «Mostrar en carpeta» redundante).
- `make check` / `make lint` incluyen `ruff format --check` (mismo gate que CI).
- UAT / SCR-003 / SCR-005 / FLW-006 documentan backup (**Ctrl+Alt+B**) y
  Explicar candidata (**Ctrl+Alt+E**).
- Tip backup menciona carpeta recordada; piloto DT-0006 + SCR-007 alineados
  con open-after / `last_backup_directory`.
- Spike IDE-0007: MVP marca Copiar / atajo Ctrl+Alt+E.
- Diff `.bcproj`: botón **Comparar** como CTA primario (altura ≥36 + tip).
- Helper `polish_secondary_button`: Examinar (diff), carpeta de config (prefs),
  renombrar/eliminar plantilla (altura ≥36 + tip).
- Export / mapeo CSV: Guardar·Eliminar·pack plantillas e Eliminar mapeo con
  `polish_secondary_button`.
- Comparador: **Fijar como referencia** ≥36px; Explicar **Copiar** usa
  `polish_secondary_button`; DESIGN documenta el helper.
- Timeline: botones etiquetados de la fila de acciones ≥36 vía
  `polish_secondary_button` (transporte replay sigue compacto).
- Tras cambio de tema, `repolish_secondary_buttons` restaura alturas de
  secundarios (evita wipe light/dark → `system`).
- Welcome + empty Workspace: CTAs vía `polish_primary_button` /
  `polish_secondary_button` (sobreviven cambio de tema).
- Diff `.bcproj`: **Comparar** usa `polish_primary_button` (altura durable).
- UAT: checklist eval humana Explicar candidata (IDE-0007); DESIGN tipografía
  tabla corregida.

## 0.4.2 — 2026-08-02

### Añadido3

- Ayuda → Novedades cae a highlights de la última release si Unreleased está vacío.
- Piloto **DT-0006 opción D**: `boardcomposer-backup` + Proyecto → Exportar backup
  de revisiones… (`docs/ops/PILOT-DT-0006-backup.md`, DEC-0010).
- IDE-0007 MVP: Ayuda → **Explicar candidata…** (explicación determinista; spike
  `SPIKE-IDE-0007`, DEC-0011).
- `boardcomposer-backup`: epilog venv, aviso `.bcstudio.json` → sibling `.bcproj`.
- Explicar candidata: botón **Copiar** al portapapeles; guía rápida documenta
  backup + explicar.
- Explicar candidata: tras Copiar, status bar confirma «copiada al portapapeles».
- Tip de Explicar candidata menciona Copiar; piloto DT-0006 D marcado validado.

### Cambiado3

- Versión de Studio (Welcome / About) se lee de `pyproject.toml` — una sola fuente.
- Timeline: transport de replay y Marcador llevan statusTip (idle honesto sin solución).
- Fallbacks de Ayuda → Novedades (fichero ausente / vacío) respetan idioma UI.
- Docs ciclo (`AI_CONTEXT`, MASTERPLAN, SCR-001, ROADMAP) alineados con `0.4.2.dev0`.

## 0.4.1 — 2026-08-01

### Añadido4

- Proyecto → **Restaurar última revisión local…** (`Ctrl+Alt+Y`): atajo y
  enablement honesto sobre el anillo `.bcproj.revs/`.

### Cambiado4

- Anillo local `.bcproj.revs/`: `MAX_REVISIONS` 5 → **10**; FLW-005 deja de
  negar PNG/JPEG (ya soportados en export).
- Guía rápida alineada con atajos diarios (solve, export, import Excel, zoom,
  undo, docks) y nota ⌘ en macOS; MASTERPLAN apunta a la guía.
- Calcular layout exige ≥1 tablero y ≥1 pieza (tip/status honestos; no lanza
  solver vacío).
- Al abrir / nuevo / demo / plantilla / restaurar se vacía la pila undo/redo
  (evita deshacer comandos de otro proyecto).
- Guía rápida, FLW-006, SCR-005 y UAT documentan comparar/restaurar revisiones
  locales (`Ctrl+Shift+Y` / `Ctrl+Alt+Y`).

## 0.4.0 — 2026-07-31

### Añadido5

- Restaurar revisión local desde Comparar revisiones (anillo `.bcproj.revs/`):
  carga en memoria, misma ruta, dirty hasta Guardar; vacía undo/redo.
- Gate corto demo/release: `uat/RELEASE-SMOKE.md`.
- Spike DT-0006 (`docs/masterplan/spikes/SPIKE-DT-0006-historial-cloud.md`):
  opciones Git / sync / API / export; **sin cloud** hasta piloto.
- Mapa docs (`docs/README.md`), guía rápida usuario (`docs/user/GUIA-RAPIDA.md`)
  y checklist visual UAT (`uat/studio/CHECKLIST-VISUAL.md`). Ayuda →
  Documentación abre la guía de usuario.
- Tip dinámico Mostrar/Ocultar + status al toggle de la barra (Ctrl+Shift+K).
- Tip dinámico Mostrar/Ocultar + status al toggle de docks (Ctrl+1…4).
- Regresión UAT multi-candidata: `tests/test_uat_multi_candidate_flow.py`
  (demo→≥2 en Comparador/Explorador, Re/Av Pág, pin/diff, export solución
  con open-after). Checklist §4 marcado con enlace a esa suite.
- UAT Studio/multipanel: Resultado § cerrado; pendiente multipanel absorbido
  por checklist Studio.
- Al guardar un `.bcproj` existente, la barra de estado anuncia la revisión
  anterior conservada en el anillo local (Comparar revisiones).
- Regresión UI importación: `tests/test_dialog_chrome.py` valida preview por
  fila (estado `OK` y error visible), cerrando hueco residual de checklist visual.

### Cambiado6

- Overlay vacío del Workspace: tips/tooltips en CTAs (paridad con Welcome).
- Menú contextual Explorador: tips de status en Editar / Duplicar / Eliminar /
  Renombrar / Copiar ID / Añadir / Vista previa (además de Colocar / carpeta).
- Timeline «Limpiar filtros» anuncia status al vaciar filtros activos.
- Deshacer/Rehacer anuncian status (`status.undone` / `status.redone`); sin pila,
  reutilizan tips idle existentes.
- Editar tablero/pieza sin diffs anuncia status (`status.edit_unchanged`).
- Gate demo/release cerrado en `uat/RELEASE-SMOKE.md` (Studio manual OK).
- Welcome: tips/status en CTAs principales (nuevo, abrir, importar, demo, docs…).
- Explorador: tip honesto «Colocar» (ya colocada vs falta tablero); revelar
  carpeta usa `project_folder_unavailable`.
- Renombrar sin cambio de nombre anuncia status; colocar pieza sin returns mudos.
- Menú Recientes vacío muestra tip + Vaciar deshabilitado.
- DOC-006: métricas/umbrales por release; DOC-004: estimaciones IDE-0007/0008
  y DT-0006.
- `ROADMAP.md` raíz alineado con DOC-003/004: Fase 3 EP-001…003 marcadas
  entregadas; próximo foco DT-0006 / IA bajo demanda.
- UAT plataforma (`uat/plataforma/CHECKLIST.md`) marcado OK operativo
  (smoke batch+HTTP + 21 tests, 2026-07-30).
- Comparador: Re/Av Pág y Pin respetan el filtro visible (tips/enablement).
- Rotar: tip honesto si la pieza está seleccionada pero aún no colocada.
- Menú contextual Explorador: tip al deshabilitar Colocar / Abrir carpeta.
- DOC-010 / EP-003: rate-limit y mTLS diferidos hasta piloto nombrado.
- Raíz docs limpia: `TODO.md` / `DECISIONS.md` stubs → masterplan;
  `docs/estructura.md` redirige; `NOTEBOOK.md` marcado histórico.
  Ayuda → Documentación prioriza guía usuario sobre masterplan.
  Tip/status de docs habla de «guía rápida».
  UAT visual cerrado; DOC-003/DOC-006 alineados (revisiones ya entregadas).
- `DOC-006-DeudaTecnica` actualizado a `1.2.0` (29/07/2026): estado en verde,
  deuda abierta explícita `DT-0006` (historial cloud/multi-usuario) y próximos
  focos concretos por release.
- Sincronía UAT post-cierre: `CHECKLIST-FUNCIONAL` ya no describe la visual como
  «sin marcar», y `CHECKLIST-VISUAL` fija base en `main@3430698`.
- `uat/README.md`: separador de tabla en estilo markdownlint (`MD060`) para
  evitar ruido de lint en docs UAT.
- `DOC-004-Backlog` y comentario en `solution_validator.py` actualizados para
  reflejar estado post-Fase 3 y eliminar referencias al `TODO.md` ya stub.
- Tablas Markdown en `docs/` y `uat/`: eliminada línea vacía entre cabecera y
  separador (rompe render en GitHub/previewers).
- `board_ids` / `piece_ids` delegan en helper compartido `studio/unique_ids.py`
  (misma lógica casefold + sufijos `-2`, `-3`, …).
- Expansión por cantidad (`qty>1` → `base-1`…) unificada en
  `expand_ids_for_quantity`; diálogo Nuevo pieza e import CSV/XLSX la comparten.
  También reserva el id base tras expandir (evita colisión `LAT×3` + `LAT`).
- Strip de retales en export unificado: `prepare_solution_for_export` en Core;
  Studio y batch lo reutilizan (SCR-007 / EP-002).
- Parsers numéricos de import CSV/XLSX (`parse_positive_float` /
  `parse_positive_int`) compartidos en `studio/import_parse.py`.
- Campos opcionales de import (espesor / cantidad / material + defaults)
  unificados en `optional_positive_*` / `optional_string`.
- Resolución de cabeceras de import (`prepare_import_header_map` + mensaje
  de archivo vacío) compartida entre importers de tablero y pieza.
- Pipeline UI de import CSV/Excel en Studio: helpers compartidos para abrir
  archivo, resolver cabeceras (plantilla/mapeo) y refrescar tras importar.
- Export SVG reutiliza `panel_offsets` / `canvas_size_mm` de `export/common`
  (misma geometría que DXF/PDF); tests dedicados en `test_export_common.py`.
- Sets de IDs casefold (`casefolded_piece_ids` / `casefolded_board_ids`)
  compartidos entre commands y MainWindow.
- Test de contrato: `DEFAULT_SVG_PALETTE` refleja `LIGHT_CANVAS` (export /
  thumbnails alineados con el workspace claro).
- Colisión de IDs al renombrar/editar (`id_taken`) unificada en
  `studio/unique_ids.py` y usada desde MainWindow.
- Cobertura de revisiones `.bcproj`: checklist UAT funcional/visual ahora
  incluye `Ctrl+Shift+Y`, y test de integración valida que MainWindow abre
  `BcprojDiffDialog` con contexto de proyecto/ruta.
- Nuevo checklist UAT de plataforma (`uat/plataforma/CHECKLIST.md`) para
  operación sin UI: batch CLI, API HTTP, auth y smoke de regresión.
- Timeline registra `PieceMoved` con payload de movimiento/reasignación
  (pieza, origen/destino y panel) para trazabilidad de edición en Workspace.
- Timeline muestra `PieceMoved` en formato legible (`pieza: panel origen→destino,
  (x,y)→(x,y)`) y conserva metadatos adicionales en el detalle.
- Export CSV del Timeline incluye columnas específicas para `PieceMoved`
  (`piece`, `kind`, `from_*`, `to_*`, panel origen/destino) además de
  `payload_json`.
- Panel Timeline añade filtro rápido “Solo movimientos” para alternar
  `PieceMoved` ↔ todos los eventos sin abrir el combo de filtros.
- Panel Timeline añade filtro rápido “Solo marcadores” para alternar
  `TimelineMarked` ↔ todos los eventos.
- Filtros de Timeline (evento, algoritmo, periodo) persisten en preferencias
- Modo de reproducción del Timeline (colocaciones / fases) persiste en
  preferencias entre reinicios.
- Velocidad de autoplay del Timeline (lenta / normal / rápida) con selector
  en el dock y persistencia en preferencias.
- Timeline: toggle «Seguir» para auto-scroll a eventos nuevos (desactivable;
  persistido en preferencias).
- Export Timeline recuerda el último formato (JSON/CSV) y lo preselecciona
  en el diálogo de guardar.
- Timeline: atajos de reproducción con la lista enfocada (Espacio play/pausa,
  ←/→ paso, Inicio reset).
- Timeline muestra contador de eventos visibles (y total si hay filtros
  activos).
- Vaciar Timeline pide confirmación (con recuento de eventos) antes de
  borrar el historial.
- Timeline: menú contextual / Ctrl+C copia la línea del evento (o el payload
  JSON) al portapapeles.
- Timeline: botón «Limpiar filtros» restaura evento/algoritmo/periodo de un
  clic (habilitado solo con filtros activos).

### Corregido2

- `make run` arranca Studio (`python -m studio.app`); antes lanzaba la CLI
  y salía al instante. CLI corta: `make run-cli` / `make demo`.
- Toggle cuadrícula (Ctrl+G): tip dinámico Mostrar/Ocultar según estado +
  status «Cuadrícula visible/oculta» al cambiar.
- «Ajustar al tablero» muestra status honesto si no hay tableros (paridad con
  «Ajustar a la selección»; antes no-op silencioso si se invocaba).
- «Pantalla de inicio» deshabilitada si ya estás en Welcome; tip
  `already_on_welcome` (evita no-op de Ctrl+Shift+H).
- «Nuevo desde plantilla» (menú + Welcome) deshabilitado sin plantillas
  guardadas; tip `template_empty` en vez de atajo genérico + diálogo vacío.
- Zoom +/- deshabilitado al llegar al máximo/mínimo de cámara; tip honesto
  (antes el atajo seguía activo sin efecto visible).
- Seleccionar todas / Invertir deshabilitados sin piezas en canvas; Deseleccionar
  deshabilitado sin selección; tips honestos (antes Escape podía ser no-op
  silencioso).
- Acciones Edit (Eliminar / Duplicar / Editar / Renombrar / Copiar ID)
  deshabilitadas sin pieza, tablero o proyecto seleccionable; tips honestos
  en vez de atajo genérico con no-op vía menú.
- «Rotar» (R) deshabilitado sin pieza seleccionada (con placement); tip pide
  seleccionar pieza en vez de no-op silencioso.
- «Calcular layout» deshabilitado sin proyecto; tip honesto (antes mostraba
  atajo genérico sin contexto).
- «Ajustar al tablero» deshabilitado sin tableros/proyecto; tip honesto en vez
  de atajo genérico.
- «Ajustar a la selección» deshabilitado sin selección/foco de tablero; se
  activa al seleccionar pieza o enfocar tablero.
- Re/Av Pág sin soluciones: tip vuelve a «calcula layout» (antes decía «1
  candidata visible» incluso con 0).
- Export Timeline ahora respeta filtros activos para enablement (si filtro
  deja 0 eventos, menú/botón quedan deshabilitados).
- Welcome: botón «Vaciar lista» ahora muestra tip/shortcut cuando hay
  recientes y mensaje honesto cuando está deshabilitado.
- Atajo/acción «Vaciar recientes» también queda deshabilitado sin recientes y
  muestra estado honesto (evita no-op silencioso).
- Timeline filtrado a 0 eventos: Exportar se deshabilita, pero «Vaciar» sigue
  activo si existe historial global.
- Menú/atajo `Exportar Timeline` ahora se resincroniza al cambiar filtros del
  panel Timeline (antes podía quedar stale hasta nuevo evento).
- Undo / Redo: con historial vacío quedan deshabilitados y su tip explica
  «no hay acciones para deshacer/rehacer» (antes mantenían tip genérico).
- «Abrir carpeta del proyecto» tip pide guardar cuando aún no hay `.bcproj`
  en disco (antes repetía el tip de abrir carpeta estando deshabilitado).
- Guardar / Guardar como / Guardar plantilla / Renombrar proyecto
  deshabilitados sin proyecto abierto; tips honestos.
- Timeline: «Vaciar» deshabilitado sin eventos; tip explica el vacío (mismo
  patrón que Exportar).
- Comparador: ordenar y «solo completas» deshabilitados sin candidatas; tip
  pide Ctrl+Return. Tip del pin distingue 0 / 1 / ≥2 soluciones.
- Export Timeline deshabilitado sin eventos (menú + botón del dock); tip
  explica el vacío. Arranque: `bootstrap_ui_font` evita warning `Sans Serif`
  antes de construir widgets.
- Tema «Sistema»: ya no fuerza la familia ficticia `Sans Serif` (warning
  Qt/`qt.qpa.fonts` en macOS y CI offscreen); usa Source Sans 3 bundled.
- Comparador: «Fijar como referencia» solo con >=2 candidatas; tips de
  Aplicar/Exportar/Re-Av Pág explican por qué están deshabilitados.
- Acciones sin candidata útil quedan deshabilitadas: `Aplicar layout` y
  `Exportar` solo con >=1 solución; `Re/Av Pág` solo con >=2.
- Exportar historial del **Timeline**: tras guardar, mismo diálogo
  «Abrir archivo» / «Mostrar en carpeta» que al exportar una solución.
- Tips del Comparador con ≥2 candidatas: post-solve menciona Re/Av Pág y
  «Fijar referencia»; con 1 sola, apunta al demo; tooltip del botón pin;
  `diff.need_two` indica Ctrl+Shift+D.
- Tras Calcular layout, el **Comparador** sale al frente (Ctrl+4) y el tip
  menciona **Exportar Ctrl+Shift+E**; sin layout, el tip de export/aplicar
  indica el camino Ctrl+Return → Exportar/Aplicar.
- **Re Pág / Av Pág** con una sola candidata visible: tip claro («solo hay 1…
  no tienen otra») en vez de «No hay soluciones calculadas»; si el filtro del
  Comparador deja la lista vacía, lo dice.
- Tras Calcular layout con **1 sola** candidata aceptada, el status lo dice
  claro («única candidata… no hay más distintas») con generadas/únicas —
  no se confunde con el límite de Preferencias.
- Proyecto demo (**Ctrl+Shift+D**): si `Máx. soluciones` era 1, se restaura
  al default (20) para que Calcular layout muestre el Comparador / PgUp.
- Crash macOS (SIGSEGV en `QDockWidget::raise`): Timeline/Comparador se
  tabifican **después** de `addDockWidget`; `raise_()` va diferido y no
  toca docks ocultos/destruidos.
- Cuando hay más candidatas aceptadas que visibles por `Máx. soluciones`,
  Studio avisa en status (`mostrando n/m`) para evitar confusión en UAT.
- Piezas sin colocar (p. ej. T* omitidas del layout) se pueden pegar/colocar
  en el tablero enfocado del Explorador (menú contextual o doble clic);
  valida material/espesor y muestra el motivo si no caben.
- Colocar en tablero: el destino sobrevive al seleccionar la pieza (antes el
  clic en T* borraba el foco del tablero y deshabilitaba la acción).
- Drag entre paneles: exige mismo espesor y material (antes solo geometría;
  se podía soltar 18 mm en Tablex 5 mm).
- Explorador: vista previa de solución (doble clic / Enter) — ya no se
  reconstruye el árbol al seleccionar (borraba el ítem y mataba el segundo
  clic del doble clic).
- **R** rota la pieza seleccionada en el Workspace (el atajo QAction no
  llegaba con foco en el canvas); `rotated`/`rotation` quedan sincronizados.
- Atajos en macOS: tips y Ayuda → Atajos muestran ⌘ (Command) en vez de
  texto `Ctrl+…` (Qt ya mapeaba `Ctrl`→⌘; la UI inducía a pulsar Control ⌃).
  Acordes `Ctrl+…` usan `ApplicationShortcut`; teclas sueltas (R, F2…) no.

### Añadido6

- Exportación: recuerda la última carpeta de destino (`last_export_directory`
  en `preferences.json`); el diálogo de guardar (solución y Timeline) reabre
  ahí si la carpeta sigue existiendo.
- Plantillas de proyecto: renombrar desde el diálogo **Nuevo desde plantilla**
  (SCR-005).
- Plantillas de proyecto: restaurar colocaciones al crear desde plantilla
  (si las hay) y eliminar plantilla desde el diálogo de elección (SCR-005).
- Preferencias: i18n completo del diálogo (pesos, export, temas, estrategias;
  SCR-006).
- Comparador: highlights «mejor en» incluyen tablero libre, largo y ancho
  (además de piezas / huecos / score).
- Comparador: **Re Pág / Av Pág** siguen el orden y filtro visibles de la
  tabla (no solo el ranking del solver).
- Comparador: la referencia fijada se marca en la tabla y miniaturas
  (`Ref n` / fondo; SCR-003).
- Anillo de revisiones locales al guardar `.bcproj` (carpeta
  `.<nombre>.bcproj.revs/`, máx. 5); el diálogo de diff ofrece la última
  revisión vs el proyecto abierto.
- Studio: **Proyecto → Comparar revisiones .bcproj…** (`Ctrl+Shift+Y`) —
  UI sobre `diff_bcproj` (proyecto abierto vs archivo, o dos archivos).
- Contenedor HTTP de referencia (EP-003 / SPR-003): `Dockerfile`,
  `docker-compose.yml`, `scripts/serve_docker.sh`; amenazas en DOC-010.
- Diff estructural `.bcproj` (FLW-006): `boardcomposer-diff` / `diff_bcproj` — meta, tableros, piezas, placements.
- Adaptador HTTP opcional `boardcomposer-serve` (EP-003 / SPR-001):
  Flask sobre `api.v1` — `/health`, `/v1/run`, `/v1/openapi.json`;
  auth por `BOARDCOMPOSER_API_KEY`.
- Batch `--list` / `--dry-run` (EP-002 / SPR-003): lista explícita de
  paths + manifiesto sin solver; sample `data/samples/batch_jobs.list`.
- Batch headless `boardcomposer-batch` (EP-002 / SPR-001): carpeta CSV /
  `.bcproj` → exports + `manifest.json`, perfil JSON, exit 0/1/2;
  `scripts/batch_samples.sh` y `data/samples/batch_inbox/`.
- API `v1.1.0` (EP-001 / SPR-003): `load_project` / `run` aceptan `.bcproj`
  (stock + piezas); migraciones ADR-015 en Core (`boardcomposer.io.bcproj`),
  compartidas con Studio; sample `data/samples/multipanel_demo.bcproj`.
- DOC-009 — formatos de intercambio API `v1` (EP-001 / SPR-002): CSV de
  piezas, JSON/CSV/SVG de solución alineados a Core.
- API Python pública `boardcomposer.api.v1` (EP-001 / SPR-001):
  `load_project` → `solve` → `export_json|svg|csv`, `run`;
  tests de contrato y `examples/api_v1_minimal.py` (sin Studio/Qt).
- `AddBoardCommand` / `AddPieceCommand`: añadir tablero o pieza(s) es
  deshacible (Ctrl+Z), cerrando la deuda de FLW-006 / ADR-008.
- `StockPanel.quantity` como inventario de unidades físicas.
- `PanelReference` para asignar colocaciones a tipo e instancia de panel.
- Packing MaxRects sobre múltiples paneles y tipos de espesor compatible.
- Validación de referencia, límites, espesor y solapes por panel físico.
- Estado completo/parcial en `ValidationResult`.
- Métricas de área usada y desperdicio por panel consumido.
- Persistencia Studio versión 2 compatible con proyectos versión 1.
- Cantidad y espesor editables en tableros y piezas de Studio.
- Disposición visual y exportación SVG de paneles lado a lado.
- ADR-014 con el contrato multipanel.
- Compatibilidad de **material** (además de espesor) entre pieza y panel,
  validada en el solver y enrutada por `multi_panel_maxrects`.
- Búsqueda de órdenes de panel (`panel_ordering.py`) como eje adicional del
  generador MaxRects, junto a heurísticas y órdenes de pieza.
- **Retales aprovechables** (`Offcut`) reportados de forma informativa por
  panel consumido, en Inspector, SVG y presentadores JSON/texto (ADR-016).
- Soluciones **parciales**: piezas que no caben se reportan como
  `omitted_piece_ids` en vez de descartar toda la solución.
- Migraciones explícitas y versionadas de `.bcproj`, con
  `UnsupportedProjectVersionError` para ficheros de una versión futura
  desconocida (ADR-015).
- Importación de inventario de tableros desde CSV
  (`Proyecto → Importar inventario de tableros (CSV)…`), con vista previa,
  validación por fila y detección de duplicados.
- Campo de cantidad al crear una pieza nueva, generando varios ids
  correlativos de una sola vez.
- Movimiento y reasignación interactiva de piezas entre paneles físicos
  distintos desde el Workspace, arrastrando la pieza sobre el panel destino.
- Identificador e instancia de panel físico visibles en el Inspector de
  pieza.
- Resaltado de "puntos clave" (mejor solución por métrica) en el comparador
  de soluciones de Studio (SCR-003).
- Diagnóstico con estadísticas del solver cuando no se encuentra ninguna
  solución.
- Suite de pruebas de interacción Qt para el Workspace (arrastre,
  reasignación de panel, selección, reversión de movimientos inválidos).
- Script de benchmarks reproducibles para `multi_panel_maxrects`
  (`scripts/benchmark_multipanel_maxrects.py`).
- Generador exacto CP-SAT de un solo panel (opcional,
  `pip install 'boardcomposer[cp_sat]'`, estrategia `exact`, ADR-017).
- Comparador: ordenar por métrica y filtrar «solo completas» (SCR-003).
- Exportación DXF y PDF de la solución seleccionada (además de SVG).
- Importación de piezas desde CSV (`Proyecto → Importar piezas (CSV)…`).
- Revisión UI `docs/masterplan/ui/REVIEW-2026-07-17.md`.
- Preferencias de Studio (SCR-006): estrategia y pesos de scoring en
  `~/.boardcomposer/preferences.json` (`Editar → Preferencias…`).
- Miniaturas SVG sincronizadas en el comparador de soluciones (misma escala).
- Importación CSV/Excel (`.xlsx`) de tableros y piezas (FLW-002), sin
  dependencias extra (lector OOXML mínimo).
- Panel de diferencias del comparador (SCR-003): métricas y colocaciones
  respecto a una solución de referencia fijable.
- Exportación JSON y CSV de la solución seleccionada (SCR-007).
- Preferencias ampliadas SCR-006: tema (sistema/claro/oscuro), mostrar
  cuadrícula y tamaño de grid persistidos en `preferences.json`.
- Pantalla de inicio SCR-001 con acciones principales, recientes
  persistidos y acceso a preferencias/ejemplo.
- Diálogo de exportación SCR-007 con formato, opciones (métricas,
  explicación, retales), vista previa y recuerdo de la última elección.
- Preferencias SCR-006: idioma (es/en), unidades (mm/cm/in) aplicadas a
  inspector, explorador y formularios; defaults de exportación editables.
- Miniaturas reales de proyectos recientes en la pantalla de inicio
  (SCR-001): SVG del layout del `.bcproj` más fecha de modificación.
- Vista previa gráfica SVG embebida en el diálogo de exportación
  (SCR-007), actualizada al cambiar formato u opciones.
- Idioma es/en aplicado a menús, docks, Inspector y comparador (SCR-006).
- Plantillas de exportación nombradas en el diálogo SCR-007
  (`~/.boardcomposer/export_templates.json`).
- i18n es/en de diálogos (export/import) y mensajes de la barra de estado.
- i18n es/en de formularios Nuevo/Editar tablero y pieza.
- i18n es/en del panel de diferencias del comparador (SCR-003).
- Perfiles de exportación por cliente (plantillas SCR-007 con campo
  `client` y filtro en el diálogo).
- Tema visual «Industrial madera»: tokens + QSS (claro/oscuro), fuentes
  Archivo / Source Sans 3, y pantalla de inicio brand-first (`docs/DESIGN.md`).
- Colores del canvas/workspace alineados al tema (tablero, pieza, selección,
  validación y grid).
- Paleta SVG Industrial madera en exportación y miniaturas (inicio,
  comparador, vista previa de export).
- Compartir plantillas de exportación entre equipos (pack JSON).
- Plantillas de proyecto (guardar / nuevo desde plantilla).
- Accesos a documentación y novedades (menú Ayuda + pantalla de inicio).
- Preferencias avanzadas: tope de soluciones y progreso al calcular layout
  (FLW-003 / SCR-006).
- Cancelación cooperativa del solver (`CancellationToken`) con botón
  Cancelar en el diálogo de progreso de layout (FLW-003).
- Timeline MVP (ADR-005): dock alimentado por el Event Bus (ADR-003) con
  filtro por tipo de evento y vaciado; publicación de hechos clave
  (proyecto, CSV, cálculo, selección, export, workspace).
- Reproducción paso a paso de colocaciones de la solución seleccionada
  en el Timeline (Inicio / ◀ / ▶ / Play), sin mutar el proyecto.
- Detección de soluciones desactualizadas al editar el proyecto (FLW-006):
  banner en el Comparador, aviso al aplicar y eventos `ProjectModified` /
  `SolutionsMarkedOutdated`.
- Comparador sincronizado con la reproducción del Timeline: el panel de
  diferencias muestra el divergencia paso a paso vs la referencia (SCR-003).
- Trazas de algoritmo del solver (`SolveTrace`): el Timeline registra
  `AlgorithmStarted` / `AlgorithmFinished` / `EvaluationFinished`, y el
  replay etiqueta el generador y la pieza actual (ADR-005).
- Exportación del historial del Timeline a JSON/CSV (menú Exportar y botón
  en el dock) respetando el filtro activo.
- Instrumentación de fallos de colocación MaxRects (`incompatible` / `no_fit`)
  en la traza del solver y el Timeline (`PlacementFailed` + resumen).
- Filtro del Timeline por algoritmo y métricas temporales (`duration_ms`) en
  `AlgorithmFinished` / `EvaluationFinished` (ADR-005).
- Marcadores/anotaciones de usuario en el Timeline (`TimelineMarked`) con
  nota libre y contexto opcional del replay (algoritmo, pieza, paso).
- Filtro del Timeline por intervalo temporal (presets 1/5/15 min y 1 h),
  respetado también al exportar (`since` / `period_seconds`).
- Instrumentación de fallos de colocación Skyline (`no_fit`) en la traza
  y el Timeline; captura activa para todos los generadores instrumentados.
- Reproducción de fases del solver en el Timeline (modo Colocaciones /
  Fases): recorre `SolveTrace` y sincroniza solución/pieza cuando aplica.
- Clic en un hecho del Timeline para buscar contexto (algoritmo → solución,
  pieza fallida, índice de solución, nota de marcador).
- Asistente de mapeo de columnas al importar CSV/Excel cuando no se
  reconocen cabeceras obligatorias (FLW-002).
- Selector de hoja al importar libros Excel con varias hojas; el preview
  muestra el id aunque la fila sea inválida.
- Importación CSV/Excel de tableros y piezas deshacible (Ctrl+Z) con
  `ImportBoardsCommand` / `ImportPiecesCommand`.
- Plantillas de mapeo de columnas al importar CSV/Excel: se guardan y
  reaplican automáticamente cuando el archivo trae las mismas cabeceras.
- Tras exportar una solución, diálogo para abrir el archivo o mostrar su
  carpeta; eventos `ExportStarted` / `ExportFailed` en el Timeline (FLW-005).
- Eliminar plantillas de mapeo de columnas desde el asistente de
  importación CSV/Excel.
- Duplicar la pieza seleccionada (`Editar → Duplicar pieza`, Ctrl+D) con
  undo/redo.
- Diálogo de cambios sin guardar con nombre del proyecto, ruta o aviso de
  «aún no guardado», botones traducidos y error explícito si falla el
  guardado.
- Diálogo «Nuevo proyecto» con nombre y unidades; `project_id` único y
  evento `WorkspaceOpened` al abrir el Workspace (FLW-001).
- Editar pieza o tablero con undo/redo (`EditPieceCommand` /
  `EditBoardCommand`), actualizando ids en colocaciones.
- Menú contextual en el Explorador: editar/duplicar/eliminar pieza,
  editar tablero, añadir en categorías y vista previa de solución.
- Eliminar tablero desde el Explorador con undo (`DeleteBoardCommand`);
  se quitan colocaciones del tablero y se conservan las piezas.
- Renombrar proyecto (`Proyecto → Renombrar…` o clic derecho en la raíz
  del Explorador) con undo, sin marcar soluciones como desactualizadas.
- Diálogo **Ayuda → Atajos de teclado…** con catálogo compartido
  (`studio/keyboard_shortcuts.py`); incluye atajos de archivo (Ctrl+N/O/S)
  y preferencias además de undo/redo/rotar/duplicar/eliminar.
- Menú **Ver**: Ajustar al tablero (Ctrl+0) y Mostrar cuadrícula (Ctrl+G),
  persistiendo `show_grid` sin resetear el zoom.
- Vaciar lista de proyectos recientes desde **Archivo → Abrir recientes**
  o la pantalla de bienvenida (confirma; no borra ficheros).
- Menús **Generar** y **Comparar** poblados (Calcular layout; navegar/aplicar
  solución); se elimina el menú Herramientas vacío.
- Menú **Ver**: Acercar / Alejar (Ctrl+= / Ctrl+-), además de ajustar y
  cuadrícula.
- Higiene de proyectos recientes: se podan rutas inexistentes al refrescar
  el menú/bienvenida, y se quita la entrada si falla al abrir.
- Tips en la barra de estado al pasar el ratón sobre las acciones de menú
  (`setStatusTip`, i18n es/en).
- Ruta del proyecto en la barra de estado (permanente) y
  **Proyecto → Abrir carpeta del proyecto** (también en el Explorador).
- **Editar → Seleccionar todas las piezas** (Ctrl+A) en el Workspace.
- **Editar → Deseleccionar piezas** (Escape) para limpiar la selección del
  canvas.
- **Editar → Invertir selección** (Ctrl+Shift+I) en el Workspace.
- CTA de primeros pasos en el Workspace cuando el proyecto no tiene
  tableros ni piezas (añadir/importar).
- Barra de herramientas principal (archivo, undo, zoom, generar, comparar,
  exportar) con toggle en **Ver**.
- Persistencia de geometría de ventana y disposición de docks/toolbar en
  preferencias (se restaura al reabrir Studio).
- Clic izquierdo en el canvas vacío (o fuera de una pieza) deselecciona.
- Duplicar tablero desde el menú contextual del Explorador (con undo).
- Contadores en cabeceras del Explorador: Tableros/Piezas/Soluciones `(n)`.
- Selección de pieza en el Workspace se refleja en el Explorador (y se limpia
  al deseleccionar).
- Selección desde el Explorador: Inspector de pieza completo (posición/panel) y
  al elegir un tablero se limpia la selección del canvas.
- Confirmación al eliminar una pieza (menú, Backspace o Explorador), alineada
  con la de tableros.
- Seleccionar un tablero en el Explorador lo resalta y centra en el Workspace.
- Clic en un tablero del canvas lo enfoca y sincroniza Explorador e Inspector.
- Menú Ver: mostrar/ocultar Explorador, Inspector, Timeline y Comparador.
- Nivel de zoom del Workspace como porcentaje en la barra de estado.
- Desplazar el Workspace con el botón medio del ratón (también sobre piezas).
- Doble clic en una solución del Explorador para verla en vista previa.
- Tecla Delete como atajo alternativo a Backspace para eliminar pieza;
  Ayuda → Atajos muestra también las secuencias alternativas.
- Menú Ver → Restablecer disposición de ventana (docks, toolbar y tamaño).
- Copiar ID de pieza/tablero desde el menú contextual del Explorador.
- Renombrar pieza/tablero desde el menú contextual del Explorador (con undo).
- Desplazar el Workspace con Espacio + arrastre (además de botón medio/derecho).
- Centrar la cámara al seleccionar una pieza en el Explorador.
- Renombrar con F2 la pieza, tablero o proyecto seleccionado.
- Doble clic en pieza/tablero del canvas para editar (vacío ajusta la vista).
- Mover la pieza seleccionada con las flechas (Shift = 10 mm).
- Editar pieza/tablero seleccionado con Enter (Editar…).
- Icono propio de BoardComposer Studio (ventana / Acerca de).
- Ver → Ajustar a la selección (Ctrl+Shift+0).
- Copiar ID de la pieza/tablero seleccionado (Ctrl+Shift+C).
- Shift+flechas mueven la pieza según el tamaño de cuadrícula.
- Ctrl+D duplica la pieza o el tablero seleccionado/enfocado.
- Delete/Backspace elimina la pieza o el tablero seleccionado/enfocado.
- Re Pág / Av Pág navegan entre soluciones candidatas (Comparar).
- Ctrl+Shift+Return aplica la solución candidata al proyecto.
- Ctrl+Shift+E exporta la solución seleccionada.
- Ctrl+Shift+P abre el diálogo para añadir una pieza.
- Ctrl+Shift+B abre el diálogo para añadir un tablero.
- Ctrl+Shift+O importa piezas desde CSV o Excel.
- Ctrl+Shift+T importa inventario de tableros desde CSV o Excel.
- Ctrl+Shift+L exporta el historial del Timeline.
- Ctrl+Shift+H vuelve a la pantalla de inicio.
- Ctrl+Shift+R abre la carpeta del archivo `.bcproj`.
- F1 abre el catálogo de atajos de teclado.
- Ctrl+Shift+W restablece la disposición de docks, toolbar y ventana.
- Ctrl+Shift+N crea un proyecto desde una plantilla.
- Ctrl+Shift+M guarda el proyecto actual como plantilla.
- Ctrl+Shift+U abre las novedades del CHANGELOG.
- Ctrl+Shift+D abre el proyecto de ejemplo.
- Shift+F1 abre la documentación local.
- Ctrl+Shift+A abre Acerca de BoardComposer.
- Ctrl+Shift+F2 renombra el proyecto actual.
- Ctrl+Q cierra BoardComposer Studio.
- Ctrl+Shift+X vacía la lista de proyectos recientes.
- Ctrl+Shift+K muestra u oculta la barra de herramientas.
- Ctrl+1 muestra u oculta el Explorador.
- Ctrl+2 muestra u oculta el Inspector.
- Ctrl+3 muestra u oculta el Timeline.
- Ctrl+4 muestra u oculta el Comparador de soluciones.
- Tip de estado de Calcular layout incluye Ctrl+Return.
- Tip de estado de Guardar incluye Ctrl+S.
- Tip de estado de Mostrar cuadrícula incluye Ctrl+G.
- Tip de estado de Deshacer incluye Ctrl+Z.
- Tip de estado de Rehacer incluye Ctrl+Shift+Z.
- Tip de estado de Rotar pieza incluye R.
- Importación CSV de piezas ya no apila todas en la misma esquina.
- Tip de estado de Abrir incluye Ctrl+O.
- Cierre de Studio tolera Ctrl+C / SIGINT sin traceback en closeEvent.
- Tip de estado de Nuevo proyecto incluye Ctrl+N.
- Tip de estado de Guardar como incluye Ctrl+Shift+S.
- Tip de estado de Preferencias incluye Ctrl+,.
- Tip de estado de Ajustar al tablero incluye Ctrl+0.
- Tip de estado de Ajustar a la selección incluye Ctrl+Shift+0.
- Tip de estado de Acercar incluye Ctrl+=.
- Tip de estado de Alejar incluye Ctrl+-.
- Tip de estado de Seleccionar todas las piezas incluye Ctrl+A.
- Tip de estado de Deseleccionar piezas incluye Escape.
- Tip de estado de Invertir selección incluye Ctrl+Shift+I.
- Tip de estado de Duplicar incluye Ctrl+D.
- Tip de estado de Editar selección incluye Return.
- Tip de estado de Renombrar selección incluye F2.
- Tip de estado de Copiar ID de selección incluye Ctrl+Shift+C.
- Tip de estado de Eliminar incluye Backspace o Delete.
- Tip de estado de Solución anterior incluye Re Pág / Page Up.
- Tip de estado de Solución siguiente incluye Av Pág / Page Down.
- Tip de estado de Aplicar layout incluye Ctrl+Shift+Return.
- Tip de estado de Exportar solución incluye Ctrl+Shift+E.
- Tip de estado de Exportar Timeline incluye Ctrl+Shift+L.
- Tip de estado de Salir incluye Ctrl+Q.
- Tip de estado de Restablecer disposición de ventana incluye Ctrl+Shift+W.
- Tip de estado de Atajos de teclado incluye F1.
- Tip de estado de Novedades incluye Ctrl+Shift+U.
- Tip de estado de Documentación incluye Shift+F1.
- Tip de estado de Acerca de incluye Ctrl+Shift+A.
- Tip de estado de Vaciar lista de recientes incluye Ctrl+Shift+X.
- Tip de estado de Barra de herramientas incluye Ctrl+Shift+K.
- Tip de estado de Explorador incluye Ctrl+1.
- Tip de estado de Inspector incluye Ctrl+2.
- Tip de estado de Timeline incluye Ctrl+3.
- Tip de estado de Comparador de soluciones incluye Ctrl+4.
- Tip de estado de Nuevo proyecto demo incluye Ctrl+Shift+D.
- Tip de estado de Pantalla de inicio incluye Ctrl+Shift+H.
- Tip de estado de Nuevo desde plantilla incluye Ctrl+Shift+N.
- Tip de estado de Guardar como plantilla incluye Ctrl+Shift+M.
- Tip de estado de Renombrar proyecto incluye Ctrl+Shift+F2.
- Tip de estado de Abrir carpeta del proyecto incluye Ctrl+Shift+R.
- Tip de estado de Añadir tablero incluye Ctrl+Shift+B.
- Tip de estado de Añadir pieza incluye Ctrl+Shift+P.
- Tip de estado de Importar inventario de tableros incluye Ctrl+Shift+T.
- Tip de estado de Importar piezas incluye Ctrl+Shift+O.
- CI y deps de desarrollo fijan `ruff==0.15.22` para evitar roturas con 0.16.

### Cambiado7

- Fase 3 descompuesta en EP-001…003 (API, batch, integraciones);
  DOC-003/004, INDEX y ROADMAP enlazados; IDE-0006 → 🔵 P1.
- Preview import CSV: filas con error usan `invalid_fill` del tema canvas
  (Industrial madera light/dark) en vez de un rosa fijo.
- `polish_dialog_button_box` también en import/preview, mapeo, plantillas y
  ayuda (What's New / About / Atajos).
- Inspector + diálogos: `#inspectorPanel`, OK primario en formularios,
  checkbox/button-box tokenizados; preview export sin QSS inline.
- FLW-006 / DOC-003: añadir tablero/pieza pasa por Command (undo dedicado).
- Workspace empty overlay + chrome docks/toolbar alineados a Industrial
  madera (targets CTA, títulos de dock, splitter).
- Tema Industrial madera: CTA light con tinta sobre ámbar (WCAG AA), focus
  visible en botones/listas, targets Welcome y banner outdated con mejor
  contraste en dark.
- DOC-003 Roadmap v1.2 alineado con Studio (Fase 2 núcleo operativo; Fase 3
  como siguiente bloque; prioridades P0/P1 actualizadas).
- ROADMAP Fase 2, checklist UAT Studio y DOC-004 (IDE-0002/0005) alineados
  con el Studio tras el sync SCR/FLW.
- FLW-001 Crear proyecto alineado con el Studio real (Ctrl+N, diálogo
  nombre/unidades, demo/plantilla y `ProjectCreated`).
- FLW-002 Importar CSV/Excel alineado con el Studio real (Ctrl+Shift+T/O,
  mapeo/plantillas, preview, undo y `CsvImported`).
- FLW-005 Exportar alineado con el Studio real (Ctrl+Shift+E, diálogo
  SCR-007, Timeline Ctrl+Shift+L y post-export abrir/revelar).
- FLW-004 Comparar alineado con el Studio real (navegación de candidatas,
  diffs ≥2, referencia, apply/export y banner outdated).
- FLW-003 Generar soluciones alineado con el Studio real (progreso
  cancelable, ranking/`max_solutions`, 0/1/N candidatas y eventos Timeline).
- SCR-007 Exportación alineada con el Studio real (diálogo de solución,
  formatos SVG/DXF/PDF/JSON/CSV, plantillas, Timeline aparte).
- SCR-006 Preferencias alineada con el Studio real (grupos, campos,
  `preferences.json`, apply al OK y límites).
- SCR-001 Pantalla de inicio alineada con el Studio real (hero brand-first,
  CTAs, recientes con miniatura y vuelta con Ctrl+Shift+H).
- SCR-004 Inspector alineado con el Studio real (texto contextual RO,
  pieza/tablero/solución, retales, diagnóstico y sync).
- SCR-005 Proyecto alineado con el Studio real (ciclo `.bcproj`, plantillas,
  import CSV/Excel, Explorador y atajos).
- SCR-003 Comparador alineado con el Studio real (tabla, miniaturas, sort,
  filtro, highlights, diff vs referencia y límites con 0/1 candidata).
- MASTERPLAN y SCR-002 alineados con el Workspace real (arrastre entre
  paneles, material/espesor, límites de candidatas).
- El pipeline utiliza MaxRects cuando el proyecto declara inventario físico.
- El scoring de aprovechamiento usa el área de panel consumida.
- La deduplicación incluye la asignación física de panel.
- README, contexto de IA, roadmap, backlog y documentación técnica alineados.
- Versión de paquete actualizada a `0.4.0.dev0`.

### Compatibilidad

- Los proyectos sin `StockPanel` conservan restricciones y coordenadas legacy.
- Los ficheros Studio versión 1 cargan espesor 19 mm, cantidad 1 y panel sin
  asignar como valores por defecto (ahora vía migración explícita v1→v2).

### Documentación y limpieza

- README, ROADMAP, TODO, AI_CONTEXT, DECISIONS y masterplan (INDEX,
  DOC-003/004/005/006) alineados con el estado post-PR #21.
- Checklist UAT multipanel en `uat/multipanel/CHECKLIST.md`.
- Eliminados prototipos obsoletos (`workbench/`, `tools/visualize_demo.py`,
  `out/demo.html`) y directorios vacíos.

## 0.3.0-stable — 2026-07-11

### Añadido-1

- Edición de proyectos, tableros y piezas en Studio.
- Generación, selección y aplicación de varias soluciones.
- Exportación SVG y persistencia de proyectos.
- Validación, evaluación y deduplicación centralizadas.

## 0.1-prototype — 2026-06-27

### Añadido-2

- Primer motor funcional con layouts básicos y free-space.
- CLI, CSV, presentadores y pruebas iniciales.

## 0.0.1 — 2026-06-26

### Añadido-3

- Documentación fundacional.
- Estructura base del proyecto.
- Backlog y decisiones iniciales.
