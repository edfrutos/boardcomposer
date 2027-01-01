
# BoardComposer

## Documento 4 — Backlog del Producto

**Código:** DOC-004
**Versión:** 1.3.77
**Estado:** En revisión — actualizado
**Fecha de creación:** 01/07/2026
**Última revisión:** 01/01/2027

---

## Objetivo

Mantener un registro único, priorizado y trazable de todas las funcionalidades, mejoras, ideas e iniciativas previstas para BoardComposer.

El Backlog constituye la fuente oficial de trabajo del proyecto y evoluciona de forma continua.

---

## Principios

- Ninguna idea se pierde.
- Ninguna funcionalidad se implementa sin pasar previamente por el Backlog.
- Toda entrada debe tener un identificador único.
- La prioridad puede cambiar; la trazabilidad nunca.

---

## Estados

- ⚪ Idea
- 🔵 Planificada
- 🟡 En desarrollo
- 🟢 Completada
- 🔴 Bloqueada
- ⚫ Descartada

---

## Prioridades

- **P0** — Crítica
- **P1** — Alta
- **P2** — Media
- **P3** — Baja

---

## Formato de una entrada

```text
ID: IDE-0001
Título:
Estado:
Prioridad:
Impacto:
Esfuerzo:
Dependencias:
Documentos relacionados:
Descripción:
Criterios de aceptación:
Observaciones:
```

---

## Backlog inicial

| ID | Título | Estado | Prioridad |

