# Plan y seguimiento — Empaquetado macOS y Mac App Store (MAS)

**Estado:** 🟢 Fases 1–5 completadas · App **`BoardComposer` (`0.4.4`, Apple ID `6834470521`, SKU `BC-MACOS-001`)** en estado **Lista para revisión (*Ready for Review*)** en App Store Connect  
**Versión base:** `0.4.4` (build `46` · ciclo `0.4.5.dev0`)  
**Plataforma destino:** macOS (`arm64` Apple Silicon, `LSMinimumSystemVersion = 14.0`)  
**Canal principal:** Mac App Store (`dist/BoardComposer-0.4.4.pkg` firmado con App Sandbox)

---

## 1. Fidelidad con Apple HIG y App Store Review Guidelines (macOS)

| Criterio de Apple (HIG / Review Guideline) | Implementación en BoardComposer | Estado |
| --- | --- | --- |
| **HIG — App Icons (macOS)** | `studio/assets/AppIcon.icns` generado con `iconutil` (`16` a `1024` px `@1x`/`@2x`), sin pre-máscara para que macOS aplique la máscara squircle y efectos dinámicos. | 🟢 Listo |
| **HIG — The Menu Bar (macOS App Menu)** | `QAction.MenuRole`: `AboutRole` (`about`), `PreferencesRole` (`preferences` con `⌘,`) y `QuitRole` (`exit` con `⌘Q`) ubicados automáticamente en el menú **BoardComposer** de macOS. | 🟢 Listo |
| **Guideline 2.4.5(i) — App Sandbox** | `packaging/macos/entitlements.mas.plist` (`com.apple.application-identifier = V29BTBRY6G.com.edefrutos.boardcomposer`, `com.apple.developer.team-identifier = V29BTBRY6G`, `com.apple.security.app-sandbox = true`, `com.apple.security.files.user-selected.read-write = true`, `com.apple.security.print = true`) y `entitlements.inherit.plist` para binarios internos. | 🟢 Listo |
| **Guideline 2.4.5(i) — Rutas dentro del contenedor Sandbox** | En App Sandbox, `~/.boardcomposer/` se resuelve dentro del contenedor (`~/Library/Containers/com.edefrutos.boardcomposer/Data/.boardcomposer/`). Además, `bcproj_revisions.py` hace fallback automático a `~/.boardcomposer/revs/` cuando el sandbox impide crear carpetas ocultas `.revs/` junto al archivo elegido por el usuario. | 🟢 Listo |
| **Guideline 2.5.1 — Sin APIs privadas** | `packaging/macos/BoardComposer.spec` excluye explícitamente `PySide6.QtWebEngine*`, `QtQml*`, `QtQuick*`, `Qt3D*` y módulos de test/desarrollo. | 🟢 Listo |
| **Export Compliance (`ITSAppUsesNonExemptEncryption`)** | Declarado `<false/>` en `packaging/macos/Info.plist` para evitar bloqueos de cuestionario de cifrado en App Store Connect / TestFlight. | 🟢 Listo |
| **Document Types & UTType (`.bcproj`)** | Declarados `CFBundleDocumentTypes` y `UTExportedTypeDeclarations` (`com.edefrutos.boardcomposer.project`) en `packaging/macos/Info.plist`. | 🟢 Listo |

---

## 2. Identificadores y certificados registrados (Apple Developer)

| Elemento | Valor registrado | Estado |
| --- | --- | --- |
| **Apple Developer Team** | `Eugenio de Frutos Sanchez` (`V29BTBRY6G`) | 🟢 Activo |
| **Apple ID de la App** | `6834470521` | 🟢 Asignado en App Store Connect |
| **SKU** | `BC-MACOS-001` | 🟢 Registrado |
| **Bundle ID** | `com.edefrutos.boardcomposer` (`V29BTBRY6G.com.edefrutos.boardcomposer`) | 🟢 Registrado |
| **Categoría App Store** | `public.app-category.productivity` | 🟢 Definido en `Info.plist` |
| **Certificado App (MAS)** | `Apple Distribution: Eugenio de Frutos Sanchez (V29BTBRY6G)` (`C4F503FE87828623C3664F818F9C9E350FCCEB5A`) | 🟢 Instalado y verificado |
| **Certificado Installer (MAS)** | `3rd Party Mac Developer Installer: Eugenio de Frutos Sanchez (V29BTBRY6G)` (`60E5E198326F445869749D36C5A7659DE83D94E6`) | 🟢 Instalado y verificado |
| **Provisioning Profile** | `BoardComposer.provisionprofile` (UUID `f04a5255-d9fb-4c7e-a593-90a24caf1e04`, tipo `STORE`, expira `2027-09-12`) | 🟢 Incrustado (`embedded.provisionprofile`) |

