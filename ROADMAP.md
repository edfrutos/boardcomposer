# ROADMAP — BoardComposer

Resumen operativo. El roadmap detallado vive en
`docs/masterplan/DOC-003-Roadmap.md`.

## Fase 0 — Fundamentos — Completada

- [x] Repositorio, packaging y CI.
- [x] Documentación fundacional y ADR.
- [x] Estructura modular Core/Studio.

## Fase 1 — Core 2D — Base completada

- [x] Modelos de proyecto, piezas, restricciones y soluciones.
- [x] Geometría, colisiones y espacios libres.
- [x] Pipeline de candidatos, validación, evaluación y ranking.
- [x] Horizontal, vertical, free-space, Skyline y MaxRects.
- [x] Beam Search, heurísticas adaptativas y diagnósticos.
- [x] CLI, CSV, texto, JSON y SVG.
- [x] Inventario `StockPanel` y primera vertical multipanel MaxRects.

El Core permanece abierto a extensiones; “completada” significa que la base
arquitectónica y funcional está consolidada.

## Fase 2 — BoardComposer Studio — En curso

- [x] Workspace gráfico y cámara.
- [x] Inspector y selección centralizada.
- [x] Comandos de mover, rotar y eliminar con undo/redo.
- [x] Creación y edición de proyectos, tableros y piezas.
- [x] Persistencia, archivos recientes y exportación SVG.
- [x] Exploración de varias soluciones y diagnósticos del solver.
- [x] Modelo, persistencia y representación básica multipanel.
- [x] UAT visual multipanel completo.
- [x] Movimiento interactivo de piezas entre paneles.
- [x] Comparador visual SCR-003 (resaltado, ordenar/filtrar, miniaturas, diff).
- [x] Importación tableros/piezas CSV y Excel (`.xlsx`), con mapeo y plantillas.
- [x] Exportación SVG/DXF/PDF/JSON/CSV con diálogo, preview y plantillas.
- [x] Preferencias (tema, idioma, unidades, grid, estrategia, export defaults).
- [x] Pantalla de inicio / bienvenida (SCR-001).
- [x] Docs UI SCR-001…007 y FLW-001…006 alineados con Studio
      (`docs/masterplan/ui/REVIEW-2026-07-17.md`).
- [x] Timeline (ADR-005): filtros, replay, export, preferencias de UI.

Núcleo usable; evolución continua (pulido tips/enablement, deuda DT-0006).

## Fase 3 — Plataforma — Entregada

Detalle: `docs/masterplan/epics/` (EP-001 → EP-002 → EP-003). Alineado con
`DOC-003` / `DOC-004` (corte 2026-07).

- [x] EP-001 API pública y contratos `v1`.
- [x] EP-002 Automatización y batch (CLI/lotes).
- [x] EP-003 Integraciones / servicios remotos.

Post-corte (solo con piloto): rate-limit / mTLS — ver `DOC-010`.
Historial cloud `.bcproj`: spike `docs/masterplan/spikes/SPIKE-DT-0006-historial-cloud.md`.

## Fase 4 — Inteligencia — Visión

- Asistencia y explicaciones mediante IA (IDE-0007).
- Recomendación de estrategias y análisis avanzado.

## Fase 5 — Ecosistema — Visión futura

- Plugins (IDE-0008), marketplace, biblioteca de materiales y comunidad.

## Próximo foco (operativo)

Revisión: `docs/masterplan/REVIEW-2027-01-01-planificacion.md`.

1. Release **`0.4.4`** / `v0.4.4` publicado (2026-11-12). Ciclo
   **`1.0.0.dev0`** abierto (antes `0.4.5.dev0`); olas 51–56 🟢 cerradas;
   ola 57 🔵 abierta (IDE-0247…0249).
   - **Ola 57 (abierta 2027-01-01):** la barra de estado pasa de 62 a 7
     indicadores y las métricas van al **Inspector** (SCR-004). Orden:
     Inspector (0247), barra (0248), limpieza (0249).
   - **Mac App Store (2026-12-31):** `0.4.4` build **46** 🟡 **pendiente de
     revisión** desde el 2026-12-01, tras el rechazo 4.3/4.2.6 del
     2026-11-16. Apple contestó a la consulta de estado del 2026-12-31:
     **revisión exprés concedida**, sin acciones pendientes por nuestra
     parte. **No** cancelar el envío; `1.0.0` build **47** en reserva.
     Detalle: `docs/ops/MACOS-APP-STORE.md` §8.