| --- | --- | --- | --- |
| IDE-0001 | Workspace interactivo | 🟢 | P0 |
| IDE-0002 | Comparador de algoritmos | 🟢 | P0 |
| IDE-0003 | Inspector de piezas | 🟢 | P0 |
| IDE-0004 | Gestión de proyectos | 🟢 | P1 |
| IDE-0005 | Exportación PDF/SVG | 🟢 | P1 |
| IDE-0006 | API pública | 🟢 | P1 |
| IDE-0007 | Asistente IA | 🟢 MVP + eval | P2 |
| IDE-0008 | Sistema de plugins | ⚪ | P3 |
| IDE-0009 | Packing multipanel MaxRects | 🟢 | P0 |
| IDE-0010 | Tests de interacción Qt | 🟢 | P1 |
| IDE-0011 | Movimiento de piezas entre paneles | 🟢 | P0 |
| IDE-0012 | Importación de inventario multipanel | 🟢 | P1 |
| IDE-0013 | Migraciones explícitas `.bcproj` | 🟢 | P1 |
| IDE-0014 | Retales informativos por panel | 🟢 | P1 |
| IDE-0015 | Compatibilidad material pieza/panel | 🟢 | P0 |
| IDE-0016 | Generador CP-SAT (un panel) | 🟢 | P1 |
| IDE-0017 | Importación de piezas desde CSV/Excel | 🟢 | P1 |
| IDE-0018 | Icono/logo propio de BoardComposer Studio | 🟢 | P1 |
| IDE-0019 | Intercambiar dos piezas seleccionadas | 🟢 | P2 |
| IDE-0020 | Kerf / espesor de sierra en packing | 🟢 | P2 |
| IDE-0021 | Restricción de veta / orientación de fibra | 🟢 | P2 |
| IDE-0022 | Packing multipanel Skyline | 🟢 | P2 |
| IDE-0023 | Lista de corte / informe de taller | 🟢 | P2 |
| IDE-0024 | Metadatos de proyecto (cliente, ref., notas) | 🟢 | P2 |
| IDE-0025 | Retales como inventario reutilizable | 🟢 | P2 |
| IDE-0026 | Etiquetas de piezas en plano (SVG/PDF) | 🟢 | P2 |
| IDE-0027 | Secuencia de corte por panel | 🟢 | P2 |
| IDE-0028 | Catálogo de materiales / espesores | 🟢 | P2 |
| IDE-0029 | Coste estimado de material | 🟢 | P3 |
| IDE-0030 | Congelar colocaciones / re-pack omitidas | 🟢 | P2 |
| IDE-0031 | Medidas típicas de tablero en catálogo | 🟢 | P2 |
| IDE-0032 | Informe de presupuesto PDF | 🟢 | P2 |
| IDE-0033 | Etiquetas de retales en plano | 🟢 | P2 |
| IDE-0034 | Papel / márgenes / escala en PDF | 🟢 | P2 |
| IDE-0035 | Exportar soluciones en lote | 🟢 | P2 |
| IDE-0036 | Colocación manual asistida (sugerir hueco) | 🟢 | P3 |
| IDE-0037 | Cotas L×A del tablero en plano | 🟢 | P2 |
| IDE-0038 | Calidad raster PNG/JPEG (DPI) | 🟢 | P3 |
| IDE-0039 | Trazabilidad en plano (versión, algoritmo, fecha) | 🟢 | P3 |
| IDE-0040 | Unidades en Inspector (mm/cm/in) | 🟢 | P3 |
| IDE-0041 | Capas DXF por rol (marco/pieza/retal/cota) | 🟢 | P3 |
| IDE-0042 | Exportar/importar catálogo de materiales | 🟢 | P3 |
| IDE-0043 | Trazabilidad en lista de corte / presupuesto | 🟢 | P3 |
| IDE-0044 | Unidades prefs en plano y etiquetas de export | 🟢 | P3 |
| IDE-0045 | Mano de obra en presupuesto | 🟢 | P3 |
| IDE-0046 | Inspector: espesor / rotación / veta de pieza | 🟢 | P3 |
| IDE-0047 | Unidades prefs en Comparador | 🟢 | P3 |
| IDE-0048 | Unidades prefs en lista de corte / presupuesto | 🟢 | P3 |
| IDE-0049 | Exportar/importar preferencias JSON | 🟢 | P3 |
| IDE-0050 | Inspector: resumen rico de proyecto/categoría | 🟢 | P3 |
| IDE-0051 | Inspector: aprovechamiento de tablero | 🟢 | P3 |
| IDE-0052 | Preview canvas al terminar el solve | 🟢 | P3 |
| IDE-0053 | Material por defecto de taller | 🟢 | P3 |
| IDE-0054 | Perfiles nombrados de preferencias | 🟢 | P3 |
| IDE-0055 | Inspector: área de la pieza | 🟢 | P3 |
| IDE-0056 | Zoom del Workspace al 100% | 🟢 | P3 |
| IDE-0057 | Copiar texto del Inspector | 🟢 | P3 |
| IDE-0058 | Marca sin guardar en la barra de ruta | 🟢 | P3 |
| IDE-0059 | Inspector: área de una hoja de tablero | 🟢 | P3 |
| IDE-0060 | Barra de estado: piezas colocadas / total | 🟢 | P3 |
| IDE-0061 | Copiar ruta del .bcproj | 🟢 | P3 |
| IDE-0062 | Clic en el zoom vuelve al 100% | 🟢 | P3 |
| IDE-0063 | Barra de estado: piezas seleccionadas | 🟢 | P3 |
| IDE-0064 | Copiar medidas de la pieza seleccionada | 🟢 | P3 |
| IDE-0065 | Barra de estado: kerf del proyecto | 🟢 | P3 |
| IDE-0066 | Clic en la selección ajusta el encuadre | 🟢 | P3 |
| IDE-0067 | Clic en el kerf abre el espesor de sierra | 🟢 | P3 |
| IDE-0068 | Copiar medidas L×A del tablero | 🟢 | P3 |
| IDE-0069 | Barra de estado: tableros físicos | 🟢 | P3 |
| IDE-0070 | Clic en colocadas/total encuadra las piezas colocadas | 🟢 | P3 |
| IDE-0071 | Clic en tableros físicos encuadra todos los tableros | 🟢 | P3 |
| IDE-0072 | Copiar el kerf del proyecto | 🟢 | P3 |
| IDE-0073 | Barra de estado: espesor del tablero enfocado | 🟢 | P3 |
| IDE-0074 | Clic en el espesor abre la edición de ese tablero | 🟢 | P3 |
| IDE-0075 | Copiar espesor del tablero de la barra | 🟢 | P3 |
| IDE-0076 | Barra de estado: material del tablero | 🟢 | P3 |
| IDE-0077 | Copiar material del tablero | 🟢 | P3 |
| IDE-0078 | Clic en el material abre la edición de ese tablero | 🟢 | P3 |
| IDE-0079 | Barra de estado: piezas omitidas | 🟢 | P3 |
| IDE-0080 | Clic en omitidas selecciona y encuadra las omitidas | 🟢 | P3 |
| IDE-0081 | Barra de estado: aprovechamiento del tablero enfocado | 🟢 | P3 |
| IDE-0082 | Clic en el aprovechamiento selecciona ese tablero | 🟢 | P3 |
| IDE-0083 | Copiar el aprovechamiento del tablero de la barra | 🟢 | P3 |
| IDE-0084 | Barra de estado: material libre del tablero enfocado | 🟢 | P3 |
| IDE-0085 | Copiar el material libre del tablero | 🟢 | P3 |
| IDE-0086 | Clic en el material libre selecciona ese tablero | 🟢 | P3 |
| IDE-0087 | Copiar piezas colocadas/total de la barra | 🟢 | P3 |
| IDE-0088 | Copiar las piezas omitidas de la barra | 🟢 | P3 |
| IDE-0089 | Copiar los tableros físicos de la barra | 🟢 | P3 |
| IDE-0090 | Copiar la selección de la barra | 🟢 | P3 |
| IDE-0091 | Copiar el zoom de la barra | 🟢 | P3 |
| IDE-0092 | Barra de estado: retales de la solución seleccionada | 🟢 | P3 |
| IDE-0093 | Copiar los retales de la barra | 🟢 | P3 |
| IDE-0094 | Clic en retales selecciona su tablero | 🟢 | P3 |
| IDE-0095 | Barra: índice de la solución seleccionada | 🟢 | P3 |
| IDE-0096 | Copiar el índice de la solución | 🟢 | P3 |
| IDE-0097 | Clic en el índice pasa a la siguiente solución | 🟢 | P3 |
| IDE-0098 | Barra: huecos internos de la solución seleccionada | 🟢 | P3 |
| IDE-0099 | Copiar los huecos internos de la barra | 🟢 | P3 |
| IDE-0100 | Clic en huecos selecciona su solución | 🟢 | P3 |
| IDE-0101 | Barra: coste de la solución seleccionada | ⚪ | P3 |
| IDE-0102 | Copiar el coste de la solución | ⚪ | P3 |
| IDE-0103 | Barra: estrategia de la solución seleccionada | 🟢 | P3 |
| IDE-0104 | Copiar la estrategia | 🟢 | P3 |
| IDE-0105 | Clic en la estrategia selecciona su solución | 🟢 | P3 |
| IDE-0106 | Barra: piezas de la solución seleccionada | 🟢 | P3 |
| IDE-0107 | Copiar las piezas de la solución | 🟢 | P3 |
| IDE-0108 | Clic en las piezas selecciona su solución | 🟢 | P3 |
| IDE-0109 | Barra: omitidas de la solución seleccionada | 🟢 | P3 |
| IDE-0110 | Copiar las omitidas de la solución | 🟢 | P3 |
| IDE-0111 | Clic en las omitidas selecciona su solución | 🟢 | P3 |
| IDE-0112 | Barra: tableros de la solución seleccionada | 🟢 | P3 |
| IDE-0113 | Copiar los tableros de la solución | 🟢 | P3 |
| IDE-0114 | Clic en los tableros selecciona su solución | 🟢 | P3 |
| IDE-0115 | Barra: puntuación de la solución seleccionada | 🟢 | P3 |
| IDE-0116 | Copiar la puntuación de la solución | 🟢 | P3 |
| IDE-0117 | Clic en la puntuación selecciona su solución | 🟢 | P3 |
| IDE-0118 | Barra: tablero libre de la solución seleccionada | 🟢 | P3 |
| IDE-0119 | Copiar el tablero libre de la solución | 🟢 | P3 |
| IDE-0120 | Clic en el tablero libre selecciona su solución | 🟢 | P3 |
| IDE-0121 | Barra: largo total de la solución seleccionada | 🟢 | P3 |
| IDE-0122 | Copiar el largo total de la solución | 🟢 | P3 |
| IDE-0123 | Clic en el largo total selecciona su solución | 🟢 | P3 |
| IDE-0124 | Barra: ancho total de la solución seleccionada | 🟢 | P3 |
| IDE-0125 | Copiar el ancho total de la solución | 🟢 | P3 |
| IDE-0126 | Clic en el ancho total selecciona su solución | 🟢 | P3 |
| IDE-0127 | Barra: área usada de la solución seleccionada | 🟢 | P3 |
| IDE-0128 | Copiar el área usada de la solución | 🟢 | P3 |
| IDE-0129 | Clic en el área usada selecciona su solución | 🟢 | P3 |
| IDE-0130 | Barra: área de retales de la solución seleccionada | 🟢 | P3 |
| IDE-0131 | Copiar el área de retales de la solución | 🟢 | P3 |
| IDE-0132 | Clic en el área de retales selecciona su solución | 🟢 | P3 |
| IDE-0133 | Barra: área envolvente de la solución seleccionada | 🟢 | P3 |
| IDE-0134 | Copiar el área envolvente de la solución | 🟢 | P3 |
| IDE-0135 | Clic en el área envolvente selecciona su solución | 🟢 | P3 |
| IDE-0136 | Barra: área de huecos internos de la solución seleccionada | 🟢 | P3 |
| IDE-0137 | Copiar el área de huecos internos de la solución | 🟢 | P3 |
| IDE-0138 | Clic en el área de huecos internos selecciona su solución | 🟢 | P3 |
| IDE-0139 | Barra: área de tablero libre de la solución seleccionada | 🟢 | P3 |
| IDE-0140 | Copiar el área de tablero libre de la solución | 🟢 | P3 |
| IDE-0141 | Clic en el área de tablero libre selecciona su solución | 🟢 | P3 |
| IDE-0142 | Barra: área de tableros consumidos de la solución seleccionada | 🟢 | P3 |
| IDE-0143 | Copiar el área de tableros consumidos de la solución | 🟢 | P3 |
| IDE-0144 | Clic en el área de tableros consumidos selecciona su solución | 🟢 | P3 |
| IDE-0145 | Barra: aprovechamiento de tableros de la solución seleccionada | 🟢 | P3 |
| IDE-0146 | Copiar el aprovechamiento de tableros de la solución | 🟢 | P3 |
| IDE-0147 | Clic en el aprovechamiento de tableros selecciona su solución | 🟢 | P3 |
| IDE-0148 | Barra: piezas rotadas de la solución seleccionada | 🟢 | P3 |
| IDE-0149 | Copiar las piezas rotadas de la solución | 🟢 | P3 |
| IDE-0150 | Clic en las piezas rotadas selecciona su solución | 🟢 | P3 |
| IDE-0151 | Barra: piezas sin rotar de la solución seleccionada | 🟢 | P3 |
| IDE-0152 | Copiar las piezas sin rotar de la solución | 🟢 | P3 |
| IDE-0153 | Clic en las piezas sin rotar selecciona su solución | 🟢 | P3 |
| IDE-0154 | Barra: porcentaje de piezas rotadas de la solución seleccionada | 🟢 | P3 |
| IDE-0155 | Copiar el porcentaje de piezas rotadas de la solución | 🟢 | P3 |
| IDE-0156 | Clic en el porcentaje de piezas rotadas selecciona su solución | 🟢 | P3 |
| IDE-0157 | Barra: porcentaje de piezas sin rotar de la solución seleccionada | 🟢 | P3 |
| IDE-0158 | Copiar el porcentaje de piezas sin rotar de la solución | 🟢 | P3 |
| IDE-0159 | Clic en el porcentaje de piezas sin rotar selecciona su solución | 🟢 | P3 |
| IDE-0160 | Barra: aprovechamiento envolvente de la solución seleccionada | 🟢 | P3 |
| IDE-0161 | Copiar el aprovechamiento envolvente de la solución | 🟢 | P3 |
| IDE-0162 | Clic en el aprovechamiento envolvente selecciona su solución | 🟢 | P3 |
| IDE-0163 | Barra: porcentaje de retales de la solución seleccionada | 🟢 | P3 |
| IDE-0164 | Copiar el porcentaje de retales de la solución | 🟢 | P3 |
| IDE-0165 | Clic en el porcentaje de retales selecciona su solución | 🟢 | P3 |
| IDE-0166 | Barra: puntuación de desperdicio de la solución seleccionada | 🟢 | P3 |
| IDE-0167 | Copiar la puntuación de desperdicio de la solución | 🟢 | P3 |
| IDE-0168 | Clic en la puntuación de desperdicio selecciona su solución | 🟢 | P3 |
| IDE-0169 | Barra: puntuación de uso de material de la solución seleccionada | 🟢 | P3 |
| IDE-0170 | Copiar la puntuación de uso de material de la solución | 🟢 | P3 |
| IDE-0171 | Clic en la puntuación de uso de material selecciona su solución | 🟢 | P3 |
| IDE-0172 | Barra: puntuación de cortes de la solución seleccionada | 🟢 | P3 |
| IDE-0173 | Copiar la puntuación de cortes de la solución | 🟢 | P3 |
| IDE-0174 | Clic en la puntuación de cortes selecciona su solución | 🟢 | P3 |
| IDE-0175 | Barra: puntuación de regularidad de la solución seleccionada | 🟢 | P3 |
| IDE-0176 | Copiar la puntuación de regularidad de la solución | 🟢 | P3 |
| IDE-0177 | Clic en la puntuación de regularidad selecciona su solución | 🟢 | P3 |
| IDE-0178 | Barra: puntuación de veta de la solución seleccionada | 🟢 | P3 |
| IDE-0179 | Copiar la puntuación de veta de la solución | 🟢 | P3 |
| IDE-0180 | Clic en la puntuación de veta selecciona su solución | 🟢 | P3 |
| IDE-0181 | Barra: completitud de la solución seleccionada | 🟢 | P3 |
| IDE-0182 | Copiar la completitud de la solución | 🟢 | P3 |
| IDE-0183 | Clic en la completitud selecciona su solución | 🟢 | P3 |
| IDE-0184 | Barra: área del mayor retal de la solución seleccionada | 🟢 | P3 |
| IDE-0185 | Copiar el área del mayor retal de la solución | 🟢 | P3 |
| IDE-0186 | Clic en el área del mayor retal selecciona su solución | 🟢 | P3 |
| IDE-0187 | Barra: área del menor retal de la solución seleccionada | 🟢 | P3 |
| IDE-0188 | Copiar el área del menor retal de la solución | 🟢 | P3 |
| IDE-0189 | Clic en el área del menor retal selecciona su solución | 🟢 | P3 |
| IDE-0190 | Barra: dimensiones del mayor retal de la solución seleccionada | 🟢 | P3 |
| IDE-0191 | Copiar las dimensiones del mayor retal de la solución | 🟢 | P3 |
| IDE-0192 | Clic en las dimensiones del mayor retal selecciona su solución | 🟢 | P3 |
| IDE-0193 | Barra: dimensiones del menor retal de la solución seleccionada | 🟢 | P3 |
| IDE-0194 | Copiar las dimensiones del menor retal de la solución | 🟢 | P3 |
| IDE-0195 | Clic en las dimensiones del menor retal selecciona su solución | 🟢 | P3 |
| IDE-0196 | Barra: área media de retales de la solución seleccionada | 🟢 | P3 |
| IDE-0197 | Copiar el área media de retales de la solución | 🟢 | P3 |
| IDE-0198 | Clic en el área media de retales selecciona su solución | 🟢 | P3 |
| IDE-0199 | Barra: área mediana de retales de la solución seleccionada | 🟢 | P3 |
| IDE-0200 | Copiar el área mediana de retales de la solución | 🟢 | P3 |
| IDE-0201 | Clic en el área mediana de retales selecciona su solución | 🟢 | P3 |
| IDE-0202 | Barra: dimensiones del retal de área mediana | 🟢 | P3 |
| IDE-0203 | Copiar las dimensiones del retal de área mediana | 🟢 | P3 |
| IDE-0204 | Clic en las dimensiones del retal de área mediana selecciona su solución | 🟢 | P3 |
| IDE-0205 | Barra: dimensiones del retal de área media | 🟢 | P3 |
| IDE-0206 | Copiar las dimensiones del retal de área media | 🟢 | P3 |
| IDE-0207 | Clic en las dimensiones del retal de área media selecciona su solución | 🟢 | P3 |
| IDE-0208 | Barra: amplitud de áreas de retales de la solución seleccionada | 🟢 | P3 |
| IDE-0209 | Copiar la amplitud de áreas de retales de la solución | 🟢 | P3 |
| IDE-0210 | Clic en la amplitud de áreas de retales selecciona su solución | 🟢 | P3 |
| IDE-0211 | Barra: cuota del mayor retal sobre el área total de retales | 🟢 | P3 |
| IDE-0212 | Copiar la cuota del mayor retal de la solución | 🟢 | P3 |
| IDE-0213 | Clic en la cuota del mayor retal selecciona su solución | 🟢 | P3 |
| IDE-0214 | Barra: cuota del menor retal sobre el área total de retales | 🟢 | P3 |
| IDE-0215 | Copiar la cuota del menor retal de la solución | 🟢 | P3 |
| IDE-0216 | Clic en la cuota del menor retal selecciona su solución | 🟢 | P3 |
| IDE-0217 | Barra: relación de forma del mayor retal | 🟢 | P3 |
| IDE-0218 | Copiar la relación de forma del mayor retal | 🟢 | P3 |
| IDE-0219 | Clic en la relación de forma del mayor retal selecciona su solución | 🟢 | P3 |
| IDE-0220 | Barra: relación de forma del menor retal | 🟢 | P3 |
| IDE-0221 | Copiar la relación de forma del menor retal | 🟢 | P3 |
| IDE-0222 | Clic en la relación de forma del menor retal selecciona su solución | 🟢 | P3 |
| IDE-0223 | Barra: relación de forma del retal de área mediana | 🟢 | P3 |
| IDE-0224 | Copiar la relación de forma del retal de área mediana | 🟢 | P3 |
| IDE-0225 | Clic en la relación de forma del retal de área mediana selecciona su solución | 🟢 | P3 |
| IDE-0226 | Barra: relación de forma del retal de área media | 🟢 | P3 |
| IDE-0227 | Copiar la relación de forma del retal de área media | 🟢 | P3 |
| IDE-0228 | Clic en la relación de forma del retal de área media selecciona su solución | 🟢 | P3 |
| IDE-0229 | Barra: amplitud de relaciones de forma de retales | 🟢 | P3 |
| IDE-0230 | Copiar la amplitud de relaciones de forma de retales | 🟢 | P3 |
| IDE-0231 | Clic en la amplitud de relaciones de forma selecciona su solución | 🟢 | P3 |
| IDE-0232 | Barra: relación de forma media de retales | 🟢 | P3 |
| IDE-0233 | Copiar la relación de forma media de retales | 🟢 | P3 |
| IDE-0234 | Clic en la relación de forma media selecciona su solución | 🟢 | P3 |
| IDE-0235 | Barra: mediana de relaciones de forma de retales | 🟢 | P3 |
| IDE-0236 | Copiar la mediana de relaciones de forma de retales | 🟢 | P3 |
| IDE-0237 | Clic en la mediana de relaciones de forma selecciona su solución | 🟢 | P3 |
| IDE-0238 | Barra: desviación típica de relaciones de forma de retales | 🟢 | P3 |
| IDE-0239 | Copiar la desviación típica de relaciones de forma de retales | 🟢 | P3 |
| IDE-0240 | Clic en la desviación típica de relaciones de forma selecciona su solución | 🟢 | P3 |
| IDE-0241 | Barra: media geométrica de relaciones de forma de retales | 🟢 | P3 |
| IDE-0242 | Copiar la media geométrica de relaciones de forma de retales | 🟢 | P3 |
| IDE-0243 | Clic en la media geométrica de relaciones de forma selecciona su solución | 🟢 | P3 |
| IDE-0244 | Barra: relación de forma máxima de retales | 🟢 | P3 |
| IDE-0245 | Copiar la relación de forma máxima de retales | 🟢 | P3 |
| IDE-0246 | Clic en la relación de forma máxima selecciona su solución | 🟢 | P3 |
| IDE-0247 | Inspector: métricas de solución agrupadas | 🟡 | P2 |
| IDE-0248 | Barra de estado reducida a siete indicadores | 🔵 | P2 |
| IDE-0249 | Retirar código y documentación de la barra antigua | 🔵 | P2 |