---

## 3. Fases de ejecución y checklist de seguimiento

### Fase 1 — Activos e `Info.plist` / `.icns` (🟢 Completada)

- [x] Generar `studio/assets/AppIcon.icns` (`16`, `32`, `128`, `256`, `512`, `1024` px `@1x`/`@2x`) con `sips` + `iconutil`.
- [x] Priorizar `AppIcon.icns` en `studio/branding.py` (`app_icon()`).
- [x] Crear `packaging/macos/Info.plist` con `CFBundleIdentifier = com.edefrutos.boardcomposer`, `ITSAppUsesNonExemptEncryption = false` y UTType `com.edefrutos.boardcomposer.project` para `.bcproj`.

### Fase 2 — Adaptación a App Sandbox y Apple HIG (🟢 Completada)

- [x] Configurar `QAction.MenuRole` (`AboutRole`, `PreferencesRole`, `QuitRole`) en `studio/main_window.py` para integración nativa con la barra de menús de macOS.
- [x] Adaptar `src/boardcomposer/io/bcproj_revisions.py` para hacer fallback a `~/.boardcomposer/revs/<nombre>-<hash>.revs` cuando `APP_SANDBOX_CONTAINER_ID` está activo o `mkdir` junto al `.bcproj` lanza `PermissionError`.
- [x] Adaptar `studio/whats_new.py` y `studio/version.py` para resolver recursos (`CHANGELOG.md`, `pyproject.toml`, `docs/user/GUIA-RAPIDA.md`) desde `sys._MEIPASS` cuando la app corre empaquetada.
- [x] Crear `packaging/macos/entitlements.mas.plist` y `packaging/macos/entitlements.inherit.plist`.

### Fase 3 — Construcción del bundle `.app` con PyInstaller (🟢 Completada)

- [x] Añadir grupo opcional `packaging = ["pyinstaller>=6.0"]` en `pyproject.toml`.
- [x] Crear `packaging/macos/BoardComposer.spec` y script `packaging/macos/build_mas.sh` (+ target `make build-macos-app`).
- [x] Ejecutar build local del bundle `.app` (`dist/BoardComposer.app`, 104 MB, `arm64`, 0 restos de `QtWebEngine`, `Info.plist` OK).
- [x] Verificar arranque de `dist/BoardComposer.app` (`RUNNING OK`).

### Fase 4 — Firma profunda (`codesign`) y empaquetado `.pkg` (🟢 Completada)

Comando reproducible ejecutado:

```bash
PROVISION_PROFILE="packaging/macos/BoardComposer.provisionprofile" \
MAS_APP_IDENTITY="C4F503FE87828623C3664F818F9C9E350FCCEB5A" \
MAS_INSTALLER_IDENTITY="60E5E198326F445869749D36C5A7659DE83D94E6" \
make build-macos-app
```

- [x] Limpieza automática de atributos extendidos (`xattr -cr`) e `Icon\r`.
- [x] Copia de `BoardComposer.provisionprofile` a `dist/BoardComposer.app/Contents/embedded.provisionprofile`.
- [x] Firma de todos los binarios Mach-O (`.so`, `.dylib`) y `.framework` internos con `entitlements.inherit.plist`, y del bundle principal `dist/BoardComposer.app` con `entitlements.mas.plist` (`Apple Distribution: Eugenio de Frutos Sanchez (V29BTBRY6G)`).
- [x] Verificación `codesign --verify --deep --strict --verbose=2 dist/BoardComposer.app` → `valid on disk` / `satisfies its Designated Requirement`.
- [x] Generación y verificación de `dist/BoardComposer-0.4.4.pkg` (43 MB) con `productbuild` + `pkgutil --check-signature` (`3rd Party Mac Developer Installer: Eugenio de Frutos Sanchez (V29BTBRY6G)`).

### Fase 5 — Validación y subida a App Store Connect (🟢 Lista para revisión)

- [x] Subir `dist/BoardComposer-0.4.4.pkg` con **Transporter.app** (builds `44`–`46` procesadas en TestFlight sin errores).
- [x] Probar compilación desde **TestFlight para macOS** (verificado contenedor Sandbox, versión `0.4.4` desde `Info.plist`, botones y redimensionado `1440×900`).
- [x] Completar metadatos, política de privacidad y capturas 16:10 de App Store Connect usando la sección 5 de este documento.
- [x] Seleccionar compilación de `0.4.4` y dejar la app en estado **Lista para revisión (*Ready for Review*)** (Apple ID `6834470521`).

---

## 5. Formulario completo para App Store Connect (Copiar y pegar)

### 5.1 Alta inicial («Nueva App» / New App)