2. Ciclo **`0.4.4`** cerrado — duodécima ola cerrada (0078 entregada `#702`;
   undécima ola cerrada, 0074 entregada; 0073 entregada; 0072 entregada;
   0071 entregada; décima ola cerrada, 0070 entregada; 0069 entregada;
   0068 entregada; 0067 entregada; novena ola cerrada, 0066 entregada;
   0065 entregada; 0064 entregada; 0063 entregada; octava ola cerrada,
   0062 entregada; 0061 entregada; 0060 entregada; 0059 entregada;
   séptima ola cerrada, 0058 entregada; 0057 entregada; 0056 entregada;
   0055 `#673`; 0054 `#672`; 0053 `#671`; 0052 `#667`; 0051 `#666`;
   0050 `#665`; 0049 `#664`; 0048 `#663`; 0047 `#662`; cuarta ola
   0043…0046 `#657`…`#661`; 0042 `#655`; tercera ola 0037…0041; segunda
   ola 0031…0036; ola 1 0025…0030). IDE-0079 entregada `#706`.
   IDE-0080 entregada `#707`. Decimotercera ola cerrada (0082 entregada).
   Decimocuarta ola cerrada (0086 entregada). IDE-0087 `#715`;
   IDE-0088 `#716`. IDE-0089 `#718`. Decimoquinta ola cerrada
   (0090 `#720`). Decimosexta ola cerrada (0094 entregada).
   Decimoséptima ola cerrada (0098 entregada).
   Decimoctava ola: 0100 entregada. IDE-0101 e IDE-0102 diferidas
   (sin costes). Decimonovena ola cerrada (0106 `#743`).
   Vigésima ola cerrada (0110 entregada). Vigesimoprimera ola cerrada
   (0114 entregada). Vigesimosegunda ola cerrada (0118 entregada).
   Vigesimotercera ola cerrada (0122 entregada). Vigesimocuarta ola
   cerrada (0126 `#766`). Vigesimoquinta ola cerrada (0130 `#771`).
   Vigesimosexta ola cerrada (0134 `#777`). Vigesimoséptima ola
   cerrada (0138 entregada). Vigesimoctava ola cerrada (0142
   entregada). Vigesimonovena ola cerrada (0146 entregada).
   Trigésima ola cerrada (0150 entregada). Trigésima primera ola
   cerrada (0154 entregada `#802`). Trigésima segunda ola
   cerrada (0158 entregada `#807`). Trigésima tercera ola cerrada
   (0162 entregada). Trigésima cuarta ola cerrada (0166 entregada).
   Trigésima quinta ola cerrada (0170 entregada).
   Trigésima sexta ola cerrada (0174 entregada).
   Trigésima séptima ola cerrada (0178 entregada).
   Trigésima octava ola cerrada (0182 entregada).
   Trigésima novena ola cerrada (0186 entregada).
   Cuadragésima ola cerrada (0190 entregada).
   Cuadragésima primera ola cerrada (0194 entregada).
   Cuadragésima segunda ola cerrada (0198 entregada).
   Cuadragésima tercera ola cerrada (0202 entregada).
   Cuadragésima cuarta ola cerrada (0206 entregada).
   Cuadragésima quinta ola cerrada (0210 entregada).
   Cuadragésima sexta ola cerrada (0214 entregada).
   Cuadragésima séptima ola cerrada (0218 entregada).
   Cuadragésima octava ola cerrada (0222 entregada).
   Cuadragésima novena ola cerrada (0226 entregada).
   Quincuagésima ola cerrada (0228 entregada; corte `0.4.4`).
   Quincuagésima primera ola cerrada (0232 entregada).
   Quincuagésima segunda ola 0233…0234: 0233 entregada; residual 0234
   (ciclo `0.4.5.dev0`).
3. Cola producto IDE-0019…0024 cerrada en `0.4.3` (incluye Skyline `#623`).
4. IDE-0007 eval humana cerrada (2026-09-12); LLM sigue diferido.
5. Piloto DT-0006 D activo; opción C diferida (demanda multi-usuario + DOC-010).
6. Gate demo/release (`uat/RELEASE-SMOKE.md`) — activo en cada corte.
7. Plugins (IDE-0008) — no priorizar sin ADR-004 operativo.
