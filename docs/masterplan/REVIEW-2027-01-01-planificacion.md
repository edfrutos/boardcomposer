# Revisión de planificación — 2027-01-01

**Origen:** apertura de la **ola 57** (IDE-0247…0249) tras aprobar el reparto
de indicadores de la barra de estado. Tip `main` = `0e584317`.
**Fuentes:** `ROADMAP.md`, `DOC-004`, `SCR-004`, `studio/main_window.py`,
`docs/ops/MACOS-APP-STORE.md`.
**Issues GitHub:** vacío. **PR abiertos:** ninguno.
**Planning previo:** `REVIEW-2026-11-23-planificacion.md` queda histórico.

---

## 1. Problema

La barra de estado tiene **62 indicadores** y ya no se puede leer. Con una
solución calculada se muestran 59, que necesitan unos 4.000 px.

| Ancho de ventana | Etiquetas recortadas |
|------------------|----------------------|
| 1440 px | 59 de 59 (unos 18 px cada una) |
| 1920 px | 57 de 59 |
| 2560 px | 50 de 59 |
| 3840 px | 26 de 59 |

Medido con Qt `offscreen`, interfaz en español y
`data/samples/multipanel_demo.bcproj`. Los anchos dependen de la fuente:
orden de magnitud, no valor exacto.

---

## 2. Inventario y destino

| Grupo | Nº | Indicadores | Destino |
|-------|----|-------------|---------|
| Proyecto y vista | 6 | Ruta, colocadas, omitidas, selección, kerf, zoom | **Barra** |
| Índice de solución | 1 | `1/2 sol.` | **Barra** e Inspector |
| Tableros | 5 | Tableros físicos; espesor, material, aprovechamiento y material libre del tablero | Inspector de proyecto / tablero (ya están) |
| Número de retales | 1 | `2 ret.` | Inspector (ya está) |
| Resumen de solución | 10 | Estrategia, piezas, omitidas, tableros usados, puntuación, completitud, largo, ancho, huecos %, tablero libre % | Inspector (faltan tableros usados, puntuación y completitud) |
| Áreas y aprovechamiento | 9 | Áreas usada, de retales, envolvente, de huecos, de tablero libre y de tableros consumidos; aprovechamiento de tableros y envolvente; % de retales | Inspector (solo está el área de retales) |
| Rotación | 4 | Rotadas y sin rotar, en número y porcentaje | Inspector |
| Puntuaciones parciales | 5 | Desperdicio, uso de material, cortes, regularidad, veta | Inspector |
| Estadística de retales | 21 | Mayor, menor, mediano y medio (área, medidas, cuota, forma); amplitud de áreas; distribución de relaciones de forma | Inspector |
| **Total** | **62** | | **7 en la barra** |

El Inspector incorpora **41 valores** que hoy solo están en la barra.

---

## 3. Ola 57

| ID | Título | Estado |
|----|--------|--------|
| IDE-0247 | Inspector: métricas de solución agrupadas | 🟡 |
| IDE-0248 | Barra de estado reducida a siete indicadores | 🔵 |
| IDE-0249 | Retirar código y documentación de la barra antigua | 🔵 |

Orden obligatorio: 0247 → 0248 → 0249. Ningún dato desaparece entre
entregas.

### IDE-0247 — Inspector: métricas de solución agrupadas

**Objetivo:** el Inspector de solución muestra todos los valores que hoy
solo están en la barra.

- Secciones: **Resumen**, **Áreas**, **Rotación**, **Puntuación** y
  **Retales**. Se conserva lo que ya muestra (coste, avisos, puntos clave,
  fortalezas, diagnóstico).
- Valores relacionados en la misma línea: área con su porcentaje; rotadas
  con sin rotar; las cinco puntuaciones parciales juntas.
- Nombres completos, sin las abreviaturas de la barra (`ptsh.`, `mdnd.`…).
- Mismos valores y formato que la barra: unidades de Preferencias y los
  mismos decimales. Se reutilizan los métodos `_selected_solution_*`.
- Retal mediano y retal medio: el área es un cálculo estadístico y las
  medidas son las de un retal real. Con un número par de retales pueden no
  coincidir; van en campos separados y etiquetados.
- Sin retales: la sección **Retales** no aparece.
- Español e inglés. Solo lectura. **Cmd+Alt+I** copia también lo nuevo.
- La barra no cambia en esta entrega.

**Aceptación:** los 50 valores de solución y el número de retales están en
el Inspector; cambiar de candidata, de unidades o de idioma los actualiza;
tests de las cinco secciones, con y sin retales.

### IDE-0248 — Barra de estado reducida a siete indicadores

**Objetivo:** barra legible. Depende de IDE-0247.

- Quedan: ruta, colocadas, omitidas, índice de solución, selección, kerf y
  zoom, con sus textos, avisos y clics actuales.
- Salen los otros 55 indicadores.
- **Copiar no cambia:** se conservan todas las acciones y atajos de
  copiar. Hoy su activación se actualiza al refrescar cada etiqueta; hay
  que separarla antes de quitar las etiquetas.
- Clics que desaparecen y su alternativa:

| Clic | Alternativa |
|------|-------------|
| 49 etiquetas de solución: seleccionar la solución | Explorador o Comparador |
| Tableros físicos: encuadrar | **Cmd+0** |
| Espesor y material: editar el tablero | Editar tablero desde Explorador o Workspace |
| Aprovechamiento y material libre: seleccionar el tablero | Explorador |
| Retales: seleccionar sus tableros | **Nueva entrada de menú**, sin atajo; hoy no hay otro acceso |

**Aceptación:** a 1440 px, con una solución calculada y una pieza
seleccionada, ninguna etiqueta se recorta salvo una ruta larga; las
acciones de copiar se activan y copian lo mismo que antes.

### IDE-0249 — Retirar código y documentación de la barra antigua

**Objetivo:** cerrar la ola sin restos. Depende de IDE-0248.

- `eventFilter` (1.976 líneas) queda solo con los siete indicadores y sin
  bloques repetidos.
- Se eliminan textos de `i18n` y métodos `_update_*_status` sin uso.
- Tests: 176 archivos mencionan etiquetas de la barra. Se adaptan en
  IDE-0248 los que fallen; aquí se retiran duplicados, sin perder la
  cobertura de valores ni de copiar.
- Documentación: SCR-002, SCR-004, SCR-005, guía rápida y checklists UAT.
- Ficha de App Store: la mención a métricas en la barra de estado se
  cambia en el texto de `1.0.0`. El envío `0.4.4` **no** se toca.

**Aceptación:** sin referencias a etiquetas retiradas en `studio/`; docs
acordes con la aplicación; Ruff y Pytest limpios en CI.

---

## 4. Fuera de alcance

- Métricas nuevas, cambios del solver o del formato `.bcproj`.
- Retirar o reasignar los atajos de copiar: decisión posterior.
- Edición en el Inspector; IDE-0101 e IDE-0102 (diferidas, sin costes).

---

## 5. Situación general

- Ciclo `1.0.0.dev0`. Olas 51–56 cerradas; **ola 57 abierta**.
- Mac App Store: `0.4.4` build 46 pendiente de revisión, con revisión
  exprés concedida el 2026-12-31. **No** cancelar el envío. Detalle:
  `docs/ops/MACOS-APP-STORE.md` §8.
- Siguen bloqueados: DT-0006 C, IDE-0008 y LLM.