### Estimaciones de esfuerzo (ideas abiertas)

Escala: **S** ≤ 1 semana · **M** 2–4 semanas · **L** 1–2 meses · **XL** > 2 meses
(equipo pequeño / 1–2 personas). Son órdenes de magnitud, no compromisos.

| ID | Esfuerzo | Dependencias | Notas |

| --- | --- | --- | --- |
| IDE-0007 | L–XL | Caso de uso claro; política de datos | Fase 4; MVP+eval 2026-09-12; LLM diferido |
| IDE-0008 | XL | ADR-004; contratos de extensión | Fase 5; marketplace fuera del MVP plugin |
| DT-0006 | M (opción D/A) · L–XL (opción C) | Piloto nombrado; DOC-005 | Spike: `spikes/SPIKE-DT-0006-historial-cloud.md` |
| IDE-0019 | S–M | SelectionController; Command Pattern | Entregado; Cmd+Alt+X; no-op si no cabe |
| IDE-0020 | M | PlacementValidator (ADR-010); migraciones | Entregado; v4 `kerf_mm`; default prefs |
| IDE-0021 | M | Modelo de pieza; solvers | Entregado; v5 `grain`; no rotar |
| IDE-0022 | M–L | ADR-014 contrato multipanel | Entregado; Skyline + MaxRects (#623) |
| IDE-0023 | M | Export PDF/CSV; SCR-007 | Entregado; Cmd+Alt+C; CSV/PDF |
| IDE-0024 | S | SCR-005 evolución; persistencia v3 | Entregado; kerf/vetas en 0020/0021 |
| IDE-0025 | M–L | ADR-016; migraciones `.bcproj`; StockPanel | Entregado; Cmd+Alt+R; v6 remnant |
| IDE-0026 | S–M | SCR-007 export; Workspace labels | Entregado; id + LxW mm; casilla export |
| IDE-0027 | M | IDE-0023; métricas por panel | Entregado; CSV/PDF + números plano |
| IDE-0028 | M | SCR-005; prefs / archivo usuario | Entregado; Cmd+Alt+T; JSON usuario |
| IDE-0029 | S–M | IDE-0028 útil; scoring / export | Entregado; €/m² catálogo; tablero físico |
| IDE-0030 | M | Pipeline parciales; Command Pattern | Entregado; Cmd+Alt+F; freeze OK |
| IDE-0031 | S | IDE-0028; NewBoardDialog | Entregado; L×A en catálogo; combo tablero |
| IDE-0032 | S–M | IDE-0029; IDE-0023; SCR-007 | PDF presupuesto; no cambia solver |
| IDE-0033 | S–M | IDE-0026; ADR-016 | Medidas de retal en plano |
| IDE-0034 | M | SCR-007; export PDF | Entregado; papel/márgenes/escala plano |
| IDE-0035 | M | SCR-007; ExportDialog | Entregado; lote candidatas Studio |
| IDE-0036 | M–L | Workspace; PlacementValidator | Entregado; Cmd+Alt+G; snap drop |
| IDE-0037 | S–M | SCR-007; export SVG/PDF/DXF | Entregado; cotas L×A; casilla export |
| IDE-0038 | S | SCR-007; raster PNG/JPEG | Entregado; DPI 36–300; JPEG 1–100 |
| IDE-0039 | S–M | SCR-007; export plan | Entregado; pie versión/algoritmo/fecha |
| IDE-0040 | S–M | Inspector; prefs.units | Entregado (#653); display prefs; mm en disco |
| IDE-0041 | S–M | SCR-007; DXF exporter | Entregado (#654); tabla LAYER por rol |
| IDE-0042 | S | IDE-0028; catálogo JSON | Entregado (#655); export/import JSON; sin nube |
| IDE-0043 | S | IDE-0039; cut list / quote PDF | Entregado; pie en PDF; CSV no |
| IDE-0044 | S–M | IDE-0040; SCR-007 etiquetas | Entregado; prefs.units en plano TEXT; mm en disco |
| IDE-0045 | S–M | IDE-0032; catálogo / prefs | Entregado; EUR/h + min/pieza; 0 omite |
| IDE-0046 | S | SCR-004 Inspector | Entregado; espesor prefs, 0°/90°, veta |
| IDE-0047 | S | IDE-0040; SCR-003 | Entregado; tabla + diffs prefs.units; mm igual |
| IDE-0048 | S | IDE-0044; SCR-007 informes | Entregado; TEXT prefs.units; CSV/JSON mm |
| IDE-0049 | S | IDE-0042; SCR-006 | Entregado; JSON taller; merge/replace; sin nube |
| IDE-0050 | S | SCR-004 raíz/categoría | Entregado; conteos + área; no inline edit |
| IDE-0051 | S | SCR-004 tablero | Entregado; uso/libre/retales; no inline edit |
| IDE-0052 | S | FLW-003 preview | Entregado (#667); preview sin aplicar; sin write |
| IDE-0053 | S | FLW-001 material | Entregado (#671); prefs catálogo; no va en `.bcproj` |
| IDE-0054 | S | SCR-006; IDE-0049 | Entregado (#672); perfiles locales; sin sync |
| IDE-0055 | S | SCR-004 pieza | Entregado (#673); área prefs; no inline edit |
| IDE-0056 | S | SCR-002 zoom | Entregado; Cmd+Alt+0; no mueve el centro |
| IDE-0057 | S | SCR-004 | Entregado; Cmd+Alt+I; sin nube |
| IDE-0058 | S | SCR-005 status | Entregado; ● en la ruta si hay cambios |
| IDE-0059 | S | SCR-004 tablero | Entregado; área de una hoja; no × cantidad |
| IDE-0060 | S | SCR-005 status | Entregado; colocadas/total; no cambia el solver |
| IDE-0061 | S | SCR-005 | Entregado; Cmd+Alt+Shift+C; sin nube |
| IDE-0062 | S | IDE-0056; SCR-002 | Entregado; clic en el %; no mueve el centro |
| IDE-0063 | S | SCR-005 status | Entregado; n sel.; oculta si 0 |
| IDE-0064 | S | SCR-004 pieza | Entregado; L×A; prefs; sin grosor |
| IDE-0065 | S | SCR-005 status | Entregado; kerf visible; unidades prefs |
| IDE-0066 | S | IDE-0063; SCR-002 | Entregado; clic en n sel. → encuadrar |
| IDE-0067 | S | IDE-0065; SCR-005 | Entregado; clic en kerf abre Cmd+Alt+K |
| IDE-0068 | S | IDE-0064; SCR-004 | Entregado; L×A de una hoja; sin cantidad |
| IDE-0069 | S | SCR-005 status | Entregado; suma cantidades; oculta si 0 |
| IDE-0070 | S | IDE-0060; SCR-002 | Entregado; clic encuadra colocadas |
| IDE-0071 | S | IDE-0069; SCR-002 | Entregado; clic en n tab. → Cmd+0 |
| IDE-0072 | S | IDE-0065 | Entregado; Cmd+Alt+Shift+K; prefs; kerf 0 |
| IDE-0073 | S | SCR-005 status | Entregado; enfocado o único; oculta si no hay |
| IDE-0074 | S | IDE-0073 | Entregado; clic abre la edición |
| IDE-0075 | S | IDE-0073 | Entregado; Cmd+Alt+Shift+T; mismo tablero |
| IDE-0076 | S | IDE-0073; SCR-005 | Entregado; mismo tablero; oculto si vacío |
| IDE-0077 | S | IDE-0076 | Entregado; Cmd+Alt+Shift+M; deshabilitado si no se muestra |
| IDE-0078 | S | IDE-0076 | Entregado; clic abre la edición; arrastre no |
| IDE-0079 | S | IDE-0060; SCR-005 | Entregado; n om.; oculta si 0; sin clic |
| IDE-0080 | S | IDE-0079; IDE-0070 | Entregado `#707`; clic selecciona; encuadra si hay geometría |
| IDE-0081 | S | IDE-0051; SCR-005 | Entregado; % uso del enfocado; oculta si no hay |
| IDE-0082 | S | IDE-0081; SCR-004 | Entregado; clic selecciona el tablero; arrastre no |
| IDE-0083 | S | IDE-0081; SCR-005 | Entregado; Cmd+Alt+Shift+U; porcentaje sin prefijo |
| IDE-0084 | S | IDE-0081; SCR-005 | Entregado; `libre 76.0%`; complemento; misma visibilidad; sin clic |
| IDE-0085 | S | IDE-0084 | Entregado; Cmd+Alt+Shift+F; porcentaje sin prefijo |
| IDE-0086 | S | IDE-0084 | Entregado; clic selecciona el tablero; arrastre no |
| IDE-0087 | S | IDE-0060; SCR-005 | Entregado; Cmd+Alt+Shift+P; `1/2`; no encuadra |
| IDE-0088 | S | IDE-0079 | Entregado `#716`; Cmd+Alt+Shift+O; el número, sin `om.` |
| IDE-0089 | S | IDE-0069 | Entregado `#718`; Cmd+Alt+Shift+N; el número, sin `tab.` |
| IDE-0090 | S | IDE-0063 | Entregado `#720`; Cmd+Alt+Shift+S; el número, sin `sel.` |
| IDE-0091 | S | IDE-0062 | Entregado `#721`; Cmd+Alt+Shift+Z; el mismo texto del rótulo; no vuelve al 100% |
| IDE-0092 | S | solución seleccionada | Entregado; `n ret.`; `len(offcuts)` de la solución seleccionada; oculta si 0; sin clic |
| IDE-0093 | S | IDE-0092 | Entregado `#725`; Cmd+Alt+Shift+R; el número, sin `ret.`; no promociona |
| IDE-0094 | S | IDE-0092 | Entregado; clic selecciona el tablero (`stock_panel_index`); no encuadra; no promociona; arrastre no |
| IDE-0095 | S | solución seleccionada | Entregado; `1/2 sol.`; índice con base 1; oculta si no hay o el índice no mapea |
| IDE-0096 | S | IDE-0095 | Entregado; Cmd+Alt+Shift+L; copia `1/2` sin `sol.`; no avanza |
| IDE-0097 | S | IDE-0095 | Entregado; clic avanza (`_step_layout_solution(1)`); arrastre no; no aplica el layout; no cambia el zoom |
| IDE-0098 | S | IDE-0095 | Entregado; `hueco 0.0%` / `gap 33.3%`; misma visibilidad que el índice; `0.0%` se muestra; sin clic |
| IDE-0099 | S | IDE-0098 | Entregado; Cmd+Alt+Shift+G; el porcentaje, sin `hueco`; no avanza |
| IDE-0100 | S | IDE-0098 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza; no aplica el layout |
| IDE-0101 | S | IDE-0095 | Diferido; sin costes por ahora |
| IDE-0102 | S | IDE-0101 | Diferido; sin costes por ahora |
| IDE-0103 | S | IDE-0095 | Entregado; `est. material` / `str. material`; misma visibilidad que el índice; `desconocida` se muestra; sin clic |
| IDE-0104 | S | IDE-0103 | Entregado; Cmd+Alt+Shift+Y; el nombre, sin `est.`; no avanza |
| IDE-0105 | S | IDE-0103 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0106 | S | IDE-0095 | Entregado `#743`; `n pza` / `n pcs`; `len(placements)`; `0` se muestra; sin clic |
| IDE-0107 | S | IDE-0106 | Entregado; Cmd+Alt+Shift+J; el número, sin `pza`; no avanza |
| IDE-0108 | S | IDE-0106 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0109 | S | IDE-0095 | Entregado; `fuera {n}` / `out {n}`; `len(omitted_piece_ids)`; `0` se muestra; sin clic; distinto de `n om.` |
| IDE-0110 | S | IDE-0109 | Entregado; Cmd+Alt+Shift+Q; el número, sin `fuera`; no avanza |
| IDE-0111 | S | IDE-0109 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0112 | S | IDE-0095 | Entregado; `pan. {n}` / `pnl {n}`; `len(panel_references)`; `0` se muestra; sin clic; distinto de `n tab.` |
| IDE-0113 | S | IDE-0112 | Entregado; Cmd+Alt+Shift+W; el número, sin `pan.`; no avanza |
| IDE-0114 | S | IDE-0112 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0115 | S | IDE-0095 | Entregado; `pts. {value}` / `pts {value}`; `score.total:.2f`; `0.00` se muestra; sin clic |
| IDE-0116 | S | IDE-0115 | Entregado; Cmd+Alt+Shift+V; el valor, sin `pts.`; no avanza |
| IDE-0117 | S | IDE-0115 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0118 | S | IDE-0095 | Entregado; `sbr. {value}` / `rem. {value}`; `board_waste_ratio(solution):.1%`; `0.0%` se muestra; sin clic; distinto de `libre` |
| IDE-0119 | S | IDE-0118 | Entregado; Cmd+Alt+Shift+E; el porcentaje, sin `sbr.`; no avanza |
| IDE-0120 | S | IDE-0118 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0121 | S | IDE-0095 | Entregado; `lrg. {length}` / `len. {length}`; `_format_length(solution.total_length_mm)`; `0 mm` se muestra; sin clic |
| IDE-0122 | S | IDE-0121 | Entregado; Cmd+Alt+Shift+H; el largo con unidad, sin `lrg.`; no avanza |
| IDE-0123 | S | IDE-0121 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0124 | S | IDE-0095 | Entregado; `anc. {length}` / `wid. {length}`; `_format_length(solution.total_width_mm)`; `0 mm` se muestra; sin clic |
| IDE-0125 | S | IDE-0124 | Entregado; Cmd+Alt+Shift+X; el ancho con unidad, sin `anc.`; no avanza |
| IDE-0126 | S | IDE-0124 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0127 | S | IDE-0095 | Entregado; `ár. {area}` / `area {area}`; `_format_area(solution.used_area_mm2)`; `0` se muestra; sin clic |
| IDE-0128 | S | IDE-0127 | Entregado; Cmd+Alt+Shift+A; el área con unidad, sin `ár.`; no avanza |
| IDE-0129 | S | IDE-0127 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0130 | S | IDE-0092 | Entregado; `retár. {area}` / `offar. {area}`; `_format_area(solution.total_offcut_area_mm2)`; `0` se muestra; sin clic; distinto de `n ret.` |
| IDE-0131 | S | IDE-0130 | Entregado; Cmd+Alt+Shift+I; el área con unidad, sin `retár.`; no avanza |
| IDE-0132 | S | IDE-0130 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0133 | S | IDE-0095 | Entregado; `env. {area}` / `bnd. {area}`; `_format_area(solution.bounding_area_mm2)`; `0` se muestra; sin clic |
| IDE-0134 | S | IDE-0133 | Entregado; Cmd+Alt+Shift+1; el área con unidad, sin `env.`; no avanza |
| IDE-0135 | S | IDE-0133 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0136 | S | IDE-0098 | Entregado; `hueár. {area}` / `gapar. {area}`; `_format_area(solution.waste_area_mm2)`; `0` se muestra; sin clic; distinto de `hueco n%` |
| IDE-0137 | S | IDE-0136 | Entregado; Cmd+Alt+Shift+2; el área con unidad, sin `hueár.`; no avanza |
| IDE-0138 | S | IDE-0136 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0139 | S | IDE-0118 | Entregado; `sbrár. {area}` / `remar. {area}`; `_format_area(board_waste_area_mm2)`; `0` se muestra; sin clic; distinto de `sbr. n%` |
| IDE-0140 | S | IDE-0139 | Entregado; Cmd+Alt+Shift+3; el área con unidad, sin `sbrár.`; no avanza |
| IDE-0141 | S | IDE-0139 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0142 | S | IDE-0112 | Entregado; `panár. {area}` / `pnlar. {area}`; `_format_area(board_total_area_mm2)`; `0` se muestra; sin clic; distinto de `pan. {n}` |
| IDE-0143 | S | IDE-0142 | Entregado; Cmd+Alt+Shift+4; el área con unidad, sin `panár.`; no avanza |
| IDE-0144 | S | IDE-0142 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0145 | S | IDE-0118 | Entregado; `aprv. {value}` / `util. {value}`; `board_utilization_ratio(solution):.1%`; `0.0%` se muestra; sin clic; distinto de `uso` |
| IDE-0146 | S | IDE-0145 | Entregado; Cmd+Alt+Shift+5; el porcentaje, sin `aprv.`; no avanza |
| IDE-0147 | S | IDE-0145 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0148 | S | IDE-0106 | Entregado; `rot. {n}` / `rot {n}`; `sum(1 for p in placements if p.rotated)`; `0` se muestra; sin clic; distinto de `n pza` |
| IDE-0149 | S | IDE-0148 | Entregado; Cmd+Alt+Shift+6; el número, sin `rot.`; no avanza |
| IDE-0150 | S | IDE-0148 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0151 | S | IDE-0148 | Entregado; `nrot. {n}` / `unrot {n}`; `sum(1 for p in placements if not p.rotated)`; `0` se muestra; sin clic; distinto de `rot. {n}` |
| IDE-0152 | S | IDE-0151 | Entregado; Cmd+Alt+Shift+7; el número, sin `nrot.`; no avanza |
| IDE-0153 | S | IDE-0151 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0154 | S | IDE-0148 | Entregado; `rot% {value}` / `rot% {value}`; `rotated / len(placements)`; `0.0%` se muestra; sin clic; distinto de `rot. {n}` |
| IDE-0155 | S | IDE-0154 | Entregado; Cmd+Alt+Shift+8; el porcentaje, sin `rot%`; no avanza |
| IDE-0156 | S | IDE-0154 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0157 | S | IDE-0151 | Entregado; `nrot% {value}` / `unrot% {value}`; `unrotated / len(placements)`; `0.0%` se muestra; sin clic; distinto de `nrot. {n}` |
| IDE-0158 | S | IDE-0157 | Entregado; Cmd+Alt+Shift+9; el porcentaje, sin `nrot%`; no avanza |
| IDE-0159 | S | IDE-0157 | Entregado `#808`; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0160 | S | IDE-0098 | Entregado; `env% {value}` / `bnd% {value}`; `1.0 - solution.waste_ratio` (`0.0%` si no hay envolvente); `0.0%` se muestra; sin clic; distinto de `aprv.` y `uso` |
| IDE-0161 | S | IDE-0160 | Entregado; Cmd+Alt+Shift+0; el porcentaje, sin `env%`; no avanza |
| IDE-0162 | S | IDE-0160 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0163 | S | IDE-0130 | Entregado; `ret% {value}` / `off% {value}`; `board_offcut_ratio(solution):.1%`; `0.0%` se muestra; sin clic; distinto de `n ret.` y `retár.` |
| IDE-0164 | S | IDE-0163 | Entregado; Cmd+Alt+Shift+F1; el porcentaje, sin `ret%`; no avanza |
| IDE-0165 | S | IDE-0163 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0166 | S | IDE-0115 | Entregado; `ptsh. {value}` / `ptsw {value}`; `score.waste_score:.2f`; `0.00` se muestra; sin clic; distinto de `pts.` |
| IDE-0167 | S | IDE-0166 | Entregado; Cmd+Alt+Shift+F2; el valor, sin `ptsh.`; no avanza |
| IDE-0168 | S | IDE-0166 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0169 | S | IDE-0115 | Entregado; `ptsu. {value}` / `ptsu {value}`; `score.material_usage_score:.2f`; `0.00` se muestra; sin clic; distinto de `pts.` y `ptsh.` |
| IDE-0170 | S | IDE-0169 | Entregado; Cmd+Alt+Shift+F3; el valor, sin `ptsu.`; no avanza |
| IDE-0171 | S | IDE-0169 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0172 | S | IDE-0115 | Entregado; `ptsc. {value}` / `ptsc {value}`; `score.cuts_score:.2f`; `0.00` se muestra; sin clic; distinto de `pts.`, `ptsh.` y `ptsu.` |
| IDE-0173 | S | IDE-0172 | Entregado; Cmd+Alt+Shift+F4; el valor, sin `ptsc.`; no avanza |
| IDE-0174 | S | IDE-0172 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0175 | S | IDE-0115 | Entregado; `ptsr. {value}` / `ptsr {value}`; `score.regularity_score:.2f`; `0.00` se muestra; sin clic; distinto de `pts.`, `ptsh.`, `ptsu.` y `ptsc.` |
| IDE-0176 | S | IDE-0175 | Entregado; Cmd+Alt+Shift+F5; el valor, sin `ptsr.`; no avanza |
| IDE-0177 | S | IDE-0175 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0178 | S | IDE-0115 | Entregado; `ptsv. {value}` / `ptsg {value}`; `score.grain_score:.2f`; `0.00` se muestra; sin clic; distinto de `pts.`, `ptsh.`, `ptsu.`, `ptsc.` y `ptsr.` |
| IDE-0179 | S | IDE-0178 | Entregado; Cmd+Alt+Shift+F6; el valor, sin `ptsv.`; no avanza |
| IDE-0180 | S | IDE-0178 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0181 | S | IDE-0095 | Entregado; `comp. sí` / `full yes`; `comp. no` / `full no`; `is_complete`; misma visibilidad que el índice; sin clic |
| IDE-0182 | S | IDE-0181 | Entregado; Cmd+Alt+Shift+F7; el valor, sin `comp.`; no avanza |
| IDE-0183 | S | IDE-0181 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0184 | S | IDE-0092 | Entregado; `maxr. {area}` / `maxo {area}`; oculta si no hay retales; distinta de `n ret.`, `retár.` y `ret%`; sin clic |
| IDE-0185 | S | IDE-0184 | Entregado; Cmd+Alt+Shift+F8; el valor, sin `maxr.`; no avanza |
| IDE-0186 | S | IDE-0184 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0187 | S | IDE-0092 | Entregado; `minr. {area}` / `mino {area}`; oculta si no hay retales; distinta de `maxr.`, `n ret.`, `retár.` y `ret%`; sin clic |
| IDE-0188 | S | IDE-0187 | Entregado; Cmd+Alt+Shift+F9; el valor, sin `minr.`; no avanza |
| IDE-0189 | S | IDE-0187 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0190 | S | IDE-0184 | Entregado; `maxd. {size}` / `maxd {size}` vía `_format_size` del retal de mayor área; oculta si no hay retales; distinta de `maxr.`; sin clic |
| IDE-0191 | S | IDE-0190 | Entregado; Cmd+Alt+Shift+F10; el valor, sin `maxd.`; no avanza |
| IDE-0192 | S | IDE-0190 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0193 | S | IDE-0187 | Entregado; `mind. {size}` / `mind {size}` vía `_format_size` del retal de menor área; oculta si no hay retales; distinta de `minr.` y `maxd.`; sin clic |
| IDE-0194 | S | IDE-0193 | Entregado; Cmd+Alt+Shift+F11; el valor, sin `mind.`; no avanza |
| IDE-0195 | S | IDE-0193 | Entregado `#850`; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0196 | S | IDE-0187 | Entregado `#852`; `medr. {area}` / `avgo {area}` media de áreas; oculta si no hay retales; distinta de `minr.`, `maxr.` y `retár.`; sin clic |
| IDE-0197 | S | IDE-0196 | Entregado `#853`; Cmd+Alt+Shift+F12; el valor, sin `medr.`; no avanza |
| IDE-0198 | S | IDE-0196 | Entregado `#855`; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0199 | S | IDE-0196 | Entregado; `mdnr. {area}` / `medo {area}` mediana de áreas; oculta si no hay retales; distinta de `medr.`, `minr.`, `maxr.` y `retár.`; sin clic |
| IDE-0200 | S | IDE-0199 | Entregado; Cmd+Alt+Shift+-; el valor, sin `mdnr.`; no avanza |
| IDE-0201 | S | IDE-0199 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0202 | S | IDE-0199 | Entregado; `mdnd. {size}` / `medd {size}` vía `_format_size` del retal de área mediana (orden `(area, length, width)`; n impar → medio; n par → el inferior de los dos centrales); oculta si no hay retales; distinta de `mdnr.`, `maxd.` y `mind.`; sin clic |
| IDE-0203 | S | IDE-0202 | Entregado; Cmd+Alt+Shift+=; el L×A, sin `mdnd.`; no avanza |
| IDE-0204 | S | IDE-0202 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0205 | S | IDE-0196 | Entregado; `mdds. {size}` / `avgd {size}` vía `_format_size` del retal cuya área está más próxima a la media (empate: menor `(length, width)`); oculta si no hay retales; distinta de `medr.`, `mdnd.`, `maxd.` y `mind.`; sin clic |
| IDE-0206 | S | IDE-0205 | Entregado; Cmd+Alt+Shift+[; el L×A, sin `mdds.`; no avanza |
| IDE-0207 | S | IDE-0205 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0208 | S | IDE-0184 | Entregado; `ampr. {area}` / `spno {area}` = mayor área − menor área; oculta si no hay retales; `0` se muestra con un retal; distinta de `maxr.`, `minr.` y `retár.`; sin clic |
| IDE-0209 | S | IDE-0208 | Entregado; Cmd+Alt+Shift+]; el valor, sin `ampr.`; no avanza |
| IDE-0210 | S | IDE-0208 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0211 | S | IDE-0184 | Entregado; `cmay. {value}` / `lsh {value}` = mayor área / suma; oculta si no hay retales; `100.0%` con un retal; distinta de `maxr.`, `retár.`, `ret%` y `ampr.`; sin clic |
| IDE-0212 | S | IDE-0211 | Entregado; Cmd+Alt+Shift+\\ (barra invertida); el porcentaje, sin `cmay.`; no avanza |
| IDE-0213 | S | IDE-0211 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0214 | S | IDE-0187 | Entregado; `cmen. {value}` / `ssh {value}` = menor área / suma; oculta si no hay retales; `100.0%` con un retal; distinta de `cmay.`, `minr.` y `retár.`; sin clic |
| IDE-0215 | S | IDE-0214 | Entregado; Cmd+Alt+Shift+; el porcentaje, sin `cmen.`; no avanza |
| IDE-0216 | S | IDE-0214 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0217 | S | IDE-0190 | Entregado; `relr. {value}` / `aspr {value}` = max(L, A) / min(L, A) del retal de mayor área (empate por largo y ancho, como `maxd.`); oculta si no hay retales; `1.00` si es cuadrado; distinta de `maxd.`; sin clic |
| IDE-0218 | S | IDE-0217 | Entregado; Cmd+Alt+Shift+' el valor, sin `relr.`; no avanza |
| IDE-0219 | S | IDE-0217 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0220 | S | IDE-0193 | Entregado; `relm. {value}` / `asps {value}` = max(L, A) / min(L, A) del retal de menor área (empate por largo y ancho, como `mind.`); oculta si no hay retales; `1.00` si es cuadrado; distinta de `mind.` y de `relr.`; sin clic |
| IDE-0221 | S | IDE-0220 | Entregado; Cmd+Alt+Shift+\` el valor, sin `relm.`; no avanza |
| IDE-0222 | S | IDE-0220 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0223 | S | IDE-0202 | Entregado; `reln. {value}` / `aspm {value}` = max(L, A) / min(L, A) del retal de área mediana (orden `(area, length, width)`; n impar → medio; n par → el inferior de los dos centrales, como `mdnd.`); oculta si no hay retales; `1.00` si es cuadrado; distinta de `mdnd.`, `relr.` y `relm.`; sin clic |
| IDE-0224 | S | IDE-0223 | Entregado; Cmd+Alt+Shift+, el valor, sin `reln.`; no avanza |
| IDE-0225 | S | IDE-0223 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0226 | S | IDE-0205 | Entregado; `rela. {value}` / `aspa {value}` = max(L, A) / min(L, A) del retal cuya área está más próxima a la media (empate: menor `(length, width)`, como `mdds.`); oculta si no hay retales; `1.00` si es cuadrado; distinta de `mdds.`, `reln.`, `relr.` y `relm.`; sin clic |
| IDE-0227 | S | IDE-0226 | Entregado; Cmd+Alt+Shift+. el valor, sin `rela.`; no avanza |
| IDE-0228 | S | IDE-0226 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0229 | S | IDE-0217 | Entregado; `arel. {value}` / `spna {value}` = max(aspect)−min(aspect); oculta si no hay retales; `0.00` con un retal; distinta de `ampr.`, `relr.`, `relm.`, `reln.` y `rela.`; sin clic |
| IDE-0230 | S | IDE-0229 | Entregado; Cmd+Alt+Shift+/ el valor, sin `arel.`; no avanza |
| IDE-0231 | S | IDE-0229 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0232 | S | IDE-0226 | Entregado; `relp. {value}` / `asav {value}` = media de max(L,A)/min(L,A) de todos los retales; distinta de `rela.`/`aspa`; oculta si no hay retales; `1.00` si todos cuadrados; sin clic |
| IDE-0233 | S | IDE-0232 | Entregado; Cmd+Alt+Shift+? el valor, sin `relp.`; no avanza |
| IDE-0234 | S | IDE-0232 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0235 | S | IDE-0232 | Entregado; `mrel. {value}` / `mdas {value}` = mediana de max(L,A)/min(L,A) de todos los retales; n par → inferior de los dos centrales; distinta de `reln.`/`aspm` y de `relp.`/`asav`; oculta si no hay retales; `1.00` si todos cuadrados; sin clic |
| IDE-0236 | S | IDE-0235 | Entregado; Cmd+Alt+Shift+{ el valor, sin `mrel.`; no avanza |
| IDE-0237 | S | IDE-0235 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0238 | S | IDE-0235 | Entregado; `drel. {value}` / `sdas {value}` = pstdev de max(L,A)/min(L,A) de todos los retales; distinta de `arel.`, `relp.` y `mrel.`; oculta si no hay retales; `0.00` con un retal; sin clic |
| IDE-0239 | S | IDE-0238 | Entregado; Cmd+Alt+Shift+} el valor, sin `drel.`; no avanza |
| IDE-0240 | S | IDE-0238 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0241 | S | IDE-0238 | Entregado; `grel. {value}` / `gmas {value}` = geometric_mean de max(L,A)/min(L,A) de todos los retales; distinta de `arel.`, `relp.`, `mrel.` y `drel.`; oculta si no hay retales; `1.00` si todos cuadrados; sin clic |
| IDE-0242 | S | IDE-0241 | Entregado; Cmd+Alt+Shift+\| el valor, sin `grel.`; no avanza |
| IDE-0243 | S | IDE-0241 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0244 | S | IDE-0241 | Entregado; `xrel. {value}` / `mxas {value}` = máximo de max(L,A)/min(L,A) de todos los retales; distinta de `relr.` y `arel.`; oculta si no hay retales; `1.00` si todos cuadrados; sin clic |
| IDE-0245 | S | IDE-0244 | Entregado; copia el valor, sin `xrel.`; no avanza; solo menú, sin atajo (decisión 2026-11-24: Cmd+Alt+Shift+ agotado en letras, dígitos y F1–F12) |
| IDE-0246 | S | IDE-0244 | Entregado; clic selecciona `solution:{index}`; arrastre no; no avanza |
| IDE-0247 | S | — | En curso; secciones Resumen, Áreas, Rotación, Puntuación y Retales; 41 valores que hoy solo están en la barra; mismos valores y formato; la barra no cambia. Contrato: `REVIEW-2027-01-01` §3 |
| IDE-0248 | M | IDE-0247 | Quedan ruta, colocadas, omitidas, índice de solución, selección, kerf y zoom; acciones y atajos de copiar sin cambios; seleccionar tableros con retales pasa a menú |
| IDE-0249 | S | IDE-0248 | `eventFilter`, `i18n`, tests, SCR, guía, UAT y texto de ficha `1.0.0`; no toca el envío `0.4.4` |

---

## Épicas (Fase 3)

| ID | Título | Estado | Prioridad | Ideas |

| --- | --- | --- | --- | --- |
| EP-001 | API pública y contratos | 🟢 | P1 | IDE-0006 |
| EP-002 | Automatización y batch | 🟢 | P1 | IDE-0006 |
| EP-003 | Integraciones remotas | 🟢 | P2 | IDE-0006 |

Detalle: `docs/masterplan/epics/`.

---

## Reglas de mantenimiento

- Cada nueva idea comienza como **IDE**.
- Cuando una idea se aprueba para desarrollo, se vincula a una Épica (EP) y
  posteriormente a uno o varios Sprints (SPR).
- Las funcionalidades completadas permanecerán en este documento como histórico.
- Ninguna entrada se elimina; únicamente cambia de estado.

---

## Estado

**Estado actual:** 🟢 Actualizado — IDE-0001…0184 Studio/Core
completadas (ciclo `0.4.4` ola 1 + 0031…0094; `#647`/`#649`/`#651`/
`#653`/`#654`/`#655`/`#657`/`#658`/`#659`/`#661`/`#662`/`#663`/`#664`/
`#665`/`#666`/`#667`/`#671`/`#672`/`#673`/`#675`/`#676`/`#678`/`#680`/
`#682`/`#683`/`#684`/`#686`/`#692`/`#693`/`#695`/`#702`/`#706`/`#715`/
`#716`/`#718`/`#720`/`#721`/`#724`/`#725`/`#738`/`#740`/`#741`/`#742`).
Séptima…duodécima ola cerradas; IDE-0079 `#706`; IDE-0080 `#707`.
Decimotercera ola cerrada (0082 entregada). Decimocuarta ola cerrada
(0086 entregada). IDE-0087 `#715`; IDE-0088 `#716`; IDE-0089 `#718`.
Decimoquinta ola cerrada (0090 entregada `#720`). Decimosexta ola
cerrada (0094 entregada). Decimoséptima ola cerrada (0098 entregada).
Decimoctava ola: 0100 entregada. IDE-0101 e IDE-0102 diferidas (sin costes).
Decimonovena ola cerrada (0106 `#743`). Vigésima ola cerrada (0110 entregada).
Vigesimoprimera ola cerrada (0114 entregada). Vigesimosegunda ola cerrada
(0118 entregada). Vigesimotercera ola cerrada (0122 entregada).
Vigesimocuarta ola cerrada (0126 `#766`). Vigesimoquinta ola cerrada
(0130 `#771`). Vigesimosexta ola cerrada (0134 `#777`).
Vigesimoséptima ola cerrada (0138 entregada). Vigesimoctava ola
cerrada (0142 entregada). Vigesimonovena ola cerrada (0146 entregada).
Trigésima ola cerrada (0150 entregada). Trigésima primera ola
cerrada (0154 entregada `#802`). Trigésima segunda ola cerrada (0158
entregada `#807`). Trigésima tercera ola cerrada (0162 entregada).
Trigésima cuarta ola cerrada (0166 entregada).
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
Quincuagésima segunda ola cerrada (0234 entregada).
Quincuagésima tercera ola cerrada (0237 entregada).
Quincuagésima cuarta ola cerrada (0240 entregada; ciclo `0.4.5.dev0`).
Quincuagésima quinta ola cerrada (0243 entregada; ciclo `0.4.5.dev0`).
Quincuagésima sexta ola cerrada (0246 entregada; ciclo `0.4.5.dev0`).
Quincuagésima séptima ola abierta (0247…0249; ciclo `1.0.0.dev0`).
IDE-0007 🟢 MVP+eval (2026-09-12; LLM diferido).
EP (001…003) Fase 3 entregadas. Snapshot:
`REVIEW-2027-01-01-planificacion.md`.

Próximo foco:

1. Ola 57 abierta: métricas en el Inspector (0247), barra reducida
   (0248) y limpieza (0249), en ese orden. IDE-0101 e IDE-0102
   diferidas, sin costes. Bloqueados sin reanudar: DT-0006 C
   (DEC-0010), IDE-0008 (SDK posterior), LLM (DEC-0011). Ops MAS:
   revisión exprés concedida el 2026-12-31 (**no cancelar el envío**).

2. Mantener piloto DT-0006 D; no abrir C sin demanda multi-usuario.
3. Ciclo `1.0.0.dev0` abierto; `v0.4.4` publicado.
4. Plugins (IDE-0008) — XL; no priorizar sin ADR-004 operativo.
5. LLM opt-in — solo tras DEC-0011 / política de datos (eval ya cerrada).