| Campo en App Store Connect | Valor a rellenar |
| --- | --- |
| **Plataformas (Platforms)** | `macOS` |
| **Nombre (Name)** | `BoardComposer` *(máx. 30 caracteres)* |
| **Idioma principal (Primary Language)** | `Español (España)` *(Spanish - Spain)* |
| **ID del paquete (Bundle ID)** | `BoardComposer - com.edefrutos.boardcomposer` |
| **SKU** | `BC-MACOS-001` |
| **ID de Apple (Apple ID)** | `6834470521` |
| **Acceso de usuarios (User Access)** | `Acceso completo (Full Access)` |

---

### 5.2 Información de la App (App Information)

| Campo | Español (ES) | English (EN-US) |
| --- | --- | --- |
| **Nombre (30 máx.)** | `BoardComposer Studio` | `BoardComposer Studio` |
| **Subtítulo (30 máx.)** | `Optimizador de corte 2D` | `2D Panel Cut Optimizer` |
| **Categoría principal** | `Productividad` (*Productivity*) | `Productivity` |
| **Categoría secundaria** | `Diseño gráfico` (*Graphics & Design*) | `Graphics & Design` |
| **Derechos de contenido** | **No** *(No contiene, muestra ni accede a contenido de terceros)* | **No** |

---

### 5.3 Clasificación por edades (Age Rating) y Regulaciones

- **Cuestionario de clasificación por edades (todas las casillas):**
  - Violencia, contenido sexual, lenguaje soez, drogas/alcohol/tabaco, apuestas, terror, información médica, acceso web sin restricciones: **Ninguno / No (None)** en todas.
  - **Resultado automático:** `4+`.
- **Ley de Servicios Digitales de la UE (DSA — Comerciante / Trader):**
  - Seleccionar según corresponda a tu estado fiscal en App Store Connect.
- **Cifrado y cumplimiento de exportación (Export Compliance):**
  - *¿Tu app utiliza cifrado?* → **No** (ya está preconfigurado en `Info.plist` con `ITSAppUsesNonExemptEncryption = false`).

---

### 5.4 Privacidad de la App (App Privacy — «Nutrition Labels»)

- **URL de la política de privacidad (Privacy Policy URL):**
  `https://github.com/edfrutos/boardcomposer/blob/main/docs/PRIVACY.md`
- **Cuestionario de recopilación de datos (*Data Collection*):**
  - *¿Tú o tus socios terceros recopiláis datos de esta app?* → **No, no recopilamos datos de esta app** (*No, we do not collect data from this app*).

---

### 5.5 Textos de la versión `0.4.4` — Español (España)

**Texto promocional (Promotional Text — máx. 170 caracteres; 159 car.):**

```text
Optimiza el despiece de tableros en tu taller: compara soluciones de corte 2D, controla veta y espesor de sierra (kerf) y exporta planos CAD/PDF y presupuestos.
```

**Descripción (Description — máx. 4000 caracteres):**

```text
BoardComposer Studio es una herramienta de escritorio para carpinteros, ebanistas, fabricantes de mobiliario y talleres de corte que necesitan optimizar el despiece de tableros 2D sobre uno o varios paneles físicos.

A diferencia de las calculadoras rígidas que imponen un único resultado, BoardComposer genera, valida, puntúa y explica múltiples alternativas de corte para que tú conserves siempre la decisión final.

CARACTERÍSTICAS PRINCIPALES

• Optimización multipanel real (MaxRects y Skyline):
  Empaqueta piezas sobre múltiples tableros físicos respetando compatibilidad de material, espesor, cantidades en stock y dirección de la veta.

• Ajustes reales de taller:
  Configura el espesor de sierra (kerf), bloquea la rotación en piezas con veta fija, intercambia piezas colocadas, sugiere huecos libres y congela colocaciones para re-empaquetar solo las piezas omitidas.

• Comparador visual y explicación local:
  Compara soluciones candidatas por aprovechamiento, área envolvente, número de cortes, regularidad y respeto de veta. Incluye explicación detallada en lenguaje natural 100 % local (sin enviar datos a la nube).

• Gestión de retales y catálogo de materiales:
  Identifica automáticamente los retales aprovechables de cada tablero y promuévelos al inventario del proyecto con un clic. Mantén tu propio catálogo local de materiales, espesores y precios por m².

• Exportación lista para taller y cliente:
  - Planos de corte en PDF, SVG, DXF (con capas por rol: PANELS, PIECES, OFFCUTS, DIMS, SEQ, META) y PNG/JPEG.
  - Lista de corte de taller ordenada por secuencia de sierra (CSV y PDF).
  - Presupuesto de material y mano de obra opcional en PDF listo para entregar al cliente.

• Importación rápida:
  Importa listados de piezas e inventario de tableros desde archivos CSV o Excel (.xlsx) con vista previa y mapeo de columnas.

• 100 % local, privado y sin suscripciones:
  Funciona completamente offline en tu Mac. No requiere cuenta, no usa telemetría y guarda un historial local de revisiones de tus proyectos (.bcproj).
```

**Palabras clave (Keywords — máx. 100 caracteres, separadas por comas sin espacios; 96 car.):**

```text
carpinteria,despiece,tableros,corte,madera,optimizador,nesting,plano,dxf,presupuesto,taller,cad
```

**Novedades de esta versión (What's New in This Version):**

```text
Versión inicial en Mac App Store (0.4.4):
• Motor de optimización 2D multipanel con algoritmos MaxRects y Skyline.
• Control de espesor de sierra (kerf), dirección de veta y promoción de retales a inventario.
• Comparador de soluciones con métricas detalladas en barra de estado e Inspector.
• Exportación de planos (PDF, SVG, DXF por capas, PNG/JPEG), lista de corte y presupuesto PDF con mano de obra.
```

**URL de soporte (Support URL):**

```text
https://github.com/edfrutos/boardcomposer/issues
```

**URL de marketing (Marketing URL — opcional):**

```text
https://github.com/edfrutos/boardcomposer
```

**Derechos de autor (Copyright):**

```text
© 2026 Eugenio de Frutos Sánchez
```

---

### 5.6 Textos de la versión `0.4.4` — English (U.S. / U.K.)

**Name (30 chars max):**

```text
BoardComposer Studio
```

**Subtitle (30 chars max):**

```text
2D Panel Cut Optimizer
```

**Promotional Text (170 chars max; 156 chars):**

```text
Optimize 2D sheet goods cutting in your workshop: compare multi-panel layouts, lock wood grain, set saw kerf, and export CAD/PDF cut lists and quotes.
```

**Description:**

```text
BoardComposer Studio is a desktop tool for woodworkers, cabinetmakers, furniture makers, and cutting workshops that need to optimize 2D sheet goods cutting across one or multiple stock panels.

Unlike rigid calculators that force a single output, BoardComposer generates, validates, scores, and explains multiple layout candidates so you always keep the final decision.

KEY FEATURES

• True Multi-Panel Optimization (MaxRects & Skyline):
  Pack pieces across multiple physical boards while enforcing material compatibility, thickness, stock quantities, and grain direction.

• Real Workshop Controls:
  Configure saw blade kerf, lock rotation on grain-sensitive pieces, swap placed pieces, suggest free gaps, and freeze approved placements to re-pack omitted pieces.

• Visual Comparator & Local Explanation:
  Compare candidate solutions by board utilization, bounding area, cut score, regularity, and grain alignment. Includes a built-in natural-language explanation engine running 100% locally on your Mac.

• Offcut Tracking & Material Catalog:
  Automatically report usable offcuts per panel and promote them to project stock in one click. Maintain your own local catalog of materials, thicknesses, and prices per m².

• Workshop & Client-Ready Exports:
  - Cutting plans in PDF, SVG, layered DXF (PANELS, PIECES, OFFCUTS, DIMS, SEQ, META), and PNG/JPEG.
  - Saw-ordered workshop cut lists in CSV and PDF.
  - Client-ready PDF material and optional labor quotes.

• Fast Tabular Import:
  Import piece lists and board inventories from CSV or Excel (.xlsx) files with row validation preview and column mapping templates.

• 100% Local, Private & Offline:
  Runs entirely offline on your Mac with no accounts, no cloud dependencies, and no telemetry.
```

**Keywords (100 chars max; 94 chars):**

```text
woodworking,cutlist,optimizer,nesting,sheetgoods,plywood,cabinet,carpentry,panel,saw,dxf,quote
```

**What's New in This Version:**

```text
Initial Mac App Store release (0.4.4):
• Multi-panel 2D cutting optimization with MaxRects and Skyline solvers.
• Saw kerf, wood grain lock, and offcut promotion to stock inventory.
• Solution comparator with full status-bar and Inspector metrics.
• PDF/SVG/layered-DXF plan exports, saw-ordered cut lists, and PDF quotes.
```

---

### 5.7 Información para Revisión de la App (App Review Information)

- **Inicio de sesión requerido (Sign-in required):** **Desmarcar (No)** — la app no tiene login.
- **Notas para el revisor (Notes for Review):**

```text
Thank you for reviewing BoardComposer Studio!

No account, login, or external hardware is required to test the application.

The interface follows the macOS preferred language on first launch (English, or Spanish on Spanish systems). It can be changed in Settings > Language.

I am an individual developer (Eugenio de Frutos Sanchez) and I design, write and maintain all of BoardComposer Studio's code myself. "EDF Developer" on the app icon is only my personal label, not a separate company or app-generation service.

Quick 1-minute walkthrough to test all core features:
1. On the Welcome screen, click "Sample project" — or press Cmd+Shift+D. This loads a ready-to-use multi-panel project with sample boards and pieces.
2. Press Cmd+Return ("Calculate layout") to run the 2D multi-panel solver.
3. Switch between candidate solutions in the bottom Comparator table or Explorer tree, and press Cmd+Alt+E to open the local candidate explanation dialog.
4. Press Cmd+Alt+C to export a workshop Cut List (CSV or PDF), Cmd+Alt+Q to export a PDF Quote, or Cmd+Shift+E to export the cutting plan (SVG, PDF, DXF, PNG, JPEG) using the standard macOS Save panel.
```

---

### 5.8 Capturas de pantalla para Mac App Store (Requisitos)

Apple exige entre **1 y 10 capturas de pantalla** de macOS en relación de aspecto **16:10** en cualquiera de estas resoluciones exactas:

- `1280 × 800` px
- `1440 × 900` px
- `2560 × 1600` px
- `2880 × 1800` px

**5 capturas recomendadas (con `scripts/captura-boardcomposer.sh`):**

```bash
# 1. Abre la aplicación empaquetada
open dist/BoardComposer.app

# 2. Captura 1 — Pantalla de Inicio (Welcome)
scripts/captura-boardcomposer.sh 1-welcome

# 3. Pulsa Cmd+Shift+D (Proyecto demo) y Cmd+Return (Calcular layout)
#    Captura 2 — Workspace multipanel + Inspector
scripts/captura-boardcomposer.sh 2-workspace

# 4. Abre Explicar candidata (Cmd+Alt+E) encima de la ventana de 1440×900
#    Captura 3 — Comparador + Explicación local
scripts/captura-boardcomposer.sh --sin-redimensionar 3-comparador-explicar

# 5. Abre Exportar solución (Cmd+Shift+E)
#    Captura 4 — Diálogo de Exportación con vista previa
scripts/captura-boardcomposer.sh --sin-redimensionar 4-exportar

# 6. Abre Catálogo de materiales (Cmd+Alt+T)
#    Captura 5 — Catálogo de materiales y precios
scripts/captura-boardcomposer.sh --sin-redimensionar 5-catalogo
```

Las 5 capturas quedan en `~/Desktop/appstore-*.png` a `2880 × 1800` px (o `1440 × 900` px) listas para arrastrar a App Store Connect.

---

## 4. Registro de progreso

| Fecha | Fase | Hito / Resultado | Estado |
| --- | --- | --- | --- |
| 2026-11-12 | Prep | Cierre de `v0.4.4`, UAT smoke en macOS `OK` y creación del plan de seguimiento | 🟢 Hecho |
| 2026-11-13 | Fase 1 | Generación de `studio/assets/AppIcon.icns`, soporte en `branding.py` y `packaging/macos/Info.plist` (`com.edefrutos.boardcomposer`) | 🟢 Hecho |
| 2026-11-13 | Fase 2 | `QAction.MenuRole` macOS, soporte `sys._MEIPASS`, fallback `.revs/` en App Sandbox y entitlements MAS | 🟢 Hecho |
| 2026-11-13 | Fase 3 | `packaging/macos/BoardComposer.spec`, `packaging/macos/build_mas.sh` y build `dist/BoardComposer.app` (104 MB `arm64`) | 🟢 Hecho |
| 2026-11-13 | Fase 4 | Incrustación de `BoardComposer.provisionprofile`, firma profunda MAS y generación de `dist/BoardComposer-0.4.4.pkg` (43 MB) | 🟢 Hecho |
| 2026-11-13 | Fase 5 | Subida con Transporter y procesamiento de la compilación `0.4.4` (`44`–`46`) en TestFlight OK | 🟢 Hecho |
| 2026-11-13 | Fase 5 | Ficha completada, capturas 16:10 subidas y estado cambiado a **Lista para revisión** (Apple ID `6834470521`, SKU `BC-MACOS-001`) | 🟢 Hecho |
| 2026-11-16 | Fase 5 | Respuesta enviada en App Store Connect al cuestionario de App Review (Guidelines 4.3 / 4.2.6, Submission ID `878b3b3b-9b09-46e8-843f-1c60268f74a1`); esperando respuesta de Apple | 🟢 Enviada |
| 2026-11-23 | Fase 5 | Seguimiento: sin cambio de política — **no reenviar**; estado vivo solo en Resolution Center / App Store Connect (Apple ID `6834470521`, build 46). Agente sin sesión ASC → verificación manual pendiente | 🟡 Esperando Apple |
| 2026-11-26 | Fase 5 | Sin respuesta de Apple (10 días). Preparada `1.0.0` (build `47`): idioma inicial según macOS (inglés fuera de sistemas en español), nombre unificado **BoardComposer Studio** en ES/EN, notas al revisor en inglés. Recordatorio en Resolution Center (sección 7). **No reenviar** hasta respuesta de Apple o apelación | 🟡 Esperando Apple |
| 2026-11-26 | Fase 5 | *Seller name* confirmado: **Eugenio de Frutos Sanchez**. Copyright `Info.plist` y `organizationName` alineados con él (antes «EDF Developer»). TablaTeca rechazada con la misma 4.3/4.2.6 → patrón a nivel de cuenta | 🟡 Esperando Apple |
| 2026-11-26 | Fase 5 | Recordatorio enviado en Resolution Center (versión corta: solo corrección de ~45.000 líneas; **sin** párrafo de contexto de cuenta ni nota «EDF Developer» de la sección 7, reservados por si Apple pregunta). Build `1.0.0` (`47`) sin firmar generada y verificada manualmente (UI en inglés). TablaTeca respondida y de nuevo en revisión. Si silencio hacia ~2026-12-03 → Contact Us / ping Resolution Center (**no** ARB solo por silencio; ver §8) | 🟡 Esperando Apple |
| 2026-11-30 | Fase 5 | Checklist + borradores §8: silencio ≠ App Review Board; ARB solo tras rechazo formal. Confirmado manual: **último mensaje nuestro 2026-11-26** (follow-up corto; sin párrafo cuenta / «EDF Developer»); **Apple sin respuesta**. Pausa contacto hasta **2026-12-03** → entonces Contact Us / §8.2. **No** reenviar build; **no** ARB por silencio | 🟡 Esperando Apple (revisar 2026-12-03) |
| 2026-12-31 | Fase 5 | Estado leído en App Store Connect: **Pendiente de revisión** desde el **2026-12-01 11:35**. El Historial muestra «Rechazado» por Apple el 2026-11-16 y reenvío desde nuestra cuenta el 2026-12-01, con la misma submission (`878b3b3b-…`) y la misma build **46**. Sin mensajes de Apple desde el 2026-11-16. Borrador §8.2 actualizado, **sin enviar** | 🟡 En cola de revisión |
| 2026-12-31 | Fase 5 | Consulta de estado (§8.2) **enviada a Apple**. Sin cambios en el envío ni en la build (**46**). A la espera de respuesta | 🟡 En cola de revisión |
| 2026-12-31 | Fase 5 | **Respuesta de Developer Support**: caso escalado y **revisión exprés concedida** como excepción única. No piden información ni acciones. Si hay rechazo, el reenvío vuelve solo a la cola exprés. Sin plazo ni decisión sobre 4.3/4.2.6 | 🟡 En cola de revisión (exprés) |

---

## 8. Seguimiento de la revisión (silencio vs rechazo)

> Apple: *do not resubmit*; contestar en Resolution Center.  
> ARB ([docs](https://developer.apple.com/help/app-review/after-submitting-for-review/appeal-to-the-app-review-board/)): **una** apelación por app rechazada/retirada. **No** usar ARB para pedir estado ni para peticiones de más información.  
> Agente sin sesión ASC → verificación **manual**.

### 8.1 Estado vivo (2026-12-31)

Leído en App Store Connect (Revisión de apps + Historial):

- Submission `878b3b3b-9b09-46e8-843f-1c60268f74a1`, versión `0.4.4`, build **46**: **Pendiente de revisión** desde el 2026-12-01 11:35.
- Historial: 2026-11-13 enviada → 2026-11-16 **Rechazado** (Apple) → 2026-12-01 reenviada desde nuestra cuenta, sin binario nuevo.
- Hilo: 3 mensajes (Apple 2026-11-16; nuestros 2026-11-16 y 2026-11-26). App Review no ha escrito en el hilo desde entonces.
- Developer Support contestó por correo a la consulta de §8.2: caso escalado y **revisión exprés concedida** como excepción única. No es una aprobación: no da plazo ni se pronuncia sobre 4.3/4.2.6. El número de caso está en el correo (este repositorio es público).

Pasos:

1. [x] Preguntar el estado a Apple con el texto de §8.2 — enviado el 2026-12-31; contestado (revisión exprés).
2. [ ] **No** cancelar el envío. App Store Connect exige retirar la versión de la revisión para mandar otra compilación, así que la build `1.0.0` (`47`) sigue en reserva.
3. [ ] **Si Apple escribe** → responder en el hilo. Material reservado de §7 (contexto cuenta / «EDF Developer») solo si preguntan.
4. [ ] **Si Apple vuelve a rechazar** → leer el motivo y elegir: corregir y reenviar (vuelve solo a la cola exprés, sin pedirla otra vez) o **una** apelación ARB (§8.3). **No** usar ARB mientras esté pendiente de revisión.

### 8.2 Consulta de estado (Contact Us o Resolution Center) — inglés

> **Enviada a Apple el 2026-12-31 y contestada** (§8.1). No repetir: Apple no pide nada más por ahora.

```text
Hello App Review Team,

I am writing to ask about the status of BoardComposer for macOS (Apple ID 6834470521, version 0.4.4, build 46, Submission ID 878b3b3b-9b09-46e8-843f-1c60268f74a1). It has been "Waiting for Review" since December 1, 2026.

On November 16 the app was rejected under Guidelines 4.3 and 4.2.6, and I answered all nine of your questions in App Store Connect the same day. On November 26 I sent a short follow-up with one correction (codebase size). On December 1 I returned the same submission to the review queue, with the same build (46). I have not received any message from App Review since November 16.

Could you please confirm that the submission is still progressing through the queue, and let me know whether you need anything further from me? I can provide a screen recording, sample .bcproj files, or more detail on the solvers and exporters.

Thank you for your time.

Best regards,
Eugenio de Frutos Sanchez
```

### 8.3 Borrador App Review Board — **solo si hay un nuevo rechazo**

Enviar vía [Submit an appeal to App Review](https://developer.apple.com/contact/app-store/?topic=appeal). Una apelación. No mezclar petición de status.

```text
App: BoardComposer (Apple ID 6834470521)
Version / build under review: 0.4.4 / 46
Submission ID: 878b3b3b-9b09-46e8-843f-1c60268f74a1
Guidelines cited: 4.3(a), 4.3(b), 4.2.6

I disagree with the rejection. I already replied in App Store Connect on 2026-11-16 answering all nine App Review questions in full, and followed up on 2026-11-26. On 2026-12-01 I returned the same submission to the review queue with the same build (46).

How the app meets each cited requirement:

4.3(a) — Not multiple Bundle IDs of the same app.
BoardComposer has a single Bundle ID (com.edefrutos.boardcomposer). It is not a reskin or localized clone of another app on my account. Other apps on the account (TablaTeca, mail/task utilities, etc.) use different stacks and domains; none share solvers, .bcproj, or cutting-stock workflow.

4.3(b) — Distinct from widely available commodity apps.
This is a specialized offline 2D cutting-stock CAD/CAM tool for sheet materials: multi-panel MaxRects/Skyline/Beam Search, kerf and grain constraints, multi-candidate ranking with local explanations, interactive canvas (drag/swap/freeze/repack), remnant promotion into project stock, and native DXF/SVG/PDF/CSV workshop exports. It is not a generic calculator, template, or low-effort utility in the categories named under 4.3(b).

4.2.6 — Not a thin wrapper / template / incomplete product.
The product is a full native macOS App Sandbox app (~45,000 lines of original application code plus a comparable automated test suite), with its own project format, revision ring, material catalog, and CAD/workshop exporters. UI language follows the preferred macOS language on first launch; publisher identity matches the App Store Connect seller name (Eugenio de Frutos Sanchez).

I am available for a call (CET / Spanish or English) and can provide a screen recording or sample .bcproj files if helpful.

Best regards,
Eugenio de Frutos Sanchez
```

---

## 6. Respuesta oficial a App Review (Guidelines 4.3 & 4.2.6 — ≤ 4000 caracteres)

> **Importante (instrucción expresa de Apple):** *"If you believe the app already meets the requirements of guidelines 4.3(a), 4.3(b) and 4.2.6, **do not resubmit the app**. Instead, reply to this message and answer all of the following questions in full."*  
> Responde directamente en el hilo de **App Store Connect → App Review (Resolution Center)** copiando y pegando el siguiente texto en inglés (**3927 / 4000 caracteres**):

```text
Hello App Review Team,

Thank you for reviewing BoardComposer (ID: 6834470521, v0.4.4). It is a 100% original 2D cutting-stock ("nesting") CAD/CAM app written from scratch by me (Eugenio de Frutos Sanchez). Answers to all 9 questions:

1. What the app does & primary problem solved:
BoardComposer solves the 2D rectangular cutting-stock problem for sheet materials (wood, MDF, melamine, plywood, acrylic). Manual layout wastes 15-30% of material and causes saw kerf and wood grain errors.
Our custom geometry engine implements:
- Multi-panel MaxRects, Skyline, and Beam Search solvers evaluating multiple board/panel orderings.
- Workshop constraints: saw kerf (`kerf_mm`), per-piece grain lock (no 90° rotation), material/thickness matching across stock panels, and partial-solution diagnostics.
- Interactive 2D CAD canvas: drag/reassign pieces across panels, swap pieces, suggest free gaps, freeze placements to re-pack omitted pieces, and promote usable offcuts into project `remnant` stock.
- Multi-candidate comparator & local explanation engine: ranks candidates by utilization, bounding box, cut regularity, waste, and grain score, explaining trade-offs locally.
- Native CAD/workshop outputs: layered R12 DXF for CNC/CAD, scaled SVG/PDF plans with saw sequence numbers, CSV/PDF cut lists, and PDF material/labor quotes.

2. Intended users & target audience:
- Cabinetmakers, carpenters, and woodworking shops using panel saws, table saws, or CNC routers.
- Glaziers, acrylic, and sheet-metal shops cutting flat stock.
- DIY woodworkers and luthiers on macOS needing an offline tool for cut plans and PDF quotes.

3. Market gap addressed:
- Human-in-the-loop comparison vs. black-box output: Traditional calculators output one rigid layout. BoardComposer ranks multiple candidates, shows visual diffs, explains trade-offs locally, and allows post-solve manual dragging/swapping on the canvas with real-time collision/kerf checks, Undo/Redo, and Timeline replay.
- Offcut lifecycle (remnant reuse): Computes usable rectangular offcuts with exact dimensions/aspect ratios and promotes them into reusable `remnant` stock boards inside `.bcproj`.
- Offline macOS CAD workflow: Runs 100% offline in the macOS App Sandbox, exports layered CAD DXF, and keeps a local revision ring (`.revs/`) with a built-in diff viewer.

4. Beta testing conducted & feedback applied:
We ran 50 UAT waves and macOS TestFlight testing (builds 44-46). Feedback applied to build 46:
- Window width overflow: In build 45, status-bar labels forced min width to 2699 px; in build 46 we set `QSizePolicy.Policy.Ignored` on `QStatusBar` so it resizes smoothly to 937x475 pt (1440x900).
- Native macOS menu & shortcuts: Applied `QAction.MenuRole` (`About`, `Settings…`, `Quit`) and native `Cmd`/`Opt`/`Shift` symbols.
- Fixed system-theme button padding and `Info.plist` version display (`0.4.4`) in builds 45-46.
- Added UAT workshop features: grain lock, saw kerf, freeze/repack omitted pieces, and labor in PDF quotes.

5. Standalone product or suite?
Standalone product. Its CAD/CAM 2D cutting-stock domain is unrelated to any other app on my account.

6. Could it be an IAP or feature in another app on my account?
No. Specialized CAD/CAM tool with its own `.bcproj` format, 2D solvers, canvas, and DXF/SVG/PDF exporters, sharing no domain or workflow with my other apps.

7. Shared code, frameworks, or assets with other apps on my account?
No. All ~12,000+ lines of code, UI widgets, icons, and 1,670+ tests were written exclusively for BoardComposer (Python 3.13 + PySide6/Qt6).

8. Shared codebase, SDK, or content library with any third-party app?
No. Uses only standard Python and PySide6/Qt6 plus OFL fonts. All solvers, exporters, and UI are 100% original.

9. Created for a client, partner, or third party?
No. Conceived, designed, developed, and branded entirely by me as my own original product.

Best regards,
Eugenio de Frutos Sanchez
```

---

## 7. Seguimiento en Resolution Center (2026-11-26)

> Enviar en el **mismo hilo** del Resolution Center. No adjuntar build nuevo mientras Apple no conteste. Si sigue silencio ~2026-12-03 → §8.2 (Contact Us / ping). **ARB solo** tras rechazo formal (§8.3).

```text
Hello App Review Team,

I am following up on my reply of November 16 regarding BoardComposer (Apple ID 6834470521, version 0.4.4, build 46), in which I answered all nine questions about Guidelines 4.3 and 4.2.6.

As instructed, I have not resubmitted the app. I would be grateful if you could let me know whether my answers were sufficient, or whether you need any further information, such as a screen recording of the workflow, sample project files (.bcproj), or additional details about the original solver and export code.

One correction to my previous reply: the codebase is roughly 45,000 lines of original application code plus a similar amount of automated tests, all written specifically for BoardComposer. "EDF Developer" on the app icon is only my personal label, not a company or app-generation service.

For context on my account: my other apps (TablaTeca, Gestor de Correos, SystemBack, Replacer, GestorTareas, Extractor URL, S3Manager, EDF-Catálogo) are separate utilities in unrelated domains, each built on its own codebase and technology stack (Swift, Node.js, Python). None of them shares a solver, a file format, or a workflow with BoardComposer.

Thank you for your time.

Best regards,
Eugenio de Frutos Sanchez
```
