"""UI language catalog for Studio (SCR-006)."""

from __future__ import annotations

from collections.abc import Iterable

VALID_LANGUAGES = ("es", "en")
DEFAULT_LANGUAGE = "es"

_STRINGS: dict[str, dict[str, str]] = {
    "es": {
        "language.es": "Español",
        "language.en": "English",
        "units.mm": "Milímetros (mm)",
        "units.cm": "Centímetros (cm)",
        "units.in": "Pulgadas (in)",
        "prefs.title": "Preferencias",
        "prefs.intro": (
            "Estas opciones se aplican a todos los proyectos y no forman "
            "parte del fichero `.bcproj`."
        ),
        "prefs.general": "General",
        "prefs.workspace": "Workspace",
        "prefs.algorithms": "Algoritmos",
        "prefs.export": "Exportación",
        "prefs.advanced": "Avanzado / rendimiento",
        "prefs.language": "Idioma:",
        "prefs.theme": "Tema:",
        "prefs.units": "Unidades:",
        "prefs.show_grid": "Mostrar cuadrícula",
        "prefs.grid_size": "Tamaño de cuadrícula:",
        "prefs.strategy": "Estrategia:",
        "prefs.use_custom_weights": "Usar pesos personalizados",
        "prefs.weight_material": "Aprovechamiento de material:",
        "prefs.weight_placed": "Piezas colocadas:",
        "prefs.weight_compactness": "Compacidad:",
        "prefs.weight_rotation": "Penalización por rotación:",
        "prefs.export_format": "Formato por defecto:",
        "prefs.export_metrics": "Incluir métricas (JSON)",
        "prefs.export_explanation": "Incluir explicación (JSON)",
        "prefs.export_offcuts": "Incluir retales",
        "prefs.export_labels": "Etiquetas de piezas (id y medidas)",
        "prefs.export_offcut_labels": "Etiquetas de retales (medidas)",
        "prefs.export_panel_dimensions": "Cotas L×A del tablero",
        "prefs.export_plan_traceability": ("Trazabilidad (versión, algoritmo, fecha)"),
        "prefs.export_batch": "Exportar todas las candidatas del ranking",
        "prefs.export_pdf_paper": "Papel (PDF):",
        "prefs.export_pdf_orientation": "Orientación (PDF):",
        "prefs.export_pdf_scale": "Escala (PDF):",
        "prefs.export_pdf_margin": "Márgenes (PDF):",
        "prefs.export_raster_dpi": "Resolución (PNG/JPEG):",
        "prefs.export_jpeg_quality": "Calidad JPEG:",
        "prefs.quote_labor_rate": "Mano de obra (EUR/h):",
        "prefs.quote_labor_minutes": "Minutos por pieza:",
        "prefs.max_solutions": "Máx. soluciones a conservar:",
        "prefs.open_config_folder": "Abrir carpeta de configuración…",
        "prefs.edit_catalog": "Editar catálogo de materiales…",
        "prefs.share_export": "Exportar preferencias…",
        "prefs.share_import": "Importar preferencias…",
        "prefs.share_export_title": "Exportar preferencias",
        "prefs.share_import_title": "Importar preferencias",
        "prefs.share_filter": "Preferencias BoardComposer (*.json)",
        "prefs.share_export_done": "Preferencias exportadas. Sin rutas locales ni ventana.",
        "prefs.share_import_mode": (
            "¿Fusionar con las preferencias actuales?\n\n"
            "Sí = solo claves del archivo\n"
            "No = valores de taller por defecto + archivo\n"
            "Cancelar = no importar\n"
            "Las carpetas locales y la geometría de ventana no se tocan."
        ),
        "prefs.share_import_done": (
            "Preferencias importadas ({mode}). Confirma OK para guardar."
        ),
        "prefs.share_mode_merge": "fusión",
        "prefs.share_mode_replace": "reemplazo",
        "prefs.share_error": "No se pudo completar la operación:\n{error}",
        "prefs.profile_label": "Perfil de taller:",
        "prefs.profile_none": "(sin perfil)",
        "prefs.profile_save": "Guardar perfil…",
        "prefs.profile_apply": "Aplicar perfil",
        "prefs.profile_delete": "Eliminar perfil",
        "prefs.profile_save_title": "Guardar perfil",
        "prefs.profile_save_prompt": "Nombre del perfil:",
        "prefs.profile_empty_name": "El nombre del perfil no puede estar vacío.",
        "prefs.profile_delete_title": "Eliminar perfil",
        "prefs.profile_delete_confirm": "¿Eliminar el perfil «{name}»?",
        "prefs.profile_applied": (
            "Perfil «{name}» aplicado. Confirma OK para guardar."
        ),
        "tip.prefs_profile": (
            "Perfiles locales de preferencias de taller; no viajan en el JSON "
            "de otro PC ni en el .bcproj"
        ),
        "tip.open_config_folder": (
            "Abrir la carpeta de preferences.json en el explorador de archivos; "
            "la crea si no existe"
        ),
        "tip.prefs_edit_catalog": (
            "Abrir el catálogo de nombres y espesores (también Ctrl+Alt+T); "
            "archivo material_catalog.json, fuera del .bcproj"
        ),
        "tip.prefs_share_export": (
            "Guardar preferencias de taller en un JSON para otro PC; "
            "sin rutas locales ni ventana; recuerda la carpeta"
        ),
        "tip.prefs_share_import": (
            "Cargar un JSON de preferencias; fusionar o reemplazar; OK guarda; sin nube"
        ),
        "tip.template_rename": (
            "Renombrar la plantilla seleccionada; pide el nuevo nombre"
        ),
        "tip.template_delete": (
            "Eliminar la plantilla seleccionada del catálogo; pide confirmación"
        ),
        "prefs.restore_defaults": "Restaurar valores",
        "tip.restore_defaults": (
            "Restaurar todas las opciones a los valores por defecto; "
            "se aplican al aceptar (no pide confirmación)"
        ),
        "theme.system": "Sistema",
        "theme.light": "Claro",
        "theme.dark": "Oscuro",
        "strategy.balanced": "Equilibrada",
        "strategy.material": "Material primero",
        "strategy.compact": "Compacta primero",
        "strategy.exact": "Exacta (MaxRects + CP-SAT)",
        "welcome.tagline": (
            "Optimiza el corte de tableros. Crea un proyecto, abre uno reciente "
            "o importa piezas para empezar."
        ),
        "welcome.recent": "Proyectos recientes",
        "welcome.clear_recent": "Vaciar lista",
        "welcome.new": "Nuevo proyecto",
        "welcome.open": "Abrir proyecto…",
        "welcome.import": "Importar piezas (CSV/Excel)…",
        "welcome.demo": "Proyecto de ejemplo",
        "welcome.from_template": "Desde plantilla…",
        "welcome.docs": "Documentación…",
        "welcome.whats_new": "Novedades…",
        "welcome.preferences": "Preferencias…",
        "welcome.shortcuts": "Atajos…",
        "welcome.about": "Acerca de…",
        "welcome.remove_recent": "Quitar de recientes",
        "welcome.pin_recent": "Anclar",
        "welcome.unpin_recent": "Desanclar",
        "welcome.reveal_folder": "Mostrar en carpeta",
        "welcome.empty_recent": "Sin proyectos recientes",
        "menu.file": "Archivo",
        "menu.edit": "Editar",
        "menu.view": "Ver",
        "toolbar.main": "Barra principal",
        "action.toggle_toolbar": "Barra de herramientas",
        "tip.toggle_toolbar": (
            "Mostrar u ocultar la barra de herramientas (Ctrl+Shift+K); "
            "se recuerda entre sesiones"
        ),
        "tip.toggle_toolbar_show": (
            "Mostrar la barra de herramientas (Ctrl+Shift+K); "
            "se recuerda entre sesiones"
        ),
        "tip.toggle_toolbar_hide": (
            "Ocultar la barra de herramientas (Ctrl+Shift+K); "
            "se recuerda entre sesiones"
        ),
        "status.toolbar_shown": "Barra de herramientas visible",
        "status.toolbar_hidden": "Barra de herramientas oculta",
        "action.toggle_explorer": "Explorador",
        "tip.toggle_explorer": (
            "Mostrar u ocultar el Explorador (Ctrl+1); se recuerda entre sesiones"
        ),
        "tip.toggle_explorer_show": (
            "Mostrar el Explorador (Ctrl+1); se recuerda entre sesiones"
        ),
        "tip.toggle_explorer_hide": (
            "Ocultar el Explorador (Ctrl+1); se recuerda entre sesiones"
        ),
        "action.toggle_inspector": "Inspector",
        "tip.toggle_inspector": (
            "Mostrar u ocultar el Inspector (Ctrl+2); se recuerda entre sesiones"
        ),
        "tip.toggle_inspector_show": (
            "Mostrar el Inspector (Ctrl+2); se recuerda entre sesiones"
        ),
        "tip.toggle_inspector_hide": (
            "Ocultar el Inspector (Ctrl+2); se recuerda entre sesiones"
        ),
        "action.toggle_timeline": "Timeline",
        "tip.toggle_timeline": (
            "Mostrar u ocultar el Timeline (Ctrl+3); se recuerda entre sesiones"
        ),
        "tip.toggle_timeline_show": (
            "Mostrar el Timeline (Ctrl+3); se recuerda entre sesiones"
        ),
        "tip.toggle_timeline_hide": (
            "Ocultar el Timeline (Ctrl+3); se recuerda entre sesiones"
        ),
        "action.toggle_comparator": "Comparador de soluciones",
        "tip.toggle_comparator": (
            "Mostrar u ocultar el Comparador de soluciones (Ctrl+4); "
            "se recuerda entre sesiones"
        ),
        "tip.toggle_comparator_show": (
            "Mostrar el Comparador de soluciones (Ctrl+4); se recuerda entre sesiones"
        ),
        "tip.toggle_comparator_hide": (
            "Ocultar el Comparador de soluciones (Ctrl+4); se recuerda entre sesiones"
        ),
        "status.dock_shown": "{name} visible",
        "status.dock_hidden": "{name} oculto",
        "menu.project": "Proyecto",
        "menu.generate": "Generar",
        "menu.compare": "Comparar",
        "menu.export": "Exportar",
        "menu.help": "Ayuda",
        "menu.recent": "Abrir recientes",
        "action.new_project": "Nuevo proyecto",
        "action.new_demo_project": "Nuevo proyecto demo",
        "action.new_from_template": "Nuevo desde plantilla…",
        "action.save_as_template": "Guardar como plantilla…",
        "action.show_welcome": "Pantalla de inicio",
        "action.open": "Abrir…",
        "action.open_recent": "Abrir",
        "action.save": "Guardar",
        "action.save_as": "Guardar como…",
        "action.rename_project": "Renombrar proyecto…",
        "action.edit_project_metadata": "Metadatos del proyecto…",
        "action.edit_project_kerf": "Espesor de sierra…",
        "action.copy_project_kerf": "Copiar espesor de sierra",
        "action.material_catalog": "Catálogo de materiales…",
        "action.reveal_project_folder": "Abrir carpeta del proyecto",
        "action.copy_project_path": "Copiar ruta del proyecto",
        "action.diff_bcproj": "Comparar revisiones .bcproj…",
        "action.restore_local_revision": "Restaurar última revisión local…",
        "action.export_revision_backup": "Exportar backup de revisiones…",
        "action.add_board": "Añadir tablero…",
        "action.add_piece": "Añadir pieza…",
        "action.import_boards_csv": "Importar inventario de tableros (CSV/Excel)…",
        "action.import_pieces_csv": "Importar piezas (CSV/Excel)…",
        "diff_bcproj.title": "Comparar revisiones .bcproj",
        "diff_bcproj.intro": (
            "Diff estructural (meta, tableros, piezas, colocaciones). "
            "Al guardar se conserva un anillo de revisiones locales "
            "(carpeta oculta junto al .bcproj). Puedes restaurar una "
            "revisión del anillo en memoria (queda pendiente de Guardar)."
        ),
        "diff_bcproj.left": "Izquierda (antes)",
        "diff_bcproj.right": "Derecha (después)",
        "diff_bcproj.browse": "Examinar…",
        "diff_bcproj.browse_tip": "Elegir un archivo .bcproj en disco",
        "diff_bcproj.use_current": "Usar proyecto abierto como izquierda",
        "diff_bcproj.use_current_right": "Usar proyecto abierto como derecha",
        "diff_bcproj.revision": "Revisión guardada (izquierda)",
        "diff_bcproj.revision_none": "— (elegir archivo)",
        "diff_bcproj.current_project": "(proyecto abierto)",
        "diff_bcproj.compare": "Comparar",
        "diff_bcproj.compare_tip": (
            "Calcular el diff estructural entre izquierda y derecha"
        ),
        "diff_bcproj.restore": "Restaurar esta revisión…",
        "diff_bcproj.restore_tip": (
            "Cargar la revisión seleccionada en memoria (misma ruta; Guardar "
            "para escribir en disco)"
        ),
        "diff_bcproj.restore_idle": "Elige una revisión del anillo local",
        "diff_bcproj.restore_confirm_title": "Restaurar revisión local",
        "diff_bcproj.restore_confirm": (
            "¿Cargar la revisión «{name}» en el proyecto abierto?\n\n"
            "Se reemplaza el inventario en memoria. La ruta del archivo "
            "sigue siendo:\n{path}\n\n"
            "Los cambios sin guardar se pierden. Usa Guardar para escribir "
            "esta revisión en disco (el anillo conservará el archivo actual)."
        ),
        "diff_bcproj.restore_error_title": "No se pudo restaurar",
        "diff_bcproj.restore_not_in_ring": (
            "Solo se pueden restaurar snapshots del anillo local de este proyecto."
        ),
        "diff_bcproj.placeholder": "El resultado del diff aparecerá aquí.",
        "diff_bcproj.open_title": "Abrir .bcproj",
        "diff_bcproj.file_filter": "Proyectos BoardComposer (*.bcproj);;Todos (*.*)",
        "diff_bcproj.need_left": "Elige el .bcproj de la izquierda.",
        "diff_bcproj.need_right": "Elige el .bcproj de la derecha.",
        "diff_bcproj.error_title": "No se pudo comparar",
        "status.revision_restored": (
            "Revisión «{name}» cargada en memoria (pendiente de Guardar)"
        ),
        "status.revision_restore_no_file": (
            "Guarda el proyecto antes de restaurar una revisión local"
        ),
        "status.revision_restore_empty": (
            "No hay revisiones locales; guarda el proyecto al menos una vez "
            "más para crear el anillo"
        ),
        "status.revision_restore_failed": "No se pudo restaurar la revisión: {error}",
        "action.export_selected": "Exportar solución seleccionada…",
        "action.export_timeline": "Exportar historial del Timeline…",
        "action.export_cut_list": "Exportar lista de corte…",
        "action.export_quote": "Exportar presupuesto…",
        "action.exit": "Salir",
        "action.undo": "Deshacer",
        "action.redo": "Rehacer",
        "action.rotate_piece": "Rotar 90°",
        "action.swap_pieces": "Intercambiar piezas",
        "action.suggest_gap": "Sugerir hueco",
        "action.rename_selection": "Renombrar…",
        "action.edit_selection": "Editar…",
        "action.copy_selection_id": "Copiar ID",
        "action.copy_piece_size": "Copiar medidas",
        "action.copy_board_size": "Copiar medidas del tablero",
        "action.copy_board_thickness": "Copiar espesor del tablero",
        "action.copy_board_material": "Copiar material del tablero",
        "action.copy_board_utilization": "Copiar aprovechamiento del tablero",
        "action.copy_board_free_material": "Copiar material libre del tablero",
        "action.copy_placed_pieces": "Copiar piezas colocadas",
        "action.copy_omitted_pieces": "Copiar piezas omitidas",
        "action.copy_physical_boards": "Copiar tableros físicos",
        "action.copy_selection_count": "Copiar selección",
        "action.copy_zoom": "Copiar zoom",
        "action.copy_offcuts": "Copiar retales",
        "action.copy_solution_index": "Copiar índice de la solución",
        "action.copy_solution_waste": "Copiar huecos internos",
        "action.copy_solution_strategy": "Copiar estrategia",
        "action.copy_solution_pieces": "Copiar piezas de la solución",
        "action.copy_solution_omitted": "Copiar omitidas de la solución",
        "action.copy_solution_panels": "Copiar tableros de la solución",
        "action.copy_solution_score": "Copiar puntuación de la solución",
        "action.copy_solution_board_waste": "Copiar tablero libre de la solución",
        "action.copy_solution_length": "Copiar largo total de la solución",
        "action.copy_solution_width": "Copiar ancho total de la solución",
        "action.copy_solution_used_area": "Copiar área usada de la solución",
        "action.copy_solution_offcut_area": "Copiar área de retales de la solución",
        "action.copy_solution_bounding_area": ("Copiar área envolvente de la solución"),
        "action.copy_solution_waste_area": (
            "Copiar área de huecos internos de la solución"
        ),
        "action.copy_solution_board_waste_area": (
            "Copiar área de tablero libre de la solución"
        ),
        "action.copy_solution_panel_area": (
            "Copiar área de tableros consumidos de la solución"
        ),
        "action.copy_solution_board_utilization": (
            "Copiar aprovechamiento de tableros de la solución"
        ),
        "action.copy_solution_rotated": ("Copiar piezas rotadas de la solución"),
        "action.copy_solution_unrotated": ("Copiar piezas sin rotar de la solución"),
        "action.copy_solution_rotated_ratio": (
            "Copiar porcentaje de piezas rotadas de la solución"
        ),
        "action.copy_solution_unrotated_ratio": (
            "Copiar porcentaje de piezas sin rotar de la solución"
        ),
        "action.copy_solution_bounding_utilization": (
            "Copiar aprovechamiento envolvente de la solución"
        ),
        "action.copy_solution_offcut_ratio": (
            "Copiar porcentaje de retales de la solución"
        ),
        "action.copy_solution_waste_score": (
            "Copiar puntuación de desperdicio de la solución"
        ),
        "action.copy_solution_material_usage_score": (
            "Copiar puntuación de uso de material de la solución"
        ),
        "action.copy_solution_cuts_score": (
            "Copiar puntuación de cortes de la solución"
        ),
        "action.copy_solution_regularity_score": (
            "Copiar puntuación de regularidad de la solución"
        ),
        "action.copy_solution_grain_score": (
            "Copiar puntuación de veta de la solución"
        ),
        "action.copy_solution_complete": "Copiar completitud de la solución",
        "action.copy_solution_largest_offcut": (
            "Copiar área del mayor retal de la solución"
        ),
        "action.copy_solution_smallest_offcut": (
            "Copiar área del menor retal de la solución"
        ),
        "action.copy_solution_largest_offcut_size": (
            "Copiar dimensiones del mayor retal de la solución"
        ),
        "action.copy_solution_smallest_offcut_size": (
            "Copiar dimensiones del menor retal de la solución"
        ),
        "action.copy_solution_mean_offcut": (
            "Copiar área media de retales de la solución"
        ),
        "action.copy_solution_median_offcut": (
            "Copiar área mediana de retales de la solución"
        ),
        "action.copy_solution_median_offcut_size": (
            "Copiar dimensiones del retal de área mediana"
        ),
        "action.copy_solution_mean_offcut_size": (
            "Copiar dimensiones del retal de área media"
        ),
        "action.copy_solution_offcut_area_span": (
            "Copiar amplitud de áreas de retales de la solución"
        ),
        "action.copy_solution_largest_offcut_share": (
            "Copiar cuota del mayor retal de la solución"
        ),
        "action.copy_solution_smallest_offcut_share": (
            "Copiar cuota del menor retal de la solución"
        ),
        "action.copy_solution_largest_offcut_aspect": (
            "Copiar relación de forma del mayor retal de la solución"
        ),
        "action.copy_solution_smallest_offcut_aspect": (
            "Copiar relación de forma del menor retal de la solución"
        ),
        "action.copy_solution_median_offcut_aspect": (
            "Copiar relación de forma del retal de área mediana de la solución"
        ),
        "action.copy_solution_mean_offcut_aspect": (
            "Copiar relación de forma del retal de área media de la solución"
        ),
        "action.copy_solution_offcut_aspect_span": (
            "Copiar amplitud de relaciones de forma de retales de la solución"
        ),
        "action.copy_solution_offcut_aspect_average": (
            "Copiar relación de forma media de retales de la solución"
        ),
        "action.copy_solution_offcut_aspect_median": (
            "Copiar mediana de relaciones de forma de retales de la solución"
        ),
        "action.copy_solution_offcut_aspect_stddev": (
            "Copiar desviación típica de relaciones de forma de retales de la solución"
        ),
        "action.copy_solution_offcut_aspect_geomean": (
            "Copiar media geométrica de relaciones de forma de retales de la solución"
        ),
        "action.copy_solution_offcut_aspect_max": (
            "Copiar relación de forma máxima de retales de la solución"
        ),
        "action.copy_inspector": "Copiar Inspector",
        "action.duplicate_piece": "Duplicar",
        "action.delete_piece": "Eliminar",
        "action.select_all_pieces": "Seleccionar todas las piezas",
        "action.deselect_pieces": "Deseleccionar piezas",
        "action.invert_selection": "Invertir selección",
        "action.preferences": "Preferencias…",
        "action.fit_board": "Ajustar al tablero",
        "action.fit_selection": "Ajustar a la selección",
        "action.zoom_in": "Acercar",
        "action.zoom_out": "Alejar",
        "action.zoom_100": "Zoom al 100%",
        "action.toggle_grid": "Mostrar cuadrícula",
        "action.reset_window_layout": "Restablecer disposición de ventana",
        "action.solve_layout": "Calcular layout",
        "action.repack_omitted": "Re-empaquetar omitidas",
        "action.promote_offcuts": "Añadir retales al inventario",
        "action.previous_solution": "Solución anterior",
        "action.next_solution": "Solución siguiente",
        "action.apply_layout": "Aplicar layout calculado",
        "action.no_recent": "Sin archivos recientes",
        "action.clear_recent": "Vaciar lista de recientes",
        "action.whats_new": "Novedades…",
        "dialog.clear_recent_title": "Vaciar recientes",
        "dialog.clear_recent_body": (
            "¿Vaciar la lista de proyectos recientes?\n"
            "Los archivos del disco no se eliminan."
        ),
        "status.recent_cleared": "Lista de recientes vaciada",
        "status.recent_removed": "Quitado de recientes: {path}",
        "status.recent_pinned": "Anclado en recientes: {path}",
        "status.recent_unpinned": "Desanclado de recientes: {path}",
        "action.explain_solution": "Explicar candidata…",
        "action.shortcuts": "Atajos de teclado…",
        "action.open_docs": "Documentación…",
        "action.about": "Acerca de BoardComposer…",
        "tip.new_project": (
            "Crear un proyecto vacío (Ctrl+N); pide nombre/unidades y "
            "confirmación si hay cambios sin guardar; si cambias las unidades, "
            "se recuerdan entre sesiones"
        ),
        "tip.new_demo_project": (
            "Abrir el proyecto de ejemplo con tableros, piezas y colocaciones "
            "(Ctrl+Shift+D); pide confirmación si hay cambios sin guardar; "
            "si Máx. soluciones es 1, lo restaura (se recuerda entre sesiones)"
        ),
        "tip.new_from_template": (
            "Elegir una plantilla guardada y crear un proyecto "
            "(Ctrl+Shift+N); pide confirmación si hay cambios sin guardar; "
            "si hay colocaciones, pregunta si restaurarlas"
        ),
        "tip.save_as_template": (
            "Guardar el proyecto actual como plantilla (Ctrl+Shift+M); "
            "pide nombre y, si hay, si incluir colocaciones"
        ),
        "tip.show_welcome": (
            "Volver a la pantalla de inicio sin cerrar el proyecto (Ctrl+Shift+H)"
        ),
        "status.already_on_welcome": "Ya estás en la pantalla de inicio",
        "tip.open": (
            "Abrir un proyecto .bcproj (Ctrl+O); recuerda la última carpeta; "
            "pide confirmación si hay cambios sin guardar"
        ),
        "tip.save": (
            "Guardar el proyecto actual (Ctrl+S); si aún no tiene archivo, "
            "pide ruta (como Guardar como) y recuerda la última carpeta; "
            "si ya existe, deja revisión en el anillo"
        ),
        "tip.save_as": (
            "Guardar el proyecto con otro nombre o ruta (Ctrl+Shift+S); "
            "pasa a ser el archivo actual; si existe, deja revisión en el anillo; "
            "recuerda la última carpeta"
        ),
        "tip.rename_project": (
            "Cambiar el nombre del proyecto (Ctrl+Shift+F2); pide el nuevo nombre"
        ),
        "tip.edit_project_metadata": (
            "Editar cliente, referencia y notas del proyecto (Ctrl+Alt+M); "
            "se guardan en el .bcproj; se puede deshacer"
        ),
        "tip.edit_project_kerf": (
            "Espesor de sierra del proyecto (Ctrl+Alt+K); "
            "se guarda en el .bcproj; al calcular deja hueco entre piezas; "
            "se puede deshacer"
        ),
        "tip.copy_project_kerf": (
            "Copiar el espesor de sierra del proyecto (Ctrl+Alt+Shift+K); "
            "unidades de Preferencias; no abre el diálogo"
        ),
        "tip.material_catalog": (
            "Editar nombres, espesores y medidas L×A reutilizables entre "
            "proyectos (Ctrl+Alt+T); se guarda en ~/.boardcomposer, no en "
            "el .bcproj; se puede exportar/importar JSON"
        ),
        "tip.prefs_default_kerf": (
            "Kerf por defecto de proyectos nuevos; "
            "los ya abiertos siguen el valor del .bcproj"
        ),
        "tip.prefs_quote_labor": (
            "Tarifa y minutos por pieza colocada para el presupuesto PDF "
            "(Ctrl+Alt+Q); 0 omite la mano de obra; no va en el .bcproj"
        ),
        "tip.reveal_project_folder": (
            "Abrir la carpeta del archivo .bcproj en el explorador de archivos "
            "(Ctrl+Shift+R)"
        ),
        "tip.copy_project_path": (
            "Copiar la ruta del archivo .bcproj al portapapeles (Ctrl+Alt+Shift+C)"
        ),
        "tip.status_project_path": (
            "{path}\nClic para abrir la carpeta en el explorador de archivos "
            "(Ctrl+Shift+R). Ctrl+Alt+Shift+C copia la ruta"
        ),
        "tip.status_project_path_dirty": (
            "{path}\nCambios sin guardar. Clic para abrir la carpeta "
            "en el explorador de archivos (Ctrl+Shift+R)"
        ),
        "tip.status_project_unsaved": (
            "Guarda el proyecto (Ctrl+S) para abrir su carpeta "
            "en el explorador de archivos"
        ),
        "tip.diff_bcproj": (
            "Comparar dos revisiones .bcproj o el proyecto abierto vs un archivo "
            "(Ctrl+Shift+Y); abre el diálogo; puede restaurar una revisión del anillo; "
            "recuerda la última carpeta"
        ),
        "tip.restore_local_revision": (
            "Cargar la última revisión del anillo local en memoria "
            "(Ctrl+Alt+Y); pide confirmación; los cambios sin guardar se pierden · "
            "Guardar para escribir en disco"
        ),
        "tip.export_revision_backup": (
            "Copia el .bcproj y el anillo .revs/ a una carpeta de backup "
            "(Ctrl+Alt+B); ofrece abrir esa carpeta; "
            "recuerda la última carpeta"
        ),
        "status.revision_backup_no_file": (
            "Guarda el proyecto en disco para exportar un backup de revisiones"
        ),
        "status.revision_backup_done": "Backup de revisiones exportado: {path}",
        "status.revision_backup_failed": "No se pudo exportar el backup: {error}",
        "dialog.export_revision_backup": "Carpeta de backup de revisiones",
        "tip.add_board": (
            "Añadir un tablero al inventario (Ctrl+Shift+B); "
            "abre el diálogo de ID y dimensiones; "
            "si no hay proyecto, crea uno vacío; "
            "la cantidad es stock de paneles, no varios IDs"
        ),
        "tip.add_piece": (
            "Añadir una pieza al proyecto (Ctrl+Shift+P); "
            "abre el diálogo de ID, dimensiones y cantidad; "
            "si no hay proyecto, crea uno vacío; "
            "si hay tableros, la coloca en el primero; "
            "si la cantidad es mayor que 1, crea varias con IDs únicos"
        ),
        "tip.import_boards_csv": (
            "Importar inventario de tableros desde CSV o Excel (Ctrl+Shift+T); "
            "recuerda la última carpeta; si Excel tiene varias hojas, pide cuál; "
            "abre mapeo de columnas y vista previa; "
            "ofrece guardar el mapeo como plantilla; "
            "si hay una plantilla de mapeo aplicable, la aplica; "
            "si no hay proyecto, crea uno vacío"
        ),
        "tip.import_pieces_csv": (
            "Importar piezas desde CSV o Excel (Ctrl+Shift+O); "
            "recuerda la última carpeta; si Excel tiene varias hojas, pide cuál; "
            "abre mapeo de columnas y vista previa; "
            "ofrece guardar el mapeo como plantilla; "
            "si hay una plantilla de mapeo aplicable, la aplica; "
            "si no hay proyecto, crea uno vacío; "
            "si hay tableros, las coloca en el primero; "
            "si la cantidad es mayor que 1, crea varias con IDs únicos"
        ),
        "tip.export_selected": (
            "Exportar la solución del Comparador (Ctrl+Shift+E); "
            "abre opciones de formato y vista previa "
            "(SVG/PNG/JPEG/PDF/DXF/JSON/CSV); "
            "ofrece abrir el archivo; "
            "recuerda la última carpeta; las opciones se recuerdan entre sesiones"
        ),
        "tip.export_selected_outdated": (
            "Soluciones desactualizadas: al exportar (Ctrl+Shift+E) "
            "pide confirmar recalcular / exportar de todos modos / cancelar"
        ),
        "tip.export_timeline": (
            "Exportar el historial del Timeline (Ctrl+Shift+L): "
            "JSON o CSV según los filtros actuales; "
            "ofrece abrir el archivo; "
            "recuerda la última carpeta; el formato JSON o CSV "
            "se recuerda entre sesiones"
        ),
        "tip.export_cut_list": (
            "Exportar lista de corte de la solución del Comparador "
            "(Ctrl+Alt+C); CSV o PDF de piezas, tableros y secuencia "
            "de sierra por panel; el PDF incluye pie de versión; "
            "ofrece abrir el archivo; "
            "recuerda la última carpeta; el formato CSV o PDF "
            "se recuerda entre sesiones"
        ),
        "tip.export_cut_list_outdated": (
            "Soluciones desactualizadas: al exportar la lista de corte "
            "(Ctrl+Alt+C) pide confirmar recalcular / exportar de todos "
            "modos / cancelar"
        ),
        "tip.export_quote": (
            "Exportar presupuesto de material de la solución del Comparador "
            "(Ctrl+Alt+Q); PDF con tableros físicos × EUR/m2 del catálogo "
            "y mano de obra de Preferencias; pie de versión; ofrece abrir "
            "el archivo; recuerda la última carpeta"
        ),
        "tip.export_quote_outdated": (
            "Soluciones desactualizadas: al exportar el presupuesto "
            "(Ctrl+Alt+Q) pide confirmar recalcular / exportar de todos "
            "modos / cancelar"
        ),
        "tip.exit": (
            "Cerrar BoardComposer Studio (Ctrl+Q); "
            "pide confirmación si hay cambios sin guardar"
        ),
        "tip.undo": (
            "Deshacer la última edición de piezas, tableros o colocaciones (Ctrl+Z)"
        ),
        "tip.redo": (
            "Rehacer la última edición deshecha de piezas, tableros o colocaciones "
            "(Ctrl+Shift+Z)"
        ),
        "tip.rotate_piece": (
            "Rotar 90° la pieza seleccionada en el lienzo (R); "
            "debe estar colocada en un tablero; "
            "no aplica si la veta está fija"
        ),
        "tip.piece_grain": (
            "Si se desmarca, la veta queda fija: el cálculo y Rotar (R) "
            "no giran la pieza; se guarda en el .bcproj"
        ),
        "tip.swap_pieces": (
            "Intercambiar las posiciones de dos piezas colocadas (Ctrl+Alt+X); "
            "si no caben o el material no coincide, no cambia nada; "
            "se puede deshacer"
        ),
        "tip.suggest_gap": (
            "Colocar la pieza seleccionada en un hueco libre (Ctrl+Alt+G); "
            "pieza colocada: mismo panel; sin colocar: tablero enfocado; "
            "un drop inválido también ajusta al hueco más cercano; "
            "se puede deshacer"
        ),
        "tip.rename_selection": (
            "Renombrar la pieza, el tablero o el proyecto seleccionado (F2); "
            "pide el nuevo nombre o ID"
        ),
        "tip.edit_selection": (
            "Editar la pieza o el tablero seleccionado (Return); "
            "abre el diálogo de ID y dimensiones"
        ),
        "tip.copy_selection_id": (
            "Copiar al portapapeles el ID de la pieza o tablero (Ctrl+Shift+C): "
            "Explorador, selección única o tablero enfocado"
        ),
        "tip.copy_piece_size": (
            "Copiar largo × ancho de la pieza seleccionada "
            "(Ctrl+Alt+Shift+D); unidades de Preferencias"
        ),
        "tip.copy_board_size": (
            "Copiar largo × ancho de una hoja del tablero "
            "(Ctrl+Alt+Shift+B); unidades de Preferencias; sin multiplicar la cantidad"
        ),
        "tip.copy_board_thickness": (
            "Copiar el espesor del tablero de la barra "
            "(Ctrl+Alt+Shift+T); el enfocado, o el único tipo; "
            "unidades de Preferencias; no abre el diálogo"
        ),
        "tip.copy_board_material": (
            "Copiar el material del tablero de la barra "
            "(Ctrl+Alt+Shift+M); el enfocado, o el único tipo; "
            "deshabilitado si la etiqueta está oculta; no abre el diálogo"
        ),
        "tip.copy_board_utilization": (
            "Copiar el aprovechamiento del tablero de la barra "
            "(Ctrl+Alt+Shift+U); solo el enfocado; el porcentaje, "
            "sin el prefijo; deshabilitado si la etiqueta está oculta; "
            "no selecciona el tablero"
        ),
        "tip.copy_board_free_material": (
            "Copiar el material libre del tablero de la barra "
            "(Ctrl+Alt+Shift+F); solo el enfocado; el porcentaje, "
            "sin el prefijo; deshabilitado si la etiqueta está oculta; "
            "no selecciona el tablero"
        ),
        "tip.copy_placed_pieces": (
            "Copiar las piezas colocadas de la barra (Ctrl+Alt+Shift+P); "
            "colocadas/total, como el rótulo; no encuadra"
        ),
        "tip.copy_omitted_pieces": (
            "Copiar las piezas omitidas de la barra (Ctrl+Alt+Shift+O); "
            "el número, sin el prefijo; deshabilitado si la etiqueta está oculta; "
            "no las selecciona"
        ),
        "tip.copy_physical_boards": (
            "Copiar los tableros físicos de la barra (Ctrl+Alt+Shift+N); "
            "el número, sin el prefijo; deshabilitado si la etiqueta está oculta; "
            "no encuadra"
        ),
        "tip.copy_selection_count": (
            "Copiar la selección de la barra (Ctrl+Alt+Shift+S); "
            "el número, sin el prefijo; deshabilitado si la etiqueta está oculta; "
            "no encuadra"
        ),
        "tip.copy_zoom": (
            "Copiar el zoom de la barra (Ctrl+Alt+Shift+Z); "
            "el mismo texto del rótulo; no vuelve al 100%"
        ),
        "tip.copy_offcuts": (
            "Copiar los retales de la barra (Ctrl+Alt+Shift+R); "
            "el número, sin el prefijo; deshabilitado si la etiqueta está oculta; "
            "no promociona"
        ),
        "tip.copy_solution_index": (
            "Copiar el índice de la solución de la barra (Ctrl+Alt+Shift+L); "
            "el índice, sin sol.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_waste": (
            "Copiar los huecos internos de la barra (Ctrl+Alt+Shift+G); "
            "el porcentaje, sin hueco; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_strategy": (
            "Copiar la estrategia de la barra (Ctrl+Alt+Shift+Y); "
            "el nombre, sin est.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_pieces": (
            "Copiar las piezas de la solución (Ctrl+Alt+Shift+J); "
            "el número, sin pza; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_omitted": (
            "Copiar las omitidas de la solución (Ctrl+Alt+Shift+Q); "
            "el número, sin fuera; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_panels": (
            "Copiar los tableros de la solución (Ctrl+Alt+Shift+W); "
            "el número, sin pan.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_score": (
            "Copiar la puntuación de la solución (Ctrl+Alt+Shift+V); "
            "el valor, sin pts.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_board_waste": (
            "Copiar el tablero libre de la solución (Ctrl+Alt+Shift+E); "
            "el porcentaje, sin sbr.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_length": (
            "Copiar el largo total de la solución (Ctrl+Alt+Shift+H); "
            "el largo con unidad, sin lrg.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_width": (
            "Copiar el ancho total de la solución (Ctrl+Alt+Shift+X); "
            "el ancho con unidad, sin anc.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_used_area": (
            "Copiar el área usada de la solución (Ctrl+Alt+Shift+A); "
            "el área con unidad, sin ár.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_offcut_area": (
            "Copiar el área de retales de la solución (Ctrl+Alt+Shift+I); "
            "el área con unidad, sin retár.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_bounding_area": (
            "Copiar el área envolvente de la solución (Ctrl+Alt+Shift+1); "
            "el área con unidad, sin env.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_waste_area": (
            "Copiar el área de huecos internos de la solución (Ctrl+Alt+Shift+2); "
            "el área con unidad, sin hueár.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_board_waste_area": (
            "Copiar el área de tablero libre de la solución (Ctrl+Alt+Shift+3); "
            "el área con unidad, sin sbrár.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_panel_area": (
            "Copiar el área de tableros consumidos de la solución (Ctrl+Alt+Shift+4); "
            "el área con unidad, sin panár.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_board_utilization": (
            "Copiar el aprovechamiento de tableros de la solución (Ctrl+Alt+Shift+5); "
            "el porcentaje, sin aprv.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_rotated": (
            "Copiar las piezas rotadas de la solución (Ctrl+Alt+Shift+6); "
            "el número, sin rot.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_unrotated": (
            "Copiar las piezas sin rotar de la solución (Ctrl+Alt+Shift+7); "
            "el número, sin nrot.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_rotated_ratio": (
            "Copiar el porcentaje de piezas rotadas de la solución (Ctrl+Alt+Shift+8); "
            "el porcentaje, sin rot%; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_solution_unrotated_ratio": (
            "Copiar el porcentaje de piezas sin rotar de la solución "
            "(Ctrl+Alt+Shift+9); el porcentaje, sin nrot%; deshabilitado si la "
            "etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_bounding_utilization": (
            "Copiar el aprovechamiento envolvente de la solución "
            "(Ctrl+Alt+Shift+0); el porcentaje, sin env%; deshabilitado si la "
            "etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_offcut_ratio": (
            "Copiar el porcentaje de retales de la solución "
            "(Ctrl+Alt+Shift+F1); el porcentaje, sin ret%; deshabilitado si la "
            "etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_waste_score": (
            "Copiar la puntuación de desperdicio de la solución "
            "(Ctrl+Alt+Shift+F2); el valor, sin ptsh.; deshabilitado si la "
            "etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_material_usage_score": (
            "Copiar la puntuación de uso de material de la solución "
            "(Ctrl+Alt+Shift+F3); el valor, sin ptsu.; deshabilitado si la "
            "etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_cuts_score": (
            "Copiar la puntuación de cortes de la solución "
            "(Ctrl+Alt+Shift+F4); el valor, sin ptsc.; deshabilitado si la "
            "etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_regularity_score": (
            "Copiar la puntuación de regularidad de la solución "
            "(Ctrl+Alt+Shift+F5); el valor, sin ptsr.; deshabilitado si la "
            "etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_grain_score": (
            "Copiar la puntuación de veta de la solución "
            "(Ctrl+Alt+Shift+F6); el valor, sin ptsv.; deshabilitado si la "
            "etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_complete": (
            "Copiar la completitud de la solución "
            "(Ctrl+Alt+Shift+F7); el valor, sin comp.; deshabilitado si la "
            "etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_largest_offcut": (
            "Copiar el área del mayor retal de la solución "
            "(Ctrl+Alt+Shift+F8); el área con unidad, sin maxr.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_smallest_offcut": (
            "Copiar el área del menor retal de la solución "
            "(Ctrl+Alt+Shift+F9); el área con unidad, sin minr.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_largest_offcut_size": (
            "Copiar las dimensiones del mayor retal de la solución "
            "(Ctrl+Alt+Shift+F10); el L×A con unidad, sin maxd.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_smallest_offcut_size": (
            "Copiar las dimensiones del menor retal de la solución "
            "(Ctrl+Alt+Shift+F11); el L×A con unidad, sin mind.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_mean_offcut": (
            "Copiar el área media de retales de la solución "
            "(Ctrl+Alt+Shift+F12); el área con unidad, sin medr.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_median_offcut": (
            "Copiar el área mediana de retales de la solución "
            "(Ctrl+Alt+Shift+-); el área con unidad, sin mdnr.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_median_offcut_size": (
            "Copiar las dimensiones del retal de área mediana "
            "(Ctrl+Alt+Shift+=); el L×A con unidad, sin mdnd.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_mean_offcut_size": (
            "Copiar las dimensiones del retal de área media "
            "(Ctrl+Alt+Shift+[); el L×A con unidad, sin mdds.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_offcut_area_span": (
            "Copiar la amplitud de áreas de retales de la solución "
            "(Ctrl+Alt+Shift+]); el área con unidad, sin ampr.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_largest_offcut_share": (
            "Copiar la cuota del mayor retal de la solución "
            "(Ctrl+Alt+Shift+\\); el porcentaje, sin cmay.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_smallest_offcut_share": (
            "Copiar la cuota del menor retal de la solución "
            "(Ctrl+Alt+Shift+;); el porcentaje, sin cmen.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_largest_offcut_aspect": (
            "Copiar la relación de forma del mayor retal de la solución "
            "(Ctrl+Alt+Shift+'); el valor, sin relr.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_smallest_offcut_aspect": (
            "Copiar la relación de forma del menor retal de la solución "
            "(Ctrl+Alt+Shift+`); el valor, sin relm.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_median_offcut_aspect": (
            "Copiar la relación de forma del retal de área mediana de la solución "
            "(Ctrl+Alt+Shift+,); el valor, sin reln.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_mean_offcut_aspect": (
            "Copiar la relación de forma del retal de área media de la solución "
            "(Ctrl+Alt+Shift+.); el valor, sin rela.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_offcut_aspect_span": (
            "Copiar la amplitud de relaciones de forma de retales de la solución "
            "(Ctrl+Alt+Shift+/); el valor, sin arel.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_offcut_aspect_average": (
            "Copiar la relación de forma media de retales de la solución "
            "(Ctrl+Alt+Shift+?); el valor, sin relp.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_offcut_aspect_median": (
            "Copiar la mediana de relaciones de forma de retales de la solución "
            "(Ctrl+Alt+Shift+{); el valor, sin mrel.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_offcut_aspect_stddev": (
            "Copiar la desviación típica de relaciones de forma de retales "
            "de la solución (Ctrl+Alt+Shift+}); el valor, sin drel.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_offcut_aspect_geomean": (
            "Copiar la media geométrica de relaciones de forma de retales "
            "de la solución (Ctrl+Alt+Shift+|); el valor, sin grel.; "
            "deshabilitado si la etiqueta está oculta; no avanza"
        ),
        "tip.copy_solution_offcut_aspect_max": (
            "Copiar la relación de forma máxima de retales de la solución; "
            "el valor, sin xrel.; deshabilitado si la etiqueta está oculta; "
            "no avanza"
        ),
        "tip.copy_inspector": (
            "Copiar el texto visible del Inspector (Ctrl+Alt+I); "
            "incluye métricas de la selección"
        ),
        "status.inspector_copied": "Texto del Inspector copiado",
        "status.nothing_to_copy_inspector": "El Inspector no tiene texto que copiar",
        "tip.duplicate_piece": (
            "Duplicar la pieza o el tablero seleccionado (Ctrl+D); "
            "asigna un ID único; si la pieza está colocada, la copia también; "
            "si no está colocada y hay tableros, la coloca en el primero"
        ),
        "tip.delete_piece": (
            "Eliminar la pieza o el tablero seleccionado (Backspace o Delete); "
            "pide confirmación (si es tablero, las piezas se conservan)"
        ),
        "tip.select_all_pieces": (
            "Seleccionar todas las piezas del canvas (Ctrl+A); "
            "conserva el último tablero enfocado para colocar"
        ),
        "tip.deselect_pieces": (
            "Quitar la selección de piezas del canvas (Escape); "
            "conserva el último tablero enfocado para colocar"
        ),
        "tip.invert_selection": (
            "Invertir la selección de piezas del canvas (Ctrl+Shift+I); "
            "conserva el último tablero enfocado para colocar"
        ),
        "tip.preferences": (
            "Abrir preferencias globales: idioma, tema, unidades, cuadrícula, "
            "algoritmos y exportación (Ctrl+,); se aplican al aceptar"
        ),
        "status.pieces_selected": "{n} piezas seleccionadas",
        "status.no_pieces_to_select": "No hay piezas para seleccionar",
        "status.nothing_to_deselect": "No hay piezas seleccionadas",
        "status.selection_cleared": "Selección eliminada",
        "status.nothing_to_fit_selection": (
            "Selecciona una pieza o un tablero para ajustar la vista"
        ),
        "status.nothing_to_fit_board": "No hay tableros para ajustar la vista",
        "status.nothing_to_fit_placed": (
            "No hay piezas colocadas para ajustar la vista"
        ),
        "tip.fit_board": (
            "Ajustar el zoom para ver todos los tableros (Ctrl+0); ignora la selección"
        ),
        "tip.fit_selection": (
            "Ajustar el zoom a las piezas seleccionadas o al tablero enfocado "
            "(Ctrl+Shift+0)"
        ),
        "tip.zoom_in": "Acercar el Workspace (rueda, Ctrl+=)",
        "tip.zoom_out": "Alejar el Workspace (rueda, Ctrl+-)",
        "tip.zoom_100": "Volver el zoom del Workspace al 100% (Ctrl+Alt+0)",
        "status.zoom_already_100": "El zoom ya está al 100%",
        "status.zoom_at_maximum": "Zoom al máximo",
        "status.zoom_at_minimum": "Zoom al mínimo",
        "tip.toggle_grid": (
            "Mostrar u ocultar la cuadrícula del canvas (Ctrl+G); "
            "se recuerda entre sesiones"
        ),
        "tip.toggle_grid_show": (
            "Mostrar la cuadrícula del canvas (Ctrl+G); se recuerda entre sesiones"
        ),
        "tip.toggle_grid_hide": (
            "Ocultar la cuadrícula del canvas (Ctrl+G); se recuerda entre sesiones"
        ),
        "status.grid_shown": "Cuadrícula visible",
        "status.grid_hidden": "Cuadrícula oculta",
        "tip.reset_window_layout": (
            "Volver a la disposición inicial de docks, toolbar y tamaño de ventana "
            "(Ctrl+Shift+W); guarda esa disposición"
        ),
        "status.window_layout_reset": "Disposición de ventana restablecida",
        "tip.solve_layout": (
            "Calcular soluciones de layout (Ctrl+Return); "
            "hace falta inventario de tableros y piezas; "
            "muestra progreso y se puede cancelar; "
            "sustituye las candidatas anteriores (no se puede deshacer)"
        ),
        "tip.solve_layout_outdated": (
            "Soluciones desactualizadas: recalcula ahora (Ctrl+Return); "
            "muestra progreso y se puede cancelar; "
            "sustituye las candidatas anteriores (no se puede deshacer)"
        ),
        "tip.repack_omitted": (
            "Congelar las piezas ya colocadas y re-empaquetar solo las "
            "omitidas (Ctrl+Alt+F); usa retales y tableros libres; "
            "no mueve el layout OK"
        ),
        "tip.repack_omitted_none": (
            "No hay piezas omitidas en la candidata: no hay nada que "
            "re-empaquetar (Ctrl+Alt+F)"
        ),
        "tip.repack_omitted_outdated": (
            "Soluciones desactualizadas: recalcula el layout antes de "
            "re-empaquetar omitidas (Ctrl+Alt+F)"
        ),
        "tip.promote_offcuts": (
            "Añadir retales aprovechables de la candidata al inventario "
            "(Ctrl+Alt+R); no descuenta tableros origen; se puede deshacer"
        ),
        "tip.promote_offcuts_none": (
            "La candidata no tiene retales ≥ 50 mm: nada que añadir (Ctrl+Alt+R)"
        ),
        "tip.promote_offcuts_outdated": (
            "Soluciones desactualizadas: recalcula el layout antes de "
            "añadir retales (Ctrl+Alt+R)"
        ),
        "tip.previous_solution": (
            "Seleccionar la solución anterior (Re Pág); sin aplicarla"
        ),
        "tip.previous_solution_outdated": (
            "Soluciones desactualizadas: navegas candidatas viejas (Re Pág); "
            "sin aplicarla; recalcula con el CTA del Comparador o Ctrl+Return"
        ),
        "tip.next_solution": (
            "Seleccionar la solución siguiente (Av Pág); sin aplicarla"
        ),
        "tip.next_solution_outdated": (
            "Soluciones desactualizadas: navegas candidatas viejas (Av Pág); "
            "sin aplicarla; recalcula con el CTA del Comparador o Ctrl+Return"
        ),
        "tip.apply_layout": (
            "Aplicar la solución seleccionada al proyecto (Ctrl+Shift+Return); "
            "sustituye las colocaciones actuales (no se puede deshacer)"
        ),
        "tip.apply_layout_outdated": (
            "Soluciones desactualizadas: al aplicar (Ctrl+Shift+Return) "
            "pide confirmar recalcular / aplicar de todos modos / cancelar"
        ),
        "tip.whats_new": (
            "Mostrar un resumen reciente del CHANGELOG en un diálogo "
            "(Ctrl+Shift+U); prioriza Añadido de Unreleased"
        ),
        "tip.explain_solution": (
            "Mostrar fortalezas, debilidades y notas de la candidata "
            "(Ctrl+Alt+E); explicación determinista (sin IA en red); "
            "en el diálogo puedes Copiar al portapapeles"
        ),
        "tip.explain_solution_outdated": (
            "Soluciones desactualizadas: la explicación determinista "
            "(sin IA en red) describe la candidata vieja; "
            "recalcula con el CTA del Comparador o Ctrl+Return "
            "(Ctrl+Alt+E)"
        ),
        "help.explain_solution_title": "Explicar candidata",
        "help.explain_solution_heading": (
            "Explicación determinista (sin IA en red). IDE-0007 MVP."
        ),
        "help.explain_solution_outdated_heading": (
            "Soluciones desactualizadas: esta explicación describe la "
            "candidata calculada antes de editar el proyecto. "
            "Explicación determinista (sin IA en red). IDE-0007 MVP."
        ),
        "help.explain_strengths": "Fortalezas",
        "help.explain_weaknesses": "Debilidades",
        "help.explain_notes": "Notas",
        "help.explain_empty": "Sin explicación disponible para esta candidata.",
        "help.explain_copy": "Copiar",
        "tip.explain_copy": "Copiar toda la explicación al portapapeles",
        "status.explain_copied": "Explicación copiada al portapapeles",
        "tip.shortcuts": (
            "Abrir el diálogo de atajos activos (F1); "
            "incluye filas contextuales del Timeline"
        ),
        "tip.open_docs": (
            "Abrir la guía rápida local en la app del sistema (Shift+F1); "
            "si falta, el índice de docs o el README"
        ),
        "tip.about": (
            "Abrir Acerca de con la versión de BoardComposer Studio (Ctrl+Shift+A)"
        ),
        "tip.clear_recent": (
            "Vaciar la lista de proyectos recientes (Ctrl+Shift+X); "
            "pide confirmación (no borra archivos del disco)"
        ),
        "tip.remove_recent": (
            "Quitar este proyecto de la lista (Delete o Backspace); "
            "no borra el archivo del disco"
        ),
        "tip.pin_recent": (
            "Anclar este proyecto arriba en la lista de recientes; "
            "se recuerda entre sesiones"
        ),
        "tip.unpin_recent": (
            "Quitar el anclaje de este proyecto reciente; se recuerda entre sesiones"
        ),
        "tip.reveal_recent": "Mostrar el archivo .bcproj en el explorador de archivos",
        "tip.recent_row": (
            "{path}\nClic abre; pide confirmación si hay cambios sin guardar · "
            "menú: anclar / Mostrar en carpeta / quitar"
        ),
        "tip.recent_row_pinned": (
            "{path}\nClic abre; pide confirmación si hay cambios sin guardar · "
            "menú: desanclar / Mostrar en carpeta / quitar"
        ),
        "tip.recent_menu": ("{path} — Abrir · anclar · carpeta · quitar"),
        "tip.recent_menu_pinned": (
            "{path} (anclado) — Abrir · desanclar · carpeta · quitar"
        ),
        "tip.recent_menu_open": (
            "Abrir {path}; pide confirmación si hay cambios sin guardar"
        ),
        "tip.recent_menu_pin": (
            "Anclar {path} arriba en recientes; se recuerda entre sesiones"
        ),
        "tip.recent_menu_unpin": (
            "Quitar el anclaje de {path}; se recuerda entre sesiones"
        ),
        "tip.recent_menu_reveal": "Mostrar {path} en el explorador de archivos",
        "tip.recent_menu_remove": (
            "Quitar {path} de recientes; no borra el archivo del disco"
        ),
        "help.whats_new_title": "Novedades",
        "help.whats_new_heading": "Cambios recientes ({section})",
        "help.whats_new_unavailable": "No hay notas de versión disponibles.",
        "help.whats_new_read_error": "No se pudo leer CHANGELOG.md.",
        "help.whats_new_see_changelog": (
            "Consulta CHANGELOG.md para el detalle completo de la versión."
        ),
        "help.about_title": "Acerca de",
        "help.about_version": "Versión {version}",
        "help.about_blurb": (
            "Studio para optimizar el corte de tableros. "
            "Consulta la documentación local y el CHANGELOG del repositorio."
        ),
        "help.shortcuts_title": "Atajos de teclado",
        "help.shortcuts_intro": (
            "Atajos activos en BoardComposer Studio. "
            "Los mismos valores se aplican desde el menú y el teclado. "
            "En macOS, ⌘ (Command) es el modificador principal "
            "(no la tecla Control ⌃). "
            "En el Workspace: Espacio+arrastre, botón medio o derecho para "
            "desplazar; flechas (Shift = tamaño de cuadrícula) para mover "
            "la pieza; rueda para zoom. "
            "En el Timeline (lista enfocada): Espacio play/pausa, Inicio "
            "reinicia, ← / → paso a paso; Ctrl+C copia la línea del evento."
        ),
        "help.shortcuts_col_action": "Acción",
        "help.shortcuts_col_keys": "Atajo",
        "action.timeline_replay_play": "Timeline — Play / Pausa (lista enfocada)",
        "action.timeline_replay_reset": "Timeline — Inicio replay (lista enfocada)",
        "action.timeline_replay_back": "Timeline — Paso atrás (lista enfocada)",
        "action.timeline_replay_forward": ("Timeline — Paso adelante (lista enfocada)"),
        "action.timeline_copy_line": (
            "Timeline — Copiar línea de evento (lista enfocada)"
        ),
        "help.docs_missing": "No se encontró la documentación en:\n{path}",
        "status.docs_opened": "Guía rápida abierta",
        "dock.explorer": "Explorador",
        "dock.inspector": "Inspector",
        "dock.timeline": "Timeline",
        "dock.comparator": "Comparador de soluciones",
        "timeline.placeholder": "Timeline / Consola / Eventos",
        "timeline.filter": "Filtro:",
        "timeline.filter_all": "Todos los eventos",
        "timeline.filter_algorithm": "Algoritmo:",
        "timeline.filter_algorithm_all": "Todos los algoritmos",
        "timeline.filter_period": "Periodo:",
        "timeline.filter_period_all": "Todo el historial",
        "timeline.filter_period_1m": "Último minuto",
        "timeline.filter_period_5m": "Últimos 5 min",
        "timeline.filter_period_15m": "Últimos 15 min",
        "timeline.filter_period_1h": "Última hora",
        "timeline.filter_piece_moves": "Solo movimientos",
        "timeline.filter_markers": "Solo marcadores",
        "timeline.follow_latest": "Seguir",
        "timeline.clear_filters": "Limpiar filtros",
        "timeline.count_empty": "0 eventos",
        "timeline.count_all": "{n} eventos",
        "timeline.count_filtered": "{visible} de {total} eventos",
        "timeline.detail.duration_ms": "{n} ms",
        "timeline.clear": "Vaciar",
        "timeline.clear_confirm_title": "Vaciar Timeline",
        "timeline.clear_confirm": (
            "¿Vaciar el historial del Timeline ({n} eventos)? Esta acción no se puede deshacer."
        ),
        "timeline.copy_line": "Copiar línea",
        "timeline.copy_payload": "Copiar payload JSON",
        "status.timeline_copied": "Evento del Timeline copiado al portapapeles",
        "tip.timeline_clear": (
            "Vaciar el historial del Timeline (pide confirmación; no se puede deshacer)"
        ),
        "tip.timeline_clear_filters": (
            "Quitar filtros de evento, algoritmo y periodo; se recuerda entre sesiones"
        ),
        "tip.timeline_follow": (
            "Mantener la vista en el último evento del Timeline; "
            "se recuerda entre sesiones"
        ),
        "tip.timeline_filter_piece_moves": (
            "Mostrar solo movimientos de piezas (desactivar = todos); "
            "se recuerda entre sesiones"
        ),
        "tip.timeline_filter_markers": (
            "Mostrar solo marcadores (desactivar = todos); se recuerda entre sesiones"
        ),
        "tip.timeline_filter_event": (
            "Limitar el historial a un tipo de evento concreto; "
            "se recuerda entre sesiones"
        ),
        "tip.timeline_filter_algorithm": (
            "Mostrar solo eventos de un algoritmo de cálculo; "
            "se recuerda entre sesiones"
        ),
        "tip.timeline_filter_period": (
            "Limitar el historial a un periodo reciente; se recuerda entre sesiones"
        ),
        "tip.timeline_replay_mode": (
            "Reproducir colocaciones de la solución o las fases del solver; "
            "se recuerda entre sesiones"
        ),
        "tip.timeline_replay_speed": (
            "Velocidad de la reproducción automática en el Timeline; "
            "se recuerda entre sesiones"
        ),
        "tip.timeline_list": (
            "Lista enfocada: Espacio play/pausa, Inicio, ← / → "
            "(sin aplicarla); Ctrl+C copia la línea; "
            "menú contextual = payload JSON"
        ),
        "tip.timeline_copy_line": "Copiar la línea visible del evento (Ctrl+C)",
        "tip.timeline_copy_payload": "Copiar el payload JSON del evento",
        "status.timeline_clear_filters_idle": "No hay filtros activos",
        "status.timeline_filters_cleared": "Filtros del Timeline limpiados",
        "tip.timeline_replay_reset": (
            "Inicio de la reproducción (Inicio); sin aplicarla"
        ),
        "tip.timeline_replay_back": ("Paso atrás (←); sin aplicarla"),
        "tip.timeline_replay_forward": ("Paso adelante (→); sin aplicarla"),
        "tip.timeline_replay_play": ("Play / Pausa (Espacio); sin aplicarla"),
        "status.timeline_replay_idle": (
            "Calcula un layout para reproducir la solución en el Timeline"
        ),
        "tip.timeline_mark": (
            "Añadir un marcador con nota (diálogo); opcional paso/algoritmo "
            "del replay activo"
        ),
        "timeline.export": "Exportar…",
        "timeline.mark": "Marcador…",
        "timeline.mark_dialog_title": "Añadir marcador",
        "timeline.mark_dialog_label": "Nota:",
        "timeline.detail.step": "paso {n}",
        "dialog.export_timeline": "Exportar historial del Timeline",
        "dialog.filter_timeline": "JSON (*.json);;CSV (*.csv)",
        "status.timeline_exported": "Historial del Timeline exportado: {path}",
        "status.timeline_export_empty": ("No hay eventos en el Timeline para exportar"),
        "status.timeline_clear_empty": ("No hay eventos en el Timeline para vaciar"),
        "status.timeline_export_failed": "No se pudo exportar el Timeline: {error}",
        "timeline.empty": "Sin eventos todavía. Las acciones del Studio aparecerán aquí.",
        "timeline.detail.count": "{n} ítem(s)",
        "timeline.detail.index": "#{n}",
        "timeline.event.ProjectCreated": "Proyecto creado",
        "timeline.event.ProjectModified": "Proyecto modificado",
        "timeline.event.ProjectSaved": "Proyecto guardado",
        "timeline.event.ProjectOpened": "Proyecto abierto",
        "timeline.event.CsvImported": "CSV importado",
        "timeline.event.PieceMoved": "Pieza movida",
        "timeline.event.SolutionGenerationStarted": "Cálculo iniciado",
        "timeline.event.SolutionGenerated": "Cálculo finalizado",
        "timeline.event.SolutionSelected": "Solución seleccionada",
        "timeline.event.SolutionsMarkedOutdated": "Soluciones desactualizadas",
        "timeline.event.ExportCompleted": "Exportación completada",
        "timeline.event.WorkspaceUpdated": "Workspace actualizado",
        "timeline.event.TimelineMarked": "Marcador",
        "comparator.solutions_outdated": (
            "Soluciones desactualizadas: el proyecto cambió. "
            "Vuelve a generar el layout para actualizarlas."
        ),
        "comparator.recalculate_layout": "Calcular layout",
        "inspector.solutions_outdated": (
            "⚠ Soluciones pendientes de regeneración (proyecto modificado)."
        ),
        "status.solutions_outdated": "Soluciones marcadas como desactualizadas",
        "dialog.outdated_solutions_title": "Soluciones desactualizadas",
        "dialog.outdated_solutions_apply": (
            "Las soluciones ya no coinciden con el proyecto actual. "
            "Recalcular es la opción segura; aplicar usa la candidata vieja."
        ),
        "dialog.outdated_solutions_apply_anyway": "Aplicar de todos modos",
        "dialog.outdated_solutions_export": (
            "Las soluciones ya no coinciden con el proyecto actual. "
            "Recalcular es la opción segura; exportar usa la candidata vieja."
        ),
        "dialog.outdated_solutions_export_anyway": "Exportar de todos modos",
        "timeline.replay_none": "Reproducción: sin solución",
        "timeline.replay_mode": "Modo:",
        "timeline.replay_mode_placements": "Colocaciones",
        "timeline.replay_mode_phases": "Fases del solver",
        "timeline.replay_speed": "Velocidad:",
        "timeline.replay_speed_slow": "Lenta",
        "timeline.replay_speed_normal": "Normal",
        "timeline.replay_speed_fast": "Rápida",
        "timeline.phase_none": "Sin traza de fases. Calcula un layout primero.",
        "timeline.phase_progress_idle": "Fases · 0/{total}",
        "timeline.phase_progress": "{kind} · {current}/{total}",
        "timeline.phase_progress_algo": ("{kind} · {algorithm} · {current}/{total}"),
        "timeline.phase_idle_detail": "inicio",
        "timeline.phase.generator_started": "Inicio algoritmo",
        "timeline.phase.generator_finished": "Fin algoritmo",
        "timeline.phase.placement_failures_summary": "Resumen fallos",
        "timeline.phase.placement_failed": "Fallo colocación",
        "timeline.phase.evaluation_started": "Inicio evaluación",
        "timeline.phase.evaluation_finished": "Fin evaluación",
        "timeline.phase.build_order": "Orden de construcción",
        "timeline.phase.cancelled": "Cancelado",
        "timeline.replay_progress": "Reproducción: {current}/{total} piezas",
        "timeline.replay_progress_algo": (
            "Algoritmo {algorithm} · {current}/{total} piezas"
        ),
        "timeline.replay_progress_algo_piece": (
            "Algoritmo {algorithm} · {piece} · {current}/{total}"
        ),
        "timeline.replay_algorithm_unknown": "desconocido",
        "timeline.detail.accepted": "aceptadas {n}",
        "timeline.detail.rejected": "rechazadas {n}",
        "timeline.detail.total": "total {n}",
        "timeline.detail.no_fit": "sin hueco {n}",
        "timeline.detail.incompatible": "incompatibles {n}",
        "timeline.reason.incompatible": "material/espesor incompatible",
        "timeline.reason.no_fit": "sin hueco",
        "timeline.event.AlgorithmStarted": "Algoritmo iniciado",
        "timeline.event.AlgorithmFinished": "Algoritmo finalizado",
        "timeline.event.EvaluationFinished": "Evaluación finalizada",
        "timeline.event.PlacementFailed": "Colocación fallida",
        "timeline.event.PlacementFailuresSummary": "Resumen de fallos de colocación",
        "timeline.replay_reset": "Inicio",
        "timeline.replay_back": "◀",
        "timeline.replay_forward": "▶",
        "timeline.replay_play": "Play",
        "timeline.replay_pause": "Pausa",
        "status.timeline_replay": "Reproducción {current}/{total}",
        "status.timeline_phase": "Fase {current}/{total}: {detail}",
        "status.timeline_seek": "Timeline: {detail}",
        "explorer.boards": "Tableros ({n})",
        "explorer.pieces": "Piezas ({n})",
        "explorer.solutions": "Soluciones ({n})",
        "explorer.units": "ud.",
        "explorer.solution": "Solución {n} — {pieces} piezas — {waste} huecos",
        "explorer.context.rename": "Renombrar…",
        "explorer.context.reveal_folder": "Abrir carpeta…",
        "explorer.context.copy_path": "Copiar ruta",
        "explorer.context.edit": "Editar…",
        "explorer.context.duplicate": "Duplicar",
        "explorer.context.copy_id": "Copiar ID",
        "explorer.context.copy_size": "Copiar medidas",
        "explorer.context.copy_board_size": "Copiar medidas",
        "explorer.context.delete": "Eliminar",
        "explorer.context.add_board": "Añadir tablero…",
        "explorer.context.add_piece": "Añadir pieza…",
        "explorer.context.preview_solution": "Vista previa",
        "explorer.context.place_on_board": "Colocar en tablero enfocado",
        "tip.preview_solution": (
            "Mostrar la solución en el Workspace sin aplicarla; "
            "para conservarla usa Aplicar layout (Ctrl+Shift+Return)"
        ),
        "tip.preview_solution_outdated": (
            "Soluciones desactualizadas: la vista previa muestra una candidata "
            "vieja; recalcula con el CTA del Comparador o Ctrl+Return"
        ),
        "explorer.unplaced_mark": "sin colocar",
        "explorer.remnant_mark": "retal",
        "inspector.title": "Inspector",
        "inspector.none": "Sin selección",
        "inspector.project": "Proyecto",
        "inspector.client": "Cliente",
        "inspector.reference": "Referencia",
        "inspector.notes": "Notas",
        "inspector.empty_value": "—",
        "inspector.board": "Tablero",
        "inspector.piece": "Pieza",
        "inspector.dimensions": "Dimensiones",
        "inspector.piece_area": "Área",
        "inspector.thickness": "Espesor",
        "inspector.rotation": "Rotación",
        "inspector.quantity": "Cantidad",
        "inspector.material": "Material",
        "inspector.remnant": "Retal de inventario",
        "inspector.grain": "Veta",
        "inspector.grain_free": "libre (puede rotar)",
        "inspector.grain_locked": "fija (no rotar)",
        "inspector.position": "Posición",
        "inspector.unplaced": "Sin colocar en el Workspace",
        "inspector.place_hint": (
            "Consejo: enfoca un tablero en el Explorador y usa "
            "«Colocar en tablero enfocado» (o doble clic)."
        ),
        "inspector.no_panel": "Sin tablero asignado",
        "inspector.panel_instance": "{board} · instancia {instance}/{quantity}",
        "inspector.layout_title": "Layout calculado",
        "inspector.solution": "Solución: {current} / {total}",
        "inspector.strategy": "Estrategia: {name}",
        "inspector.placed": "Piezas colocadas: {n}",
        "inspector.total_length": "Largo total: {value}",
        "inspector.total_width": "Ancho total: {value}",
        "inspector.free_material": "Material libre: {value}",
        "inspector.material_cost": "Coste material: {value}",
        "inspector.omitted": "Piezas omitidas: {value}",
        "inspector.offcuts": ("Retales aprovechables: {n} (área total {area})"),
        "inspector.section_summary": "Resumen",
        "inspector.section_areas": "Áreas",
        "inspector.section_rotation": "Rotación",
        "inspector.section_scores": "Puntuación",
        "inspector.section_offcuts": "Retales",
        "inspector.complete": "Completa: {value}",
        "inspector.panels_used": "Tableros usados: {n}",
        "inspector.total_score": "Puntuación total: {value}",
        "inspector.area_panels": "Tableros consumidos: {area}",
        "inspector.area_used": "Área usada: {area} ({value} de los tableros)",
        "inspector.area_free": "Material libre: {area} ({value} de los tableros)",
        "inspector.area_offcuts": "Área de retales: {area} ({value} de los tableros)",
        "inspector.area_bounding": "Envolvente: {area} (aprovechamiento {value})",
        "inspector.area_gaps": "Huecos internos: {area} ({value} de la envolvente)",
        "inspector.rotation_counts": (
            "Rotadas: {rotated} ({rotated_ratio}) · Sin rotar: {unrotated} "
            "({unrotated_ratio})"
        ),
        "inspector.partial_scores": (
            "Desperdicio: {waste} · Uso de material: {usage} · Cortes: {cuts} "
            "· Regularidad: {regularity} · Veta: {grain}"
        ),
        "inspector.offcut_largest": (
            "Mayor: {area} · {size} · {share} del total · relación de forma {aspect}"
        ),
        "inspector.offcut_smallest": (
            "Menor: {area} · {size} · {share} del total · relación de forma {aspect}"
        ),
        "inspector.offcut_median_area": "Área mediana: {area}",
        "inspector.offcut_median_piece": (
            "Retal central por área: {size} · relación de forma {aspect}"
        ),
        "inspector.offcut_mean_area": "Área media: {area}",
        "inspector.offcut_mean_piece": (
            "Retal más próximo a la media: {size} · relación de forma {aspect}"
        ),
        "inspector.offcut_area_span": "Amplitud de áreas: {area}",
        "inspector.offcut_aspects": (
            "Relaciones de forma: media {average} · mediana {median} · "
            "media geométrica {geomean} · desviación típica {stddev} · "
            "amplitud {span} · máxima {maximum}"
        ),
        "inspector.highlights": "Puntos clave: {items}",
        "inspector.no_solution": "Sin solución",
        "inspector.layout_cancelled": "Cálculo cancelado",
        "inspector.strategy_unknown": "desconocida",
        "inspector.boards_summary": ("Tableros: {types} tipos · {physical} físicos"),
        "inspector.pieces_summary": (
            "Piezas: {total} ({placed} colocadas, {unplaced} sin colocar)"
        ),
        "inspector.solutions_summary": "Soluciones: {n}",
        "inspector.materials": "Materiales: {items}",
        "inspector.stock_area": "Área de stock: {area}",
        "inspector.pieces_area": "Área de piezas: {area}",
        "inspector.category_boards": "Tableros",
        "inspector.category_pieces": "Piezas",
        "inspector.category_solutions": "Soluciones",
        "inspector.board_types": "Tipos: {n}",
        "inspector.board_physical": "Físicos: {n}",
        "inspector.board_remnants": "Retales de inventario: {n}",
        "inspector.pieces_total": "Total: {n}",
        "inspector.pieces_placed": "Colocadas: {n}",
        "inspector.pieces_unplaced": "Sin colocar: {n}",
        "inspector.solutions_candidates": "Candidatas: {n}",
        "inspector.solutions_selected": "Seleccionada: {current} / {total}",
        "inspector.solutions_none": "Sin candidatas calculadas",
        "inspector.board_instances_used": ("Instancias usadas: {used} / {quantity}"),
        "inspector.board_utilization": "Aprovechamiento: {value}",
        "inspector.board_no_layout": "Sin layout en este tablero",
        "inspector.board_unused": "Sin piezas en este tablero",
        "comparator.pieces": "Piezas",
        "comparator.waste": "Huecos",
        "comparator.board_free": "Tablero libre",
        "comparator.cost": "Coste",
        "comparator.length": "Largo",
        "comparator.width": "Ancho",
        "comparator.score": "Score",
        "comparator.sort_by": "Ordenar por:",
        "comparator.complete_only": "Solo soluciones completas",
        "comparator.pin_reference": "Fijar como referencia",
        "tip.pin_reference": (
            "Fija la candidata seleccionada como referencia del diff "
            "(hace falta ≥2 soluciones); se pierde al recalcular"
        ),
        "tip.pin_reference_outdated": (
            "Soluciones desactualizadas: el diff usa candidatas viejas; "
            "recalcula con el CTA del Comparador o Ctrl+Return"
        ),
        "tip.comparator_sort": (
            "Ordena las candidatas: ranking del solver, piezas, huecos, "
            "tablero libre o puntuación (solo esta sesión)"
        ),
        "tip.comparator_complete_only": (
            "Mostrar solo candidatas completas (sin piezas omitidas); "
            "desactivar = también las parciales (solo esta sesión)"
        ),
        "comparator.reference_mark": "Ref {n}",
        "comparator.reference_thumb": "#{n} · ref",
        "comparator.reference_tooltip": "Referencia fijada (solución {n})",
        "comparator.diff_title": "Diferencias vs referencia",
        "comparator.diff_placeholder": (
            "Diferencias respecto a la solución de referencia"
        ),
        "comparator.best_in": "Mejor en: {items}",
        "comparator.unplaced_suffix": " ({n} sin colocar)",
        "sort.ranking": "Orden del solver",
        "sort.pieces": "Piezas colocadas",
        "sort.waste": "Huecos internos",
        "sort.board_waste": "Tablero libre",
        "sort.cost": "Coste material",
        "sort.score": "Puntuación",
        "highlight.pieces": "Piezas colocadas",
        "highlight.waste": "Menos huecos internos",
        "highlight.score": "Mejor puntuación",
        "highlight.board_free": "Menos tablero libre",
        "highlight.cost": "Menor coste de material",
        "highlight.length": "Menor largo",
        "highlight.width": "Menor ancho",
        "diag.title": "Diagnóstico del cálculo",
        "diag.cancelled": "Cancelado por el usuario",
        "diag.generated": "Candidatas generadas: {n}",
        "diag.unique": "Candidatas únicas: {n}",
        "diag.accepted": "Aceptadas: {n}",
        "diag.rejected": "Rechazadas: {n}",
        "diag.reasons": "Motivos de rechazo:",
        "diag.missing_board": "Piezas omitidas",
        "diag.duplicate_board": "Piezas duplicadas",
        "diag.unknown_board": "Piezas desconocidas",
        "diag.overlap": "Solapes",
        "diag.exceeds_constraints": "Fuera del tablero",
        "diag.unassigned_stock_panel": "Sin tablero asignado",
        "diag.unknown_stock_panel": "Tablero desconocido",
        "diag.exceeds_stock_panel": "Fuera del tablero físico",
        "diag.panel_thickness_mismatch": "Espesor incompatible",
        "diag.panel_material_mismatch": "Material incompatible",
        "workspace.empty_title": "Empieza tu proyecto",
        "workspace.empty_blurb": (
            "Añade tableros y piezas, o impórtalos desde CSV/Excel "
            "para comenzar a componer."
        ),
        "status.ready": "BoardComposer Studio listo",
        "status.project_unsaved": "Proyecto aún no guardado",
        "status.placed_pieces": "{placed}/{total}",
        "tip.status_placed_pieces": ("Piezas colocadas: {placed} de {total}"),
        "tip.status_placed_pieces_click": (
            "Piezas colocadas: {placed} de {total}. "
            "Clic ajusta el encuadre de las colocadas"
        ),
        "status.omitted_pieces": "{n} om.",
        "tip.status_omitted_pieces": (
            "Piezas omitidas: {n}. Clic las selecciona y encuadra"
        ),
        "status.omitted_selected": (
            "Piezas omitidas seleccionadas: {n}. No están en el Workspace"
        ),
        "status.nothing_to_select_omitted": "No hay piezas omitidas que seleccionar",
        "status.physical_boards": "{n} tab.",
        "tip.status_physical_boards": (
            "Tableros físicos: {n}. Clic ajusta el encuadre de todos (Ctrl+0)"
        ),
        "status.solution": "{current}/{total} sol.",
        "tip.status_solution": (
            "Solución seleccionada: {current} de {total}. Clic pasa a la siguiente"
        ),
        "status.solution_waste": "hueco {value}",
        "tip.status_solution_waste": (
            "Huecos internos de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_strategy": "est. {name}",
        "tip.status_solution_strategy": (
            "Estrategia de la solución seleccionada: {name}. "
            "Clic selecciona la solución"
        ),
        "status.solution_pieces": "{n} pza",
        "tip.status_solution_pieces": (
            "Piezas de la solución seleccionada: {n}. Clic selecciona la solución"
        ),
        "status.solution_omitted": "fuera {n}",
        "tip.status_solution_omitted": (
            "Piezas omitidas de la solución seleccionada: {n}. "
            "Clic selecciona la solución"
        ),
        "status.solution_panels": "pan. {n}",
        "tip.status_solution_panels": (
            "Tableros usados por la solución seleccionada: {n}. "
            "Clic selecciona la solución"
        ),
        "status.solution_score": "pts. {value}",
        "tip.status_solution_score": (
            "Puntuación de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_board_waste": "sbr. {value}",
        "tip.status_solution_board_waste": (
            "Tablero libre de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_length": "lrg. {length}",
        "tip.status_solution_length": (
            "Largo total de la solución seleccionada: {length}. "
            "Clic selecciona la solución"
        ),
        "status.solution_width": "anc. {length}",
        "tip.status_solution_width": (
            "Ancho total de la solución seleccionada: {length}. "
            "Clic selecciona la solución"
        ),
        "status.solution_used_area": "ár. {area}",
        "tip.status_solution_used_area": (
            "Área usada de la solución seleccionada: {area}. "
            "Clic selecciona la solución"
        ),
        "status.solution_offcut_area": "retár. {area}",
        "tip.status_solution_offcut_area": (
            "Área de retales de la solución seleccionada: {area}. "
            "Clic selecciona la solución"
        ),
        "status.solution_bounding_area": "env. {area}",
        "tip.status_solution_bounding_area": (
            "Área envolvente de la solución seleccionada: {area}. "
            "Clic selecciona la solución"
        ),
        "status.solution_waste_area": "hueár. {area}",
        "tip.status_solution_waste_area": (
            "Área de huecos internos de la solución seleccionada: {area}. "
            "Clic selecciona la solución"
        ),
        "status.solution_board_waste_area": "sbrár. {area}",
        "tip.status_solution_board_waste_area": (
            "Área de tablero libre de la solución seleccionada: {area}. "
            "Clic selecciona la solución"
        ),
        "status.solution_panel_area": "panár. {area}",
        "tip.status_solution_panel_area": (
            "Área de tableros consumidos de la solución seleccionada: {area}. "
            "Clic selecciona la solución"
        ),
        "status.solution_board_utilization": "aprv. {value}",
        "tip.status_solution_board_utilization": (
            "Aprovechamiento de tableros de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_rotated": "rot. {n}",
        "tip.status_solution_rotated": (
            "Piezas rotadas de la solución seleccionada: {n}. "
            "Clic selecciona la solución"
        ),
        "status.solution_unrotated": "nrot. {n}",
        "tip.status_solution_unrotated": (
            "Piezas sin rotar de la solución seleccionada: {n}. "
            "Clic selecciona la solución"
        ),
        "status.solution_rotated_ratio": "rot% {value}",
        "tip.status_solution_rotated_ratio": (
            "Porcentaje de piezas rotadas de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_unrotated_ratio": "nrot% {value}",
        "tip.status_solution_unrotated_ratio": (
            "Porcentaje de piezas sin rotar de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_bounding_utilization": "env% {value}",
        "tip.status_solution_bounding_utilization": (
            "Aprovechamiento envolvente de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_offcut_ratio": "ret% {value}",
        "tip.status_solution_offcut_ratio": (
            "Porcentaje de retales de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_waste_score": "ptsh. {value}",
        "tip.status_solution_waste_score": (
            "Puntuación de desperdicio de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_material_usage_score": "ptsu. {value}",
        "tip.status_solution_material_usage_score": (
            "Puntuación de uso de material de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_cuts_score": "ptsc. {value}",
        "tip.status_solution_cuts_score": (
            "Puntuación de cortes de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_regularity_score": "ptsr. {value}",
        "tip.status_solution_regularity_score": (
            "Puntuación de regularidad de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_grain_score": "ptsv. {value}",
        "tip.status_solution_grain_score": (
            "Puntuación de veta de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_complete": "comp. {value}",
        "status.solution_complete_yes": "sí",
        "status.solution_complete_no": "no",
        "tip.status_solution_complete": (
            "Completitud de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_largest_offcut": "maxr. {area}",
        "tip.status_solution_largest_offcut": (
            "Área del mayor retal de la solución seleccionada: {area}. "
            "Clic selecciona la solución"
        ),
        "status.solution_smallest_offcut": "minr. {area}",
        "tip.status_solution_smallest_offcut": (
            "Área del menor retal de la solución seleccionada: {area}. "
            "Clic selecciona la solución"
        ),
        "status.solution_largest_offcut_size": "maxd. {size}",
        "tip.status_solution_largest_offcut_size": (
            "Dimensiones del mayor retal de la solución seleccionada: {size}. "
            "Clic selecciona la solución"
        ),
        "status.solution_smallest_offcut_size": "mind. {size}",
        "tip.status_solution_smallest_offcut_size": (
            "Dimensiones del menor retal de la solución seleccionada: {size}. "
            "Clic selecciona la solución"
        ),
        "status.solution_mean_offcut": "medr. {area}",
        "tip.status_solution_mean_offcut": (
            "Área media de los retales de la solución seleccionada: {area}. "
            "Clic selecciona la solución"
        ),
        "status.solution_median_offcut": "mdnr. {area}",
        "tip.status_solution_median_offcut": (
            "Área mediana de los retales de la solución seleccionada: {area}. "
            "Clic selecciona la solución"
        ),
        "status.solution_median_offcut_size": "mdnd. {size}",
        "tip.status_solution_median_offcut_size": (
            "Dimensiones del retal de área mediana de la solución seleccionada: {size}. "
            "Clic selecciona la solución"
        ),
        "status.solution_mean_offcut_size": "mdds. {size}",
        "tip.status_solution_mean_offcut_size": (
            "Dimensiones del retal de área media de la solución seleccionada: {size}. "
            "Clic selecciona la solución"
        ),
        "status.solution_offcut_area_span": "ampr. {area}",
        "tip.status_solution_offcut_area_span": (
            "Amplitud de áreas de retales de la solución seleccionada: {area}. "
            "Clic selecciona la solución"
        ),
        "status.solution_largest_offcut_share": "cmay. {value}",
        "tip.status_solution_largest_offcut_share": (
            "Cuota del mayor retal sobre el área total de retales "
            "de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_smallest_offcut_share": "cmen. {value}",
        "tip.status_solution_smallest_offcut_share": (
            "Cuota del menor retal sobre el área total de retales "
            "de la solución seleccionada: {value}. "
            "Clic selecciona la solución"
        ),
        "status.solution_largest_offcut_aspect": "relr. {value}",
        "tip.status_solution_largest_offcut_aspect": (
            "Relación de forma del mayor retal de la solución "
            "seleccionada: {value}. Clic selecciona la solución"
        ),
        "status.solution_smallest_offcut_aspect": "relm. {value}",
        "tip.status_solution_smallest_offcut_aspect": (
            "Relación de forma del menor retal de la solución "
            "seleccionada: {value}. Clic selecciona la solución"
        ),
        "status.solution_median_offcut_aspect": "reln. {value}",
        "tip.status_solution_median_offcut_aspect": (
            "Relación de forma del retal de área mediana de la solución "
            "seleccionada: {value}. Clic selecciona la solución"
        ),
        "status.solution_mean_offcut_aspect": "rela. {value}",
        "tip.status_solution_mean_offcut_aspect": (
            "Relación de forma del retal de área media de la solución "
            "seleccionada: {value}. Clic selecciona la solución"
        ),
        "status.solution_offcut_aspect_span": "arel. {value}",
        "tip.status_solution_offcut_aspect_span": (
            "Amplitud de relaciones de forma de retales de la solución "
            "seleccionada: {value}. Clic selecciona la solución"
        ),
        "status.solution_offcut_aspect_average": "relp. {value}",
        "tip.status_solution_offcut_aspect_average": (
            "Relación de forma media de retales de la solución "
            "seleccionada: {value}. Clic selecciona la solución"
        ),
        "status.solution_offcut_aspect_median": "mrel. {value}",
        "tip.status_solution_offcut_aspect_median": (
            "Mediana de relaciones de forma de retales de la solución "
            "seleccionada: {value}. Clic selecciona la solución"
        ),
        "status.solution_offcut_aspect_stddev": "drel. {value}",
        "tip.status_solution_offcut_aspect_stddev": (
            "Desviación típica de relaciones de forma de retales de la "
            "solución seleccionada: {value}. Clic selecciona la solución"
        ),
        "status.solution_offcut_aspect_geomean": "grel. {value}",
        "tip.status_solution_offcut_aspect_geomean": (
            "Media geométrica de relaciones de forma de retales de la "
            "solución seleccionada: {value}. Clic selecciona la solución"
        ),
        "status.solution_offcut_aspect_max": "xrel. {value}",
        "tip.status_solution_offcut_aspect_max": (
            "Relación de forma máxima de retales de la solución "
            "seleccionada: {value}. Clic selecciona la solución"
        ),
        "status.offcuts": "{n} ret.",
        "tip.status_offcuts": (
            "Retales de la solución seleccionada: {n}. Clic selecciona su tablero"
        ),
        "status.board_thickness": "esp. {length}",
        "tip.status_board_thickness": "Espesor del tablero: {length}. Clic lo edita",
        "status.board_material": "mat. {material}",
        "tip.status_board_material": (
            "Material del tablero: {material}. Clic lo edita"
        ),
        "status.board_utilization": "uso {value}",
        "tip.status_board_utilization": (
            "Aprovechamiento del tablero: {value}. Clic lo selecciona"
        ),
        "status.board_free_material": "libre {value}",
        "tip.status_board_free_material": (
            "Material libre del tablero: {value}. Complemento del aprovechamiento. "
            "Clic lo selecciona"
        ),
        "status.selection_count": "{n} sel.",
        "tip.status_selection": (
            "Piezas seleccionadas: {n}. Clic ajusta el encuadre (Ctrl+Shift+0)"
        ),
        "status.project_kerf": "kerf {length}",
        "tip.status_project_kerf": (
            "Espesor de sierra del proyecto: {length}. Clic lo edita (Ctrl+Alt+K)"
        ),
        "status.zoom_copied": "Zoom copiado: {n}",
        "status.offcuts_copied": "Retales copiados: {n}",
        "status.nothing_to_copy_offcuts": "No hay retales que copiar",
        "status.solution_copied": "Índice de solución copiado: {n}",
        "status.nothing_to_copy_solution": "No hay solución que copiar",
        "status.solution_waste_copied": "Huecos copiados: {n}",
        "status.nothing_to_copy_solution_waste": "No hay huecos internos que copiar",
        "status.solution_strategy_copied": "Estrategia copiada: {n}",
        "status.nothing_to_copy_solution_strategy": "No hay estrategia que copiar",
        "status.solution_pieces_copied": "Piezas de la solución copiadas: {n}",
        "status.nothing_to_copy_solution_pieces": (
            "No hay piezas de la solución que copiar"
        ),
        "status.solution_omitted_copied": "Omitidas de la solución copiadas: {n}",
        "status.nothing_to_copy_solution_omitted": (
            "No hay omitidas de la solución que copiar"
        ),
        "status.solution_panels_copied": "Tableros de la solución copiados: {n}",
        "status.nothing_to_copy_solution_panels": (
            "No hay tableros de la solución que copiar"
        ),
        "status.solution_score_copied": "Puntuación de la solución copiada: {value}",
        "status.nothing_to_copy_solution_score": (
            "No hay puntuación de la solución que copiar"
        ),
        "status.solution_board_waste_copied": (
            "Tablero libre de la solución copiado: {value}"
        ),
        "status.nothing_to_copy_solution_board_waste": (
            "No hay tablero libre de la solución que copiar"
        ),
        "status.solution_length_copied": (
            "Largo total de la solución copiado: {length}"
        ),
        "status.nothing_to_copy_solution_length": (
            "No hay largo total de la solución que copiar"
        ),
        "status.solution_width_copied": (
            "Ancho total de la solución copiado: {length}"
        ),
        "status.nothing_to_copy_solution_width": (
            "No hay ancho total de la solución que copiar"
        ),
        "status.solution_used_area_copied": (
            "Área usada de la solución copiada: {area}"
        ),
        "status.nothing_to_copy_solution_used_area": (
            "No hay área usada de la solución que copiar"
        ),
        "status.solution_offcut_area_copied": (
            "Área de retales de la solución copiada: {area}"
        ),
        "status.nothing_to_copy_solution_offcut_area": (
            "No hay área de retales de la solución que copiar"
        ),
        "status.solution_bounding_area_copied": (
            "Área envolvente de la solución copiada: {area}"
        ),
        "status.nothing_to_copy_solution_bounding_area": (
            "No hay área envolvente de la solución que copiar"
        ),
        "status.solution_waste_area_copied": (
            "Área de huecos internos de la solución copiada: {area}"
        ),
        "status.nothing_to_copy_solution_waste_area": (
            "No hay área de huecos internos de la solución que copiar"
        ),
        "status.solution_board_waste_area_copied": (
            "Área de tablero libre de la solución copiada: {area}"
        ),
        "status.nothing_to_copy_solution_board_waste_area": (
            "No hay área de tablero libre de la solución que copiar"
        ),
        "status.solution_panel_area_copied": (
            "Área de tableros consumidos de la solución copiada: {area}"
        ),
        "status.nothing_to_copy_solution_panel_area": (
            "No hay área de tableros consumidos de la solución que copiar"
        ),
        "status.solution_board_utilization_copied": (
            "Aprovechamiento de tableros de la solución copiado: {value}"
        ),
        "status.nothing_to_copy_solution_board_utilization": (
            "No hay aprovechamiento de tableros de la solución que copiar"
        ),
        "status.solution_rotated_copied": (
            "Piezas rotadas de la solución copiadas: {n}"
        ),
        "status.nothing_to_copy_solution_rotated": (
            "No hay piezas rotadas de la solución que copiar"
        ),
        "status.solution_unrotated_copied": (
            "Piezas sin rotar de la solución copiadas: {n}"
        ),
        "status.nothing_to_copy_solution_unrotated": (
            "No hay piezas sin rotar de la solución que copiar"
        ),
        "status.solution_rotated_ratio_copied": (
            "Porcentaje de piezas rotadas de la solución copiado: {value}"
        ),
        "status.nothing_to_copy_solution_rotated_ratio": (
            "No hay porcentaje de piezas rotadas de la solución que copiar"
        ),
        "status.solution_unrotated_ratio_copied": (
            "Porcentaje de piezas sin rotar de la solución copiado: {value}"
        ),
        "status.nothing_to_copy_solution_unrotated_ratio": (
            "No hay porcentaje de piezas sin rotar de la solución que copiar"
        ),
        "status.solution_bounding_utilization_copied": (
            "Aprovechamiento envolvente de la solución copiado: {value}"
        ),
        "status.nothing_to_copy_solution_bounding_utilization": (
            "No hay aprovechamiento envolvente de la solución que copiar"
        ),
        "status.solution_offcut_ratio_copied": (
            "Porcentaje de retales de la solución copiado: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_ratio": (
            "No hay porcentaje de retales de la solución que copiar"
        ),
        "status.solution_waste_score_copied": (
            "Puntuación de desperdicio de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_waste_score": (
            "No hay puntuación de desperdicio de la solución que copiar"
        ),
        "status.solution_material_usage_score_copied": (
            "Puntuación de uso de material de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_material_usage_score": (
            "No hay puntuación de uso de material de la solución que copiar"
        ),
        "status.solution_cuts_score_copied": (
            "Puntuación de cortes de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_cuts_score": (
            "No hay puntuación de cortes de la solución que copiar"
        ),
        "status.solution_regularity_score_copied": (
            "Puntuación de regularidad de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_regularity_score": (
            "No hay puntuación de regularidad de la solución que copiar"
        ),
        "status.solution_grain_score_copied": (
            "Puntuación de veta de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_grain_score": (
            "No hay puntuación de veta de la solución que copiar"
        ),
        "status.solution_complete_copied": (
            "Completitud de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_complete": (
            "No hay completitud de la solución que copiar"
        ),
        "status.solution_largest_offcut_copied": (
            "Área del mayor retal de la solución copiada: {area}"
        ),
        "status.nothing_to_copy_solution_largest_offcut": (
            "No hay área del mayor retal de la solución que copiar"
        ),
        "status.solution_smallest_offcut_copied": (
            "Área del menor retal de la solución copiada: {area}"
        ),
        "status.nothing_to_copy_solution_smallest_offcut": (
            "No hay área del menor retal de la solución que copiar"
        ),
        "status.solution_largest_offcut_size_copied": (
            "Dimensiones del mayor retal de la solución copiadas: {size}"
        ),
        "status.nothing_to_copy_solution_largest_offcut_size": (
            "No hay dimensiones del mayor retal de la solución que copiar"
        ),
        "status.solution_smallest_offcut_size_copied": (
            "Dimensiones del menor retal de la solución copiadas: {size}"
        ),
        "status.nothing_to_copy_solution_smallest_offcut_size": (
            "No hay dimensiones del menor retal de la solución que copiar"
        ),
        "status.solution_mean_offcut_copied": (
            "Área media de retales de la solución copiada: {area}"
        ),
        "status.nothing_to_copy_solution_mean_offcut": (
            "No hay área media de retales de la solución que copiar"
        ),
        "status.solution_median_offcut_copied": (
            "Área mediana de retales de la solución copiada: {area}"
        ),
        "status.nothing_to_copy_solution_median_offcut": (
            "No hay área mediana de retales de la solución que copiar"
        ),
        "status.solution_median_offcut_size_copied": (
            "Dimensiones del retal de área mediana copiadas: {size}"
        ),
        "status.nothing_to_copy_solution_median_offcut_size": (
            "No hay dimensiones del retal de área mediana que copiar"
        ),
        "status.solution_mean_offcut_size_copied": (
            "Dimensiones del retal de área media copiadas: {size}"
        ),
        "status.nothing_to_copy_solution_mean_offcut_size": (
            "No hay dimensiones del retal de área media que copiar"
        ),
        "status.solution_offcut_area_span_copied": (
            "Amplitud de áreas de retales de la solución copiada: {area}"
        ),
        "status.nothing_to_copy_solution_offcut_area_span": (
            "No hay amplitud de áreas de retales de la solución que copiar"
        ),
        "status.solution_largest_offcut_share_copied": (
            "Cuota del mayor retal de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_largest_offcut_share": (
            "No hay cuota del mayor retal de la solución que copiar"
        ),
        "status.solution_smallest_offcut_share_copied": (
            "Cuota del menor retal de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_smallest_offcut_share": (
            "No hay cuota del menor retal de la solución que copiar"
        ),
        "status.solution_largest_offcut_aspect_copied": (
            "Relación de forma del mayor retal de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_largest_offcut_aspect": (
            "No hay relación de forma del mayor retal de la solución que copiar"
        ),
        "status.solution_smallest_offcut_aspect_copied": (
            "Relación de forma del menor retal de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_smallest_offcut_aspect": (
            "No hay relación de forma del menor retal de la solución que copiar"
        ),
        "status.solution_median_offcut_aspect_copied": (
            "Relación de forma del retal de área mediana de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_median_offcut_aspect": (
            "No hay relación de forma del retal de área mediana de la solución que copiar"
        ),
        "status.solution_mean_offcut_aspect_copied": (
            "Relación de forma del retal de área media de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_mean_offcut_aspect": (
            "No hay relación de forma del retal de área media de la solución que copiar"
        ),
        "status.solution_offcut_aspect_span_copied": (
            "Amplitud de relaciones de forma de retales de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_aspect_span": (
            "No hay amplitud de relaciones de forma de retales de la "
            "solución que copiar"
        ),
        "status.solution_offcut_aspect_average_copied": (
            "Relación de forma media de retales de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_aspect_average": (
            "No hay relación de forma media de retales de la solución que copiar"
        ),
        "status.solution_offcut_aspect_median_copied": (
            "Mediana de relaciones de forma de retales de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_aspect_median": (
            "No hay mediana de relaciones de forma de retales de la solución que copiar"
        ),
        "status.solution_offcut_aspect_stddev_copied": (
            "Desviación típica de relaciones de forma de retales de la "
            "solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_aspect_stddev": (
            "No hay desviación típica de relaciones de forma de retales "
            "de la solución que copiar"
        ),
        "status.solution_offcut_aspect_geomean_copied": (
            "Media geométrica de relaciones de forma de retales de la "
            "solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_aspect_geomean": (
            "No hay media geométrica de relaciones de forma de retales "
            "de la solución que copiar"
        ),
        "status.solution_offcut_aspect_max_copied": (
            "Relación de forma máxima de retales de la solución copiada: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_aspect_max": (
            "No hay relación de forma máxima de retales de la solución que copiar"
        ),
        "status.zoom": "{n}%",
        "tip.zoom_status": (
            "Nivel de zoom del Workspace (rueda, Ctrl+= / Ctrl+-; "
            "Ctrl+0 ajusta a todos los tableros; ignora la selección). "
            "Clic vuelve al 100% (Ctrl+Alt+0)"
        ),
        "status.project_folder_unavailable": (
            "Guarda el proyecto para abrir su carpeta en el explorador de archivos"
        ),
        "status.project_folder_failed": "No se pudo abrir la carpeta del proyecto",
        "status.project_folder_opened": "Carpeta del proyecto abierta",
        "status.project_path_copied": "Ruta copiada",
        "status.project_path_unavailable": "Guarda el proyecto para copiar su ruta",
        "status.welcome": "Pantalla de inicio",
        "status.new_empty": "Nuevo proyecto vacío creado",
        "status.new_project_created": "Proyecto «{name}» creado",
        "project.untitled": "Proyecto sin título",
        "status.demo_created": "Proyecto demo creado — Ctrl+Return calcula varias candidatas",
        "status.demo_created_max_solutions_raised": (
            "Proyecto demo creado — Máx. soluciones era 1; restaurado a {n} "
            "para el Comparador (Ctrl+Return)"
        ),
        "status.template_saved": "Plantilla «{name}» guardada",
        "status.template_loaded": "Proyecto creado desde «{name}»",
        "status.template_empty": "No hay plantillas de proyecto guardadas",
        "status.template_missing_project": "No hay un proyecto abierto para guardar como plantilla",
        "template.pick_title": "Nuevo desde plantilla",
        "template.pick_intro": (
            "Elige una plantilla. Se creará un proyecto nuevo con sus "
            "tableros y piezas; si guarda colocaciones, podrás restaurarlas."
        ),
        "template.pick_item": "{name} — {boards} tablero(s), {pieces} pieza(s)",
        "template.pick_item_with_placements": (
            "{name} — {boards} tablero(s), {pieces} pieza(s), "
            "{placements} colocación(es)"
        ),
        "template.load_placements": "¿Restaurar también las colocaciones de la plantilla?",
        "template.rename": "Renombrar…",
        "template.rename_title": "Renombrar plantilla",
        "template.rename_prompt": "Nuevo nombre:",
        "template.rename_failed": "No se pudo renombrar a «{name}».",
        "template.delete": "Eliminar…",
        "template.delete_title": "Eliminar plantilla",
        "template.delete_confirm": "¿Eliminar la plantilla «{name}»?",
        "template.delete_failed": "No se pudo eliminar «{name}».",
        "template.save_title": "Guardar como plantilla",
        "template.save_prompt": "Nombre de la plantilla:",
        "template.save_placements": "¿Incluir también las colocaciones actuales?",
        "template.empty_name": "El nombre de la plantilla no puede estar vacío.",
        "status.board_id_exists": "Ya existe un tablero con id {id}",
        "status.board_id_empty": "El identificador del tablero no puede estar vacío",
        "status.board_added": "Tablero añadido",
        "status.boards_imported": "{n} tablero(s) importado(s)",
        "status.pieces_imported": "{n} pieza(s) importada(s)",
        "status.import_template_applied": "Mapeo aplicado desde plantilla «{name}»",
        "status.import_template_saved": "Plantilla de importación «{name}» guardada",
        "status.piece_id_empty": "El identificador de la pieza no puede estar vacío",
        "status.piece_id_exists": "Ya existe una pieza con id {id}",
        "status.pieces_added": "{n} piezas añadidas",
        "status.piece_added": "Pieza añadida",
        "status.piece_duplicated": "Pieza duplicada: {id}",
        "status.board_duplicated": "Tablero duplicado: {id}",
        "status.id_copied": "ID copiado: {id}",
        "status.swap_need_two": (
            "Selecciona exactamente dos piezas colocadas para intercambiar"
        ),
        "status.swap_need_placed": (
            "Las dos piezas deben estar colocadas en un tablero"
        ),
        "status.swap_missing_board": (
            "No se encuentra el tablero destino para intercambiar"
        ),
        "status.swap_incompatible": ("Material o espesor incompatible al intercambiar"),
        "status.swap_overflow": ("Una pieza no cabe en la posición de la otra"),
        "status.swap_overlap": ("El intercambio solaparía otra pieza o entre sí"),
        "status.swap_done": "Piezas intercambiadas",
        "status.suggest_gap_done": "Pieza {piece} colocada en el hueco sugerido",
        "status.suggest_gap_already": ("La pieza {piece} ya está en el hueco sugerido"),
        "status.suggest_gap_no_space": ("No hay hueco libre para {piece} en {board}"),
        "status.suggest_gap_snapped": ("Pieza {piece} ajustada al hueco más cercano"),
        "status.select_piece_first": "Selecciona una pieza primero",
        "status.place_piece_before_rotate": (
            "Coloca la pieza en un tablero antes de rotarla"
        ),
        "status.nothing_to_duplicate": (
            "Selecciona una pieza o un tablero para duplicar"
        ),
        "status.nothing_to_delete": ("Selecciona una pieza o un tablero para eliminar"),
        "status.cannot_rotate": "La pieza no puede rotarse en esa posición",
        "status.cannot_rotate_grain": "La veta de esta pieza está fija; no se puede rotar",
        "status.piece_rotated": "Pieza rotada 90°",
        "status.piece_placed": "Pieza {piece} colocada en {board}",
        "status.piece_already_placed": "La pieza {id} ya está colocada",
        "status.place_needs_board_focus": (
            "Selecciona un tablero en el Explorador para colocar la pieza"
        ),
        "status.place_piece_missing": "No se encuentra la pieza «{id}»",
        "status.place_board_missing": "No se encuentra el tablero «{id}»",
        "status.rename_unchanged": "El nombre no cambió",
        "status.edit_unchanged": "Sin cambios que aplicar",
        "status.place_no_space": "No cabe {piece} en {board}",
        "status.place_incompatible_thickness": (
            "Espesor incompatible: {piece} ({piece_thickness}) ≠ "
            "{board} ({board_thickness}). Edita la pieza o el tablero."
        ),
        "status.place_incompatible_material": (
            "Material incompatible: {piece} («{piece_material}») ≠ "
            "{board} («{board_material}»). Edita la pieza o el tablero."
        ),
        "status.place_incompatible_both": (
            "Material/espesor incompatibles: {piece} "
            "({piece_thickness}, «{piece_material}») ≠ {board} "
            "({board_thickness}, «{board_material}»)."
        ),
        "status.prefs_saved": "Preferencias guardadas",
        "status.nothing_to_solve": "No hay proyecto para calcular layout",
        "status.solve_needs_inventory": (
            "Añade al menos un tablero y una pieza antes de calcular layout"
        ),
        "status.solve_needs_boards": (
            "Añade al menos un tablero antes de calcular layout"
        ),
        "status.solve_needs_pieces": (
            "Añade al menos una pieza antes de calcular layout"
        ),
        "status.layout_failed": "No se pudo calcular layout",
        "status.layout_partial": "Layout parcial: {omitted} pieza(s) sin colocar de {total} soluciones",
        "status.repack_need_partial": "Calcula un layout parcial antes de re-empaquetar omitidas",
        "status.repack_no_omitted": "La candidata no tiene piezas omitidas",
        "status.repack_no_gain": (
            "Re-empaquetado: las omitidas siguen sin caber; layout OK intacto"
        ),
        "status.repack_ok": (
            "Re-empaquetado: {added} pieza(s) más; omitidas {omitted}"
        ),
        "status.promote_need_offcuts": (
            "Calcula un layout con retales antes de añadirlos al inventario"
        ),
        "status.promote_none": "La candidata no tiene retales aprovechables",
        "status.promote_already": "Esos retales ya están en el inventario",
        "status.promote_ok": (
            "Añadidos {n} retal(es) al inventario. Baja la cantidad de "
            "tableros ya cortados antes del próximo cálculo"
        ),
        "status.layout_ok": (
            "Layout calculado: {n} soluciones — Re/Av Pág · "
            "Fijar referencia · Exportar Ctrl+Shift+E"
        ),
        "status.layout_ok_single": (
            "Layout calculado: 1 única candidata (no hay más distintas; "
            "generadas {generated}, únicas {unique}). "
            "Varias candidatas: demo Ctrl+Shift+D → Calcular · Exportar Ctrl+Shift+E"
        ),
        "status.layout_truncated_by_limit": (
            "Mostrando {shown}/{accepted} soluciones (límite en Preferencias: {limit}). "
            "Re/Av Pág recorre las visibles."
        ),
        "status.layout_computing": "Calculando layout…",
        "status.layout_cancelled": "Cálculo de layout cancelado",
        "status.layout_error": "Error al calcular layout: {error}",
        "progress.layout_title": "Generar soluciones",
        "progress.layout_label": "Ejecutando algoritmos de empaquetado…",
        "progress.layout_cancel": "Cancelar",
        "status.select_solution_first": "Primero selecciona una solución",
        "status.reference_pinned": "Referencia fijada en solución #{n}",
        "status.calculate_layout_first": (
            "Primero calcula un layout (Ctrl+Return). "
            "Luego Exportar (Ctrl+Shift+E) o Aplicar (Ctrl+Shift+Return)"
        ),
        "status.solution_applied": "Solución {current}/{total} aplicada al proyecto",
        "status.no_solutions": "No hay soluciones calculadas",
        "status.no_solutions_match_filter": (
            "Ninguna candidata coincide con el filtro del Comparador "
            "(quita «solo completas» o cambia el orden)"
        ),
        "status.only_one_visible_solution": (
            "Solo hay 1 candidata visible — Re Pág / Av Pág no tienen otra a la que ir"
        ),
        "status.only_one_visible_truncated": (
            "Solo 1 visible de {accepted} aceptadas (límite Preferencias: {limit}). "
            "Sube «Máx. soluciones» para recorrer más con Re/Av Pág"
        ),
        "status.previewing_solution": "Previsualizando solución {current}/{total}. Pulsa 'Aplicar layout calculado' para conservarla.",
        "status.export_failed": "No se pudo exportar {format}: {error}",
        "status.exported": "{format} exportado: {path}",
        "status.exported_batch": "{count} soluciones ({format}) exportadas: {path}",
        "status.export_open_failed": "No se pudo abrir el archivo: {path}",
        "status.export_reveal_failed": "No se pudo abrir la carpeta de: {path}",
        "status.nothing_to_undo": "No hay acciones para deshacer",
        "status.nothing_to_redo": "No hay acciones para rehacer",
        "status.undone": "Acción deshecha",
        "status.redone": "Acción rehecha",
        "status.nothing_to_save": "No hay proyecto para guardar",
        "status.nothing_to_rename": "No hay proyecto para renombrar",
        "status.nothing_to_edit_metadata": "No hay proyecto para editar metadatos",
        "status.nothing_to_rename_selection": (
            "Selecciona una pieza, un tablero o el proyecto para renombrar"
        ),
        "status.nothing_to_edit_selection": (
            "Selecciona una pieza o un tablero para editar"
        ),
        "status.nothing_to_copy_id": (
            "Selecciona una pieza o un tablero para copiar su ID"
        ),
        "status.piece_size_copied": "Medidas copiadas: {size}",
        "status.nothing_to_copy_piece_size": (
            "Selecciona una sola pieza para copiar sus medidas"
        ),
        "status.board_size_copied": "Medidas del tablero copiadas: {size}",
        "status.nothing_to_copy_board_size": (
            "Selecciona un solo tablero para copiar sus medidas"
        ),
        "status.board_thickness_copied": "Espesor del tablero copiado: {length}",
        "status.nothing_to_copy_board_thickness": (
            "No hay un tablero para copiar su espesor"
        ),
        "status.board_material_copied": "Material del tablero copiado: {material}",
        "status.nothing_to_copy_board_material": (
            "No hay material de tablero que copiar"
        ),
        "status.board_utilization_copied": (
            "Aprovechamiento del tablero copiado: {value}"
        ),
        "status.nothing_to_copy_board_utilization": (
            "No hay aprovechamiento de tablero que copiar"
        ),
        "status.board_free_material_copied": "Material libre copiado: {value}",
        "status.nothing_to_copy_board_free_material": (
            "No hay material libre de tablero que copiar"
        ),
        "status.placed_pieces_copied": "Piezas colocadas copiadas: {value}",
        "status.omitted_pieces_copied": "Piezas omitidas copiadas: {n}",
        "status.nothing_to_copy_omitted_pieces": ("No hay piezas omitidas que copiar"),
        "status.physical_boards_copied": "Tableros físicos copiados: {n}",
        "status.nothing_to_copy_physical_boards": (
            "No hay tableros físicos que copiar"
        ),
        "status.selection_count_copied": "Selección copiada: {n}",
        "status.nothing_to_copy_selection_count": (
            "No hay piezas seleccionadas que copiar"
        ),
        "status.kerf_copied": "Espesor de sierra copiado: {length}",
        "status.nothing_to_copy_kerf": (
            "No hay proyecto para copiar el espesor de sierra"
        ),
        "status.no_recent_to_clear": "No hay proyectos recientes para vaciar",
        "status.save_failed": "No se pudo guardar: {error}",
        "status.project_renamed": "Proyecto renombrado: {name}",
        "status.piece_renamed": "Pieza renombrada: {id}",
        "status.board_renamed": "Tablero renombrado: {id}",
        "status.project_saved": "Proyecto guardado: {path}",
        "status.project_saved_with_revision": (
            "Proyecto guardado: {path} (revisión anterior: {revision})"
        ),
        "status.project_opened": "Proyecto abierto: {path}",
        "status.board_updated": "Tablero actualizado",
        "status.board_deleted": "Tablero eliminado: {id}",
        "status.piece_deleted": "Pieza eliminada: {id}",
        "status.piece_updated": "Pieza actualizada",
        "dialog.open_project": "Abrir proyecto",
        "dialog.save_project": "Guardar proyecto",
        "dialog.unsaved_title": "Cambios sin guardar",
        "dialog.unsaved_body": (
            "El proyecto «{name}» tiene cambios sin guardar.\n"
            "{location}\n\n"
            "¿Quieres guardarlos antes de continuar?"
        ),
        "dialog.unsaved_unnamed": "Sin nombre",
        "dialog.unsaved_location_file": "Archivo: {path}",
        "dialog.unsaved_location_new": "Todavía no se ha guardado en un archivo.",
        "dialog.unsaved_save": "Guardar",
        "dialog.unsaved_discard": "Descartar",
        "dialog.unsaved_cancel": "Cancelar",
        "dialog.save_failed_title": "No se pudo guardar",
        "dialog.import_boards": "Importar inventario de tableros (CSV/Excel)",
        "dialog.import_boards_short": "Importar inventario de tableros",
        "dialog.import_pieces": "Importar piezas (CSV/Excel)",
        "dialog.import_pieces_short": "Importar piezas",
        "dialog.export_selected": "Exportar solución seleccionada",
        "dialog.export_batch_folder": "Carpeta para el lote de soluciones",
        "dialog.export_cut_list": "Exportar lista de corte",
        "dialog.export_quote": "Exportar presupuesto",
        "dialog.filter_cut_list": "CSV (*.csv);;PDF (*.pdf)",
        "dialog.filter_csv_excel": "CSV / Excel (*.csv *.xlsx);;CSV (*.csv);;Excel (*.xlsx);;Todos los archivos (*)",
        "dialog.filter_bcproj": "BoardComposer Project (*.bcproj)",
        "dialog.edit_board": "Editar tablero",
        "dialog.edit_piece": "Editar pieza",
        "dialog.rename_project_title": "Renombrar proyecto",
        "dialog.project_metadata_title": "Metadatos del proyecto",
        "dialog.project_kerf_title": "Espesor de sierra",
        "form.project_kerf": "Kerf / sierra:",
        "form.project_kerf_help": (
            "Hueco mínimo entre piezas al calcular y al mover. 0 = sin hueco."
        ),
        "status.project_kerf_saved": "Espesor de sierra actualizado",
        "status.project_kerf_unchanged": "Espesor de sierra sin cambios",
        "status.nothing_to_edit_kerf": "No hay proyecto para editar el espesor de sierra",
        "prefs.default_kerf": "Kerf de proyectos nuevos:",
        "prefs.default_material": "Material de tableros y piezas nuevos:",
        "tip.prefs_default_material": (
            "Material inicial al añadir un tablero o una pieza. "
            "No se guarda en el .bcproj."
        ),
        "inspector.kerf": "Espesor de sierra",
        "form.project_client": "Cliente:",
        "form.project_reference": "Referencia:",
        "form.project_notes": "Notas:",
        "form.project_notes_placeholder": "Pedido, acabado, restricciones…",
        "status.project_metadata_saved": "Metadatos del proyecto actualizados",
        "status.project_metadata_unchanged": "Metadatos sin cambios",
        "dialog.rename_piece_title": "Renombrar pieza",
        "dialog.rename_board_title": "Renombrar tablero",
        "dialog.delete_board_title": "Eliminar tablero",
        "dialog.delete_board_confirm": "¿Eliminar el tablero «{id}»?",
        "dialog.delete_board_confirm_placements": (
            "¿Eliminar el tablero «{id}»?\n\n"
            "Se quitarán {n} colocación(es) de ese tablero; las piezas se conservan."
        ),
        "dialog.delete_piece_title": "Eliminar pieza",
        "dialog.delete_piece_confirm": "¿Eliminar la pieza «{id}»?",
        "dialog.delete_piece_confirm_placed": (
            "¿Eliminar la pieza «{id}»?\n\n"
            "También se quitará su colocación en el Workspace."
        ),
        "export.title": "Exportar solución",
        "export.intro": "Elige el formato y el contenido. La vista previa refleja las opciones seleccionadas.",
        "export.template": "Plantilla:",
        "export.no_template": "(sin plantilla)",
        "export.save": "Guardar…",
        "export.delete": "Eliminar",
        "tip.export_save_template": (
            "Guardar la configuración actual como plantilla de exportación; "
            "pide el nombre"
        ),
        "tip.export_delete_template": (
            "Eliminar la plantilla de exportación seleccionada; pide confirmación"
        ),
        "tip.export_share_export": (
            "Exportar el catálogo de plantillas a un pack JSON; "
            "respeta el filtro de cliente actual; "
            "recuerda la última carpeta"
        ),
        "tip.export_share_import": (
            "Importar un pack de plantillas de exportación; "
            "recuerda la última carpeta; pide fusionar o reemplazar el catálogo"
        ),
        "export.format": "Formato:",
        "export.metrics": "Incluir métricas (JSON)",
        "export.explanation": "Incluir explicación (JSON)",
        "export.offcuts": "Incluir retales",
        "export.labels": "Etiquetas de piezas (id y medidas)",
        "export.offcut_labels": "Etiquetas de retales (medidas)",
        "export.panel_dimensions": "Cotas L×A del tablero",
        "export.plan_traceability": "Trazabilidad (versión, algoritmo, fecha)",
        "export.pdf_paper": "Papel (PDF):",
        "export.pdf_orientation": "Orientación (PDF):",
        "export.pdf_scale": "Escala (PDF):",
        "export.pdf_margin": "Márgenes (PDF):",
        "export.raster_dpi": "Resolución (DPI):",
        "export.jpeg_quality": "Calidad JPEG:",
        "export.paper_drawing": "Ajustar al dibujo",
        "export.paper_a4": "A4",
        "export.paper_a3": "A3",
        "export.paper_letter": "Letter",
        "export.orientation_auto": "Automática",
        "export.orientation_portrait": "Vertical",
        "export.orientation_landscape": "Apaisado",
        "export.scale_fit": "Ajustar a la página",
        "export.scale_1_1": "1:1",
        "export.scale_1_2": "1:2",
        "export.scale_1_5": "1:5",
        "export.scale_1_10": "1:10",
        "export.batch": "Exportar las {count} candidatas del ranking",
        "export.graphic": "Vista previa gráfica",
        "export.summary": "Resumen / contenido",
        "export.export_btn": "Exportar…",
        "export.save_template_title": "Guardar plantilla",
        "export.save_template_prompt": "Nombre de la plantilla:",
        "export.empty_name": "El nombre de la plantilla no puede estar vacío.",
        "export.delete_title": "Eliminar plantilla",
        "export.delete_confirm": "¿Eliminar la plantilla «{name}»?",
        "export.no_preview": "Sin vista previa",
        "export.client": "Cliente:",
        "export.client_all": "(todos los clientes)",
        "export.client_general": "(general)",
        "export.client_prompt": "Cliente (opcional):",
        "export.share_export": "Exportar pack…",
        "export.share_import": "Importar pack…",
        "export.share_export_title": "Exportar plantillas",
        "export.share_import_title": "Importar plantillas",
        "export.share_filter": "Plantillas BoardComposer (*.json)",
        "export.share_export_done": "Se exportaron {count} plantilla(s).",
        "export.share_import_mode": (
            "¿Fusionar con las plantillas existentes?\n\n"
            "Sí = fusionar (sustituye homónimas)\n"
            "No = reemplazar todo el catálogo\n"
            "Cancelar = no importar"
        ),
        "export.share_import_done": (
            "Importadas {imported} plantilla(s) ({mode}). Catálogo actual: {total}."
        ),
        "export.share_mode_merge": "fusión",
        "export.share_mode_replace": "reemplazo",
        "export.share_error": "No se pudo completar la operación:\n{error}",
        "export.done_title": "Exportación completada",
        "export.done_message": "Archivo guardado:\n{path}",
        "export.done_message_folder": "Carpeta creada:\n{path}",
        "export.open_file": "Abrir archivo",
        "export.open_folder": "Abrir carpeta",
        "export.reveal_folder": "Mostrar en carpeta",
        "import.boards_title": "Importar inventario de tableros (CSV)",
        "import.pieces_title": "Importar piezas (CSV)",
        "import.file_error_header": "No se pudo procesar el archivo:",
        "import.file_failed": "El archivo no se pudo importar.",
        "import.boards_summary": "{valid} tablero(s) válido(s), {invalid} fila(s) con errores.",
        "import.pieces_summary": "{pieces} pieza(s) válida(s) en {rows} fila(s); {invalid} fila(s) con errores.",
        "import.col.row": "Fila",
        "import.col.id": "Id",
        "import.col.base_id": "Id base",
        "import.col.quantity": "Cantidad",
        "import.col.generated_ids": "Ids generados",
        "import.col.length": "Largo",
        "import.col.width": "Ancho",
        "import.col.thickness": "Espesor",
        "import.col.material": "Material",
        "import.col.status": "Estado",
        "import.mapping_title": "Asignar columnas",
        "import.mapping_intro": (
            "No se reconocieron columnas obligatorias ({fields}). "
            "Asigna cada campo a una columna del archivo:"
        ),
        "import.mapping_none": "(ninguna)",
        "import.mapping_incomplete": (
            "Siguen faltando columnas obligatorias: {fields}"
        ),
        "import.mapping_template": "Plantilla:",
        "import.mapping_delete": "Eliminar…",
        "tip.import_mapping_delete": (
            "Eliminar la plantilla de mapeo seleccionada; pide confirmación"
        ),
        "import.mapping_delete_title": "Eliminar plantilla de importación",
        "import.mapping_delete_confirm": "¿Eliminar la plantilla «{name}»?",
        "import.mapping_save_title": "Guardar plantilla de importación",
        "import.mapping_save_prompt": (
            "¿Guardar este mapeo de columnas como plantilla reutilizable?"
        ),
        "import.mapping_save_name": "Nombre de la plantilla:",
        "import.mapping.field.board_id": "Id tablero",
        "import.mapping.field.piece_id": "Id pieza",
        "import.mapping.field.length_mm": "Largo",
        "import.mapping.field.width_mm": "Ancho",
        "import.mapping.field.thickness_mm": "Espesor",
        "import.mapping.field.quantity": "Cantidad",
        "import.mapping.field.material": "Material",
        "import.sheet_title": "Seleccionar hoja",
        "import.sheet_label": "Hoja del libro Excel:",
        "form.new_project": "Nuevo proyecto",
        "form.project_name": "Nombre del proyecto:",
        "form.project_name_placeholder": "Ej. Cocina Nordik",
        "dialog.project_name_required": "El nombre del proyecto no puede estar vacío.",
        "form.new_board": "Nuevo tablero",
        "form.new_piece": "Nueva pieza",
        "form.id": "Identificador:",
        "form.length": "Largo ({unit}):",
        "form.width": "Ancho ({unit}):",
        "form.board_size": "Medida de tablero:",
        "form.size_custom": "Libre",
        "form.thickness": "Espesor ({unit}):",
        "form.quantity": "Cantidad:",
        "form.material": "Material:",
        "form.allow_rotation": "Permitir rotación:",
        "catalog.title": "Catálogo de materiales",
        "catalog.intro": (
            "Estos nombres, espesores, medidas L×A y precios €/m² se "
            "reutilizan en todos los proyectos. No forman parte del fichero "
            "`.bcproj`."
        ),
        "catalog.name": "Nombre:",
        "catalog.thicknesses": "Espesores (mm):",
        "catalog.thickness_hint": "16, 19, 22",
        "catalog.sizes": "Medidas de tablero (mm):",
        "catalog.sizes_hint": "2800x2070, 2440x1220",
        "catalog.price": "Precio (€/m²):",
        "catalog.price_suffix": " €/m²",
        "catalog.add": "Añadir",
        "catalog.update": "Actualizar",
        "catalog.remove": "Quitar",
        "catalog.restore": "Restaurar valores de fábrica",
        "catalog.share_export": "Exportar…",
        "catalog.share_import": "Importar…",
        "catalog.share_export_title": "Exportar catálogo",
        "catalog.share_import_title": "Importar catálogo",
        "catalog.share_filter": "Catálogo BoardComposer (*.json)",
        "catalog.share_export_done": "Se exportaron {count} material(es).",
        "catalog.share_import_mode": (
            "¿Fusionar con el catálogo existente?\n\n"
            "Sí = fusionar (sustituye homónimos)\n"
            "No = reemplazar todo el catálogo\n"
            "Cancelar = no importar"
        ),
        "catalog.share_import_done": (
            "Importados {imported} material(es) ({mode}). Catálogo actual: {total}."
        ),
        "catalog.share_mode_merge": "fusión",
        "catalog.share_mode_replace": "reemplazo",
        "catalog.share_error": "No se pudo completar la operación:\n{error}",
        "tip.catalog_material": ("Elige un material del catálogo o escribe uno nuevo"),
        "tip.catalog_thickness": "Espesores típicos: {thicknesses} mm",
        "tip.catalog_thickness_custom": "Espesor libre (no está en el catálogo)",
        "tip.catalog_size": "Medidas típicas: {sizes} mm",
        "tip.catalog_size_custom": "Medida libre (no está en el catálogo)",
        "tip.catalog_sizes_edit": (
            "Medidas típicas L×A en mm; vacío = sin sugerencia al añadir tablero"
        ),
        "tip.catalog_price": (
            "Precio del tablero por metro cuadrado; 0 = sin coste estimado"
        ),
        "tip.catalog_share_export": (
            "Guardar el catálogo en un JSON para otro PC; recuerda la carpeta"
        ),
        "tip.catalog_share_import": (
            "Cargar un JSON de catálogo; fusionar o reemplazar; sin nube"
        ),
        "cost.none": "—",
        "cost.amount": "{value} €",
        "cost.partial_mark": "*",
        "diff.title": "Diferencias",
        "diff.identical": "Solución #{candidate} es idéntica a la referencia #{reference}.",
        "diff.header": "Diferencias de #{candidate} respecto a la referencia #{reference}",
        "diff.sync_header": (
            "Reproducción sincronizada · paso {step}/{total} "
            "(#{candidate} vs ref. #{reference})"
        ),
        "diff.sync_empty": "Sin piezas reveladas todavía. Pulsa ▶ o Play.",
        "diff.sync_same_solution": (
            "La referencia es la solución en reproducción "
            "({revealed}/{total} piezas visibles)."
        ),
        "diff.sync_matched": (
            "Hasta el paso {step}, candidato y referencia coinciden "
            "en las piezas reveladas."
        ),
        "diff.metrics": "Métricas",
        "diff.placements": "Colocaciones",
        "diff.none": "Sin diferencias relevantes en métricas ni colocaciones.",
        "diff.better_here": "  ↑ mejor aquí",
        "diff.better_reference": "  ↑ mejor en referencia",
        "diff.need_two": (
            "Se necesitan ≥2 soluciones para el diff. "
            "Prueba demo Ctrl+Shift+D → Calcular layout."
        ),
        "diff.select_solution": "Selecciona una solución en el Comparador.",
        "diff.metric.pieces": "Piezas colocadas",
        "diff.metric.omitted": "Piezas omitidas",
        "diff.metric.waste": "Huecos internos",
        "diff.metric.board_free": "Material libre",
        "diff.metric.length": "Largo total",
        "diff.metric.width": "Ancho total",
        "diff.metric.panels": "Paneles usados",
        "diff.metric.offcuts": "Retales",
        "diff.metric.score": "Puntuación",
        "diff.metric.cost": "Coste material (€)",
        "diff.metric.completeness": "Completitud",
        "diff.complete": "completa",
        "diff.partial": "parcial",
        "diff.no_panel": "sin panel",
        "diff.panel": "panel {stock}.{instance}",
        "diff.rotated": " rotada",
        "diff.only_reference": "solo en referencia ({placement})",
        "diff.only_candidate": "solo aquí ({placement})",
    },
    "en": {
        "language.es": "Spanish",
        "language.en": "English",
        "units.mm": "Millimetres (mm)",
        "units.cm": "Centimetres (cm)",
        "units.in": "Inches (in)",
        "prefs.title": "Preferences",
        "prefs.intro": (
            "These options apply to all projects and are not part of "
            "the `.bcproj` file."
        ),
        "prefs.general": "General",
        "prefs.workspace": "Workspace",
        "prefs.algorithms": "Algorithms",
        "prefs.export": "Export",
        "prefs.advanced": "Advanced / performance",
        "prefs.language": "Language:",
        "prefs.theme": "Theme:",
        "prefs.units": "Units:",
        "prefs.show_grid": "Show grid",
        "prefs.grid_size": "Grid size:",
        "prefs.strategy": "Strategy:",
        "prefs.use_custom_weights": "Use custom weights",
        "prefs.weight_material": "Material utilization:",
        "prefs.weight_placed": "Pieces placed:",
        "prefs.weight_compactness": "Compactness:",
        "prefs.weight_rotation": "Rotation penalty:",
        "prefs.export_format": "Default format:",
        "prefs.export_metrics": "Include metrics (JSON)",
        "prefs.export_explanation": "Include explanation (JSON)",
        "prefs.export_offcuts": "Include offcuts",
        "prefs.export_labels": "Piece labels (id and size)",
        "prefs.export_offcut_labels": "Offcut labels (size)",
        "prefs.export_panel_dimensions": "Panel L×W dimensions",
        "prefs.export_plan_traceability": ("Traceability (version, algorithm, date)"),
        "prefs.export_batch": "Export every ranked candidate",
        "prefs.export_pdf_paper": "Paper (PDF):",
        "prefs.export_pdf_orientation": "Orientation (PDF):",
        "prefs.export_pdf_scale": "Scale (PDF):",
        "prefs.export_pdf_margin": "Margins (PDF):",
        "prefs.export_raster_dpi": "Resolution (PNG/JPEG):",
        "prefs.export_jpeg_quality": "JPEG quality:",
        "prefs.quote_labor_rate": "Labor (EUR/h):",
        "prefs.quote_labor_minutes": "Minutes per piece:",
        "prefs.max_solutions": "Max solutions to keep:",
        "prefs.open_config_folder": "Open settings folder…",
        "prefs.edit_catalog": "Edit material catalog…",
        "prefs.share_export": "Export preferences…",
        "prefs.share_import": "Import preferences…",
        "prefs.share_export_title": "Export preferences",
        "prefs.share_import_title": "Import preferences",
        "prefs.share_filter": "BoardComposer preferences (*.json)",
        "prefs.share_export_done": "Preferences exported. No local paths or window.",
        "prefs.share_import_mode": (
            "Merge with current preferences?\n\n"
            "Yes = only keys from the file\n"
            "No = shop defaults + file\n"
            "Cancel = do not import\n"
            "Local folders and window geometry are left untouched."
        ),
        "prefs.share_import_done": (
            "Preferences imported ({mode}). Confirm OK to save."
        ),
        "prefs.share_mode_merge": "merge",
        "prefs.share_mode_replace": "replace",
        "prefs.share_error": "Could not complete the operation:\n{error}",
        "prefs.profile_label": "Shop profile:",
        "prefs.profile_none": "(no profile)",
        "prefs.profile_save": "Save profile…",
        "prefs.profile_apply": "Apply profile",
        "prefs.profile_delete": "Delete profile",
        "prefs.profile_save_title": "Save profile",
        "prefs.profile_save_prompt": "Profile name:",
        "prefs.profile_empty_name": "The profile name cannot be empty.",
        "prefs.profile_delete_title": "Delete profile",
        "prefs.profile_delete_confirm": "Delete profile «{name}»?",
        "prefs.profile_applied": ("Profile «{name}» applied. Confirm OK to save."),
        "tip.prefs_profile": (
            "Local shop-preference profiles; they do not travel in the JSON "
            "for another PC or in the .bcproj"
        ),
        "tip.open_config_folder": (
            "Open the preferences.json folder in the file manager; "
            "creates it if missing"
        ),
        "tip.prefs_edit_catalog": (
            "Open the catalog of names and thicknesses (also Ctrl+Alt+T); "
            "material_catalog.json, outside the .bcproj"
        ),
        "tip.prefs_share_export": (
            "Save shop preferences as JSON for another PC; "
            "no local paths or window; remembers the folder"
        ),
        "tip.prefs_share_import": (
            "Load a preferences JSON; merge or replace; OK saves; no cloud"
        ),
        "tip.template_rename": ("Rename the selected template; asks for the new name"),
        "tip.template_delete": (
            "Delete the selected template from the catalog; asks for confirmation"
        ),
        "prefs.restore_defaults": "Restore defaults",
        "tip.restore_defaults": (
            "Reset all options to defaults; applied when you accept "
            "(does not ask for confirmation)"
        ),
        "theme.system": "System",
        "theme.light": "Light",
        "theme.dark": "Dark",
        "strategy.balanced": "Balanced",
        "strategy.material": "Material first",
        "strategy.compact": "Compact first",
        "strategy.exact": "Exact (MaxRects + CP-SAT)",
        "welcome.tagline": (
            "Optimise panel cutting. Create a project, open a recent one, "
            "or import pieces to get started."
        ),
        "welcome.recent": "Recent projects",
        "welcome.clear_recent": "Clear list",
        "welcome.new": "New project",
        "welcome.open": "Open project…",
        "welcome.import": "Import pieces (CSV/Excel)…",
        "welcome.demo": "Sample project",
        "welcome.from_template": "From template…",
        "welcome.docs": "Documentation…",
        "welcome.whats_new": "What’s new…",
        "welcome.preferences": "Preferences…",
        "welcome.shortcuts": "Shortcuts…",
        "welcome.about": "About…",
        "welcome.remove_recent": "Remove from recent",
        "welcome.pin_recent": "Pin",
        "welcome.unpin_recent": "Unpin",
        "welcome.reveal_folder": "Show in folder",
        "welcome.empty_recent": "No recent projects",
        "menu.file": "File",
        "menu.edit": "Edit",
        "menu.view": "View",
        "toolbar.main": "Main toolbar",
        "action.toggle_toolbar": "Toolbar",
        "tip.toggle_toolbar": (
            "Show or hide the main toolbar (Ctrl+Shift+K); remembered across sessions"
        ),
        "tip.toggle_toolbar_show": (
            "Show the main toolbar (Ctrl+Shift+K); remembered across sessions"
        ),
        "tip.toggle_toolbar_hide": (
            "Hide the main toolbar (Ctrl+Shift+K); remembered across sessions"
        ),
        "status.toolbar_shown": "Toolbar visible",
        "status.toolbar_hidden": "Toolbar hidden",
        "action.toggle_explorer": "Explorer",
        "tip.toggle_explorer": (
            "Show or hide the Explorer (Ctrl+1); remembered across sessions"
        ),
        "tip.toggle_explorer_show": (
            "Show the Explorer (Ctrl+1); remembered across sessions"
        ),
        "tip.toggle_explorer_hide": (
            "Hide the Explorer (Ctrl+1); remembered across sessions"
        ),
        "action.toggle_inspector": "Inspector",
        "tip.toggle_inspector": (
            "Show or hide the Inspector (Ctrl+2); remembered across sessions"
        ),
        "tip.toggle_inspector_show": (
            "Show the Inspector (Ctrl+2); remembered across sessions"
        ),
        "tip.toggle_inspector_hide": (
            "Hide the Inspector (Ctrl+2); remembered across sessions"
        ),
        "action.toggle_timeline": "Timeline",
        "tip.toggle_timeline": (
            "Show or hide the Timeline (Ctrl+3); remembered across sessions"
        ),
        "tip.toggle_timeline_show": (
            "Show the Timeline (Ctrl+3); remembered across sessions"
        ),
        "tip.toggle_timeline_hide": (
            "Hide the Timeline (Ctrl+3); remembered across sessions"
        ),
        "action.toggle_comparator": "Solution comparator",
        "tip.toggle_comparator": (
            "Show or hide the solution comparator (Ctrl+4); remembered across sessions"
        ),
        "tip.toggle_comparator_show": (
            "Show the solution comparator (Ctrl+4); remembered across sessions"
        ),
        "tip.toggle_comparator_hide": (
            "Hide the solution comparator (Ctrl+4); remembered across sessions"
        ),
        "status.dock_shown": "{name} visible",
        "status.dock_hidden": "{name} hidden",
        "menu.project": "Project",
        "menu.generate": "Generate",
        "menu.compare": "Compare",
        "menu.export": "Export",
        "menu.help": "Help",
        "menu.recent": "Open recent",
        "action.new_project": "New project",
        "action.new_demo_project": "New demo project",
        "action.new_from_template": "New from template…",
        "action.save_as_template": "Save as template…",
        "action.show_welcome": "Home screen",
        "action.open": "Open…",
        "action.open_recent": "Open",
        "action.save": "Save",
        "action.save_as": "Save as…",
        "action.rename_project": "Rename project…",
        "action.edit_project_metadata": "Project metadata…",
        "action.edit_project_kerf": "Saw kerf…",
        "action.copy_project_kerf": "Copy saw kerf",
        "action.material_catalog": "Material catalog…",
        "action.reveal_project_folder": "Open project folder",
        "action.copy_project_path": "Copy project path",
        "action.diff_bcproj": "Compare .bcproj revisions…",
        "action.restore_local_revision": "Restore latest local revision…",
        "action.export_revision_backup": "Export revisions backup…",
        "action.add_board": "Add board…",
        "action.add_piece": "Add piece…",
        "action.import_boards_csv": "Import board inventory (CSV/Excel)…",
        "action.import_pieces_csv": "Import pieces (CSV/Excel)…",
        "diff_bcproj.title": "Compare .bcproj revisions",
        "diff_bcproj.intro": (
            "Structural diff (meta, boards, pieces, placements). "
            "Saving keeps a local revision ring (hidden folder next to the "
            ".bcproj). You can restore a ring revision into memory (Save to "
            "write it to disk)."
        ),
        "diff_bcproj.left": "Left (before)",
        "diff_bcproj.right": "Right (after)",
        "diff_bcproj.browse": "Browse…",
        "diff_bcproj.browse_tip": "Choose a .bcproj file on disk",
        "diff_bcproj.use_current": "Use open project as left",
        "diff_bcproj.use_current_right": "Use open project as right",
        "diff_bcproj.revision": "Saved revision (left)",
        "diff_bcproj.revision_none": "— (pick a file)",
        "diff_bcproj.current_project": "(open project)",
        "diff_bcproj.compare": "Compare",
        "diff_bcproj.compare_tip": (
            "Compute the structural diff between left and right"
        ),
        "diff_bcproj.restore": "Restore this revision…",
        "diff_bcproj.restore_tip": (
            "Load the selected revision into memory (same path; Save to write to disk)"
        ),
        "diff_bcproj.restore_idle": "Pick a revision from the local ring",
        "diff_bcproj.restore_confirm_title": "Restore local revision",
        "diff_bcproj.restore_confirm": (
            "Load revision “{name}” into the open project?\n\n"
            "Inventory in memory will be replaced. The file path stays:\n"
            "{path}\n\n"
            "Unsaved changes are discarded. Use Save to write this revision "
            "to disk (the ring will keep the current file)."
        ),
        "diff_bcproj.restore_error_title": "Could not restore",
        "diff_bcproj.restore_not_in_ring": (
            "Only snapshots from this project’s local revision ring can be restored."
        ),
        "diff_bcproj.placeholder": "Diff output will appear here.",
        "diff_bcproj.open_title": "Open .bcproj",
        "diff_bcproj.file_filter": "BoardComposer projects (*.bcproj);;All (*.*)",
        "diff_bcproj.need_left": "Choose the left .bcproj.",
        "diff_bcproj.need_right": "Choose the right .bcproj.",
        "diff_bcproj.error_title": "Could not compare",
        "status.revision_restored": (
            "Revision “{name}” loaded into memory (pending Save)"
        ),
        "status.revision_restore_no_file": (
            "Save the project before restoring a local revision"
        ),
        "status.revision_restore_empty": (
            "No local revisions yet; save the project at least once more to "
            "create the ring"
        ),
        "status.revision_restore_failed": "Could not restore revision: {error}",
        "action.export_selected": "Export selected solution…",
        "action.export_timeline": "Export Timeline history…",
        "action.export_cut_list": "Export cut list…",
        "action.export_quote": "Export quote…",
        "action.exit": "Quit",
        "action.undo": "Undo",
        "action.redo": "Redo",
        "action.rotate_piece": "Rotate 90°",
        "action.swap_pieces": "Swap pieces",
        "action.suggest_gap": "Suggest gap",
        "action.rename_selection": "Rename…",
        "action.edit_selection": "Edit…",
        "action.copy_selection_id": "Copy ID",
        "action.copy_piece_size": "Copy size",
        "action.copy_board_size": "Copy board size",
        "action.copy_board_thickness": "Copy board thickness",
        "action.copy_board_material": "Copy board material",
        "action.copy_board_utilization": "Copy board utilization",
        "action.copy_board_free_material": "Copy free board material",
        "action.copy_placed_pieces": "Copy placed pieces",
        "action.copy_omitted_pieces": "Copy omitted pieces",
        "action.copy_physical_boards": "Copy physical boards",
        "action.copy_selection_count": "Copy selection count",
        "action.copy_zoom": "Copy zoom",
        "action.copy_offcuts": "Copy offcuts",
        "action.copy_solution_index": "Copy solution index",
        "action.copy_solution_waste": "Copy internal gaps",
        "action.copy_solution_strategy": "Copy strategy",
        "action.copy_solution_pieces": "Copy solution pieces",
        "action.copy_solution_omitted": "Copy solution omissions",
        "action.copy_solution_panels": "Copy solution boards",
        "action.copy_solution_score": "Copy solution score",
        "action.copy_solution_board_waste": "Copy solution unused board",
        "action.copy_solution_length": "Copy solution total length",
        "action.copy_solution_width": "Copy solution total width",
        "action.copy_solution_used_area": "Copy solution used area",
        "action.copy_solution_offcut_area": "Copy solution offcut area",
        "action.copy_solution_bounding_area": "Copy solution bounding area",
        "action.copy_solution_waste_area": "Copy solution internal gap area",
        "action.copy_solution_board_waste_area": "Copy solution unused board area",
        "action.copy_solution_panel_area": "Copy solution consumed board area",
        "action.copy_solution_board_utilization": "Copy solution board utilization",
        "action.copy_solution_rotated": "Copy solution rotated pieces",
        "action.copy_solution_unrotated": "Copy solution unrotated pieces",
        "action.copy_solution_rotated_ratio": (
            "Copy solution rotated pieces percentage"
        ),
        "action.copy_solution_unrotated_ratio": (
            "Copy solution unrotated pieces percentage"
        ),
        "action.copy_solution_bounding_utilization": (
            "Copy solution bounding utilization"
        ),
        "action.copy_solution_offcut_ratio": ("Copy solution offcut percentage"),
        "action.copy_solution_waste_score": "Copy solution waste score",
        "action.copy_solution_material_usage_score": (
            "Copy solution material usage score"
        ),
        "action.copy_solution_cuts_score": "Copy solution cuts score",
        "action.copy_solution_regularity_score": ("Copy solution regularity score"),
        "action.copy_solution_grain_score": "Copy solution grain score",
        "action.copy_solution_complete": "Copy solution completeness",
        "action.copy_solution_largest_offcut": (
            "Copy largest offcut area of the solution"
        ),
        "action.copy_solution_smallest_offcut": (
            "Copy smallest offcut area of the solution"
        ),
        "action.copy_solution_largest_offcut_size": (
            "Copy largest offcut size of the solution"
        ),
        "action.copy_solution_smallest_offcut_size": (
            "Copy smallest offcut size of the solution"
        ),
        "action.copy_solution_mean_offcut": (
            "Copy average offcut area of the solution"
        ),
        "action.copy_solution_median_offcut": (
            "Copy median offcut area of the solution"
        ),
        "action.copy_solution_median_offcut_size": (
            "Copy median-area offcut size of the solution"
        ),
        "action.copy_solution_mean_offcut_size": (
            "Copy mean-area offcut size of the solution"
        ),
        "action.copy_solution_offcut_area_span": (
            "Copy offcut area span of the solution"
        ),
        "action.copy_solution_largest_offcut_share": (
            "Copy largest offcut share of the solution"
        ),
        "action.copy_solution_smallest_offcut_share": (
            "Copy smallest offcut share of the solution"
        ),
        "action.copy_solution_largest_offcut_aspect": (
            "Copy largest offcut aspect ratio of the solution"
        ),
        "action.copy_solution_smallest_offcut_aspect": (
            "Copy smallest offcut aspect ratio of the solution"
        ),
        "action.copy_solution_median_offcut_aspect": (
            "Copy median-area offcut aspect ratio of the solution"
        ),
        "action.copy_solution_mean_offcut_aspect": (
            "Copy mean-area offcut aspect ratio of the solution"
        ),
        "action.copy_solution_offcut_aspect_span": (
            "Copy offcut aspect-ratio span of the solution"
        ),
        "action.copy_solution_offcut_aspect_average": (
            "Copy mean offcut aspect ratio of the solution"
        ),
        "action.copy_solution_offcut_aspect_median": (
            "Copy median offcut aspect ratio of the solution"
        ),
        "action.copy_solution_offcut_aspect_stddev": (
            "Copy stddev of offcut aspect ratios of the solution"
        ),
        "action.copy_solution_offcut_aspect_geomean": (
            "Copy geometric mean of offcut aspect ratios of the solution"
        ),
        "action.copy_solution_offcut_aspect_max": (
            "Copy maximum offcut aspect ratio of the solution"
        ),
        "action.copy_inspector": "Copy Inspector",
        "action.duplicate_piece": "Duplicate",
        "action.delete_piece": "Delete",
        "action.select_all_pieces": "Select all pieces",
        "action.deselect_pieces": "Deselect pieces",
        "action.invert_selection": "Invert selection",
        "action.preferences": "Preferences…",
        "action.fit_board": "Fit to board",
        "action.fit_selection": "Fit to selection",
        "action.zoom_in": "Zoom in",
        "action.zoom_out": "Zoom out",
        "action.zoom_100": "Zoom to 100%",
        "action.toggle_grid": "Show grid",
        "action.reset_window_layout": "Reset window layout",
        "action.solve_layout": "Calculate layout",
        "action.repack_omitted": "Repack omitted pieces",
        "action.promote_offcuts": "Add offcuts to inventory",
        "action.previous_solution": "Previous solution",
        "action.next_solution": "Next solution",
        "action.apply_layout": "Apply calculated layout",
        "action.no_recent": "No recent files",
        "action.clear_recent": "Clear recent list",
        "action.whats_new": "What’s new…",
        "dialog.clear_recent_title": "Clear recent",
        "dialog.clear_recent_body": (
            "Clear the list of recent projects?\nFiles on disk are not deleted."
        ),
        "status.recent_cleared": "Recent list cleared",
        "status.recent_removed": "Removed from recent: {path}",
        "status.recent_pinned": "Pinned in recent: {path}",
        "status.recent_unpinned": "Unpinned from recent: {path}",
        "action.explain_solution": "Explain candidate…",
        "action.shortcuts": "Keyboard shortcuts…",
        "action.open_docs": "Documentation…",
        "action.about": "About BoardComposer…",
        "tip.new_project": (
            "Create an empty project (Ctrl+N); asks for name/units and "
            "confirms if there are unsaved changes; if you change the units, "
            "they are remembered across sessions"
        ),
        "tip.new_demo_project": (
            "Open the sample project with boards, pieces, and placements "
            "(Ctrl+Shift+D); asks to confirm if there are unsaved changes; "
            "if Max solutions is 1, restores the default "
            "(remembered across sessions)"
        ),
        "tip.new_from_template": (
            "Pick a saved template and create a project "
            "(Ctrl+Shift+N); asks to confirm if there are unsaved changes; "
            "if it has placements, asks whether to restore them"
        ),
        "tip.save_as_template": (
            "Save the current project as a template (Ctrl+Shift+M); "
            "asks for a name and, if any, whether to include placements"
        ),
        "tip.show_welcome": (
            "Return to the home screen without closing the project (Ctrl+Shift+H)"
        ),
        "status.already_on_welcome": "You are already on the home screen",
        "tip.open": (
            "Open a .bcproj project (Ctrl+O); remembers the last folder; "
            "asks to confirm if there are unsaved changes"
        ),
        "tip.save": (
            "Save the current project (Ctrl+S); if it has no file yet, "
            "asks for a path (like Save As) and remembers the last folder; "
            "if the file exists, stores a ring revision"
        ),
        "tip.save_as": (
            "Save the project under another name or path (Ctrl+Shift+S); "
            "becomes the current file; if the file exists, stores a ring revision; "
            "remembers the last folder"
        ),
        "tip.rename_project": (
            "Rename the current project (Ctrl+Shift+F2); asks for the new name"
        ),
        "tip.edit_project_metadata": (
            "Edit the project client, reference, and notes (Ctrl+Alt+M); "
            "stored in the .bcproj; can be undone"
        ),
        "tip.edit_project_kerf": (
            "Project saw kerf (Ctrl+Alt+K); stored in the .bcproj; "
            "calculating layout leaves a gap between pieces; can be undone"
        ),
        "tip.copy_project_kerf": (
            "Copy the project saw kerf (Ctrl+Alt+Shift+K); "
            "Preferences units; does not open the dialog"
        ),
        "tip.material_catalog": (
            "Edit reusable material names, thicknesses and L×W sheet sizes "
            "across projects (Ctrl+Alt+T); stored in ~/.boardcomposer, not "
            "the .bcproj; can export/import JSON"
        ),
        "tip.prefs_default_kerf": (
            "Default kerf for new projects; "
            "open projects keep the value stored in the .bcproj"
        ),
        "tip.prefs_quote_labor": (
            "Hourly rate and minutes per placed piece for the quote PDF "
            "(Ctrl+Alt+Q); 0 omits labor; not stored in the .bcproj"
        ),
        "tip.reveal_project_folder": (
            "Open the folder that contains the .bcproj file in the file manager "
            "(Ctrl+Shift+R)"
        ),
        "tip.copy_project_path": (
            "Copy the .bcproj file path to the clipboard (Ctrl+Alt+Shift+C)"
        ),
        "tip.status_project_path": (
            "{path}\nClick to open the folder in the file manager "
            "(Ctrl+Shift+R). Ctrl+Alt+Shift+C copies the path"
        ),
        "tip.status_project_path_dirty": (
            "{path}\nUnsaved changes. Click to open the folder "
            "in the file manager (Ctrl+Shift+R)"
        ),
        "tip.status_project_unsaved": (
            "Save the project (Ctrl+S) to open its folder in the file manager"
        ),
        "tip.diff_bcproj": (
            "Compare two .bcproj revisions or the open project vs a file "
            "(Ctrl+Shift+Y); opens the dialog; can restore a ring revision; "
            "remembers the last folder"
        ),
        "tip.restore_local_revision": (
            "Load the latest local ring revision into memory (Ctrl+Alt+Y); "
            "prompts for confirmation; unsaved changes are discarded · "
            "Save to write to disk"
        ),
        "tip.export_revision_backup": (
            "Copy the .bcproj and .revs/ ring to a backup folder (Ctrl+Alt+B); "
            "offers to open that folder; "
            "remembers the last folder"
        ),
        "status.revision_backup_no_file": (
            "Save the project to disk to export a revisions backup"
        ),
        "status.revision_backup_done": "Revisions backup exported: {path}",
        "status.revision_backup_failed": "Could not export backup: {error}",
        "dialog.export_revision_backup": "Revisions backup folder",
        "tip.add_board": (
            "Add a board to the inventory (Ctrl+Shift+B); "
            "opens the ID and dimensions dialog; "
            "if there is no project, creates an empty one; "
            "quantity is panel stock, not several ids"
        ),
        "tip.add_piece": (
            "Add a piece to the project (Ctrl+Shift+P); "
            "opens the ID, dimensions, and quantity dialog; "
            "if there is no project, creates an empty one; "
            "if there are boards, places it on the first one; "
            "if quantity is greater than 1, creates several with unique ids"
        ),
        "tip.import_boards_csv": (
            "Import board inventory from CSV or Excel (Ctrl+Shift+T); "
            "remembers the last folder; if Excel has several sheets, asks which one; "
            "opens column mapping and a preview; "
            "offers to save the mapping as a template; "
            "if an applicable mapping template exists, applies it; "
            "if there is no project, creates an empty one"
        ),
        "tip.import_pieces_csv": (
            "Import pieces from CSV or Excel (Ctrl+Shift+O); "
            "remembers the last folder; if Excel has several sheets, asks which one; "
            "opens column mapping and a preview; "
            "offers to save the mapping as a template; "
            "if an applicable mapping template exists, applies it; "
            "if there is no project, creates an empty one; "
            "if there are boards, places them on the first one; "
            "if quantity is greater than 1, creates several with unique ids"
        ),
        "tip.export_selected": (
            "Export the Comparator solution (Ctrl+Shift+E); "
            "opens format options and a preview "
            "(SVG/PNG/JPEG/PDF/DXF/JSON/CSV); "
            "offers to open the file; "
            "remembers the last folder; options are remembered across sessions"
        ),
        "tip.export_selected_outdated": (
            "Solutions outdated: when exporting (Ctrl+Shift+E) "
            "prompts to recalculate / export anyway / cancel"
        ),
        "tip.export_timeline": (
            "Export the Timeline history (Ctrl+Shift+L): "
            "JSON or CSV matching current filters; "
            "offers to open the file; "
            "remembers the last folder; the JSON or CSV format "
            "is remembered across sessions"
        ),
        "tip.export_cut_list": (
            "Export a workshop cut list from the Comparator solution "
            "(Ctrl+Alt+C); CSV or PDF of pieces, boards and per-panel "
            "saw sequence; PDF includes a version footer; "
            "offers to open the file; "
            "remembers the last folder; the CSV or PDF format "
            "is remembered across sessions"
        ),
        "tip.export_cut_list_outdated": (
            "Solutions outdated: when exporting the cut list "
            "(Ctrl+Alt+C) prompts to recalculate / export anyway / cancel"
        ),
        "tip.export_quote": (
            "Export a material quote from the Comparator solution "
            "(Ctrl+Alt+Q); PDF of physical boards × catalog EUR/m2 "
            "and labor from Preferences; version footer; offers to open "
            "the file; remembers the last folder"
        ),
        "tip.export_quote_outdated": (
            "Solutions outdated: when exporting the quote "
            "(Ctrl+Alt+Q) prompts to recalculate / export anyway / cancel"
        ),
        "tip.exit": (
            "Quit BoardComposer Studio (Ctrl+Q); "
            "asks to confirm if there are unsaved changes"
        ),
        "tip.undo": ("Undo the last piece, board, or placement edit (Ctrl+Z)"),
        "tip.redo": (
            "Redo the last undone piece, board, or placement edit (Ctrl+Shift+Z)"
        ),
        "tip.rotate_piece": (
            "Rotate the selected piece by 90° (R); "
            "the piece must be placed on a board; "
            "does nothing if grain is locked"
        ),
        "tip.piece_grain": (
            "If unchecked, grain is locked: calculating layout and Rotate (R) "
            "will not turn the piece; stored in the .bcproj"
        ),
        "tip.swap_pieces": (
            "Swap the positions of two placed pieces (Ctrl+Alt+X); "
            "if they do not fit or the material does not match, nothing changes; "
            "can be undone"
        ),
        "tip.suggest_gap": (
            "Place the selected piece in a free gap (Ctrl+Alt+G); "
            "placed piece: same panel; unplaced: focused board; "
            "an invalid drop also snaps to the nearest gap; "
            "can be undone"
        ),
        "tip.rename_selection": (
            "Rename the selected piece, board, or project (F2); "
            "asks for the new name or ID"
        ),
        "tip.edit_selection": (
            "Edit the selected piece or board (Return); "
            "opens the ID and dimensions dialog"
        ),
        "tip.copy_selection_id": (
            "Copy the piece or board ID to the clipboard (Ctrl+Shift+C): "
            "Explorer, single selection, or focused board"
        ),
        "tip.copy_piece_size": (
            "Copy length × width of the selected piece (Ctrl+Alt+Shift+D); "
            "uses Preferences units"
        ),
        "tip.copy_board_size": (
            "Copy length × width of one board sheet (Ctrl+Alt+Shift+B); "
            "uses Preferences units; does not multiply quantity"
        ),
        "tip.copy_board_thickness": (
            "Copy the status-bar board thickness (Ctrl+Alt+Shift+T); "
            "the focused board, or the only type; Preferences units; "
            "does not open the dialog"
        ),
        "tip.copy_board_utilization": (
            "Copy the status-bar board utilization (Ctrl+Alt+Shift+U); "
            "focused board only; the percentage, without the prefix; "
            "disabled when the label is hidden; does not select the board"
        ),
        "tip.copy_board_free_material": (
            "Copy the status-bar free board material (Ctrl+Alt+Shift+F); "
            "focused board only; the percentage, without the prefix; "
            "disabled when the label is hidden; does not select the board"
        ),
        "tip.copy_placed_pieces": (
            "Copy the status-bar placed pieces (Ctrl+Alt+Shift+P); "
            "placed/total, as on the label; does not fit the view"
        ),
        "tip.copy_omitted_pieces": (
            "Copy the status-bar omitted pieces (Ctrl+Alt+Shift+O); "
            "the count, without the prefix; disabled when the label is hidden; "
            "does not select them"
        ),
        "tip.copy_physical_boards": (
            "Copy the status-bar physical boards (Ctrl+Alt+Shift+N); "
            "the count, without the prefix; disabled when the label is hidden; "
            "does not fit the view"
        ),
        "tip.copy_selection_count": (
            "Copy the status-bar selection count (Ctrl+Alt+Shift+S); "
            "the count, without the prefix; disabled when the label is hidden; "
            "does not fit the view"
        ),
        "tip.copy_zoom": (
            "Copy the status-bar zoom (Ctrl+Alt+Shift+Z); "
            "the same label text; does not return to 100%"
        ),
        "tip.copy_offcuts": (
            "Copy the status-bar offcuts (Ctrl+Alt+Shift+R); "
            "the count, without the prefix; disabled when the label is hidden; "
            "does not promote them"
        ),
        "tip.copy_solution_index": (
            "Copy the status-bar solution index (Ctrl+Alt+Shift+L); "
            "the index, without sol.; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_waste": (
            "Copy the status-bar internal gaps (Ctrl+Alt+Shift+G); "
            "the percentage, without gap; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_strategy": (
            "Copy the status-bar strategy (Ctrl+Alt+Shift+Y); "
            "the name, without str.; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_pieces": (
            "Copy the status-bar solution pieces (Ctrl+Alt+Shift+J); "
            "the count, without pcs; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_omitted": (
            "Copy the status-bar solution omissions (Ctrl+Alt+Shift+Q); "
            "the count, without out; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_panels": (
            "Copy the status-bar solution boards (Ctrl+Alt+Shift+W); "
            "the count, without pnl; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_score": (
            "Copy the status-bar solution score (Ctrl+Alt+Shift+V); "
            "the value, without pts; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_board_waste": (
            "Copy the status-bar solution unused board (Ctrl+Alt+Shift+E); "
            "the percentage, without rem.; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_length": (
            "Copy the status-bar solution total length (Ctrl+Alt+Shift+H); "
            "the length with unit, without len.; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_width": (
            "Copy the status-bar solution total width (Ctrl+Alt+Shift+X); "
            "the width with unit, without wid.; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_used_area": (
            "Copy the status-bar solution used area (Ctrl+Alt+Shift+A); "
            "the area with unit, without area; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_offcut_area": (
            "Copy the status-bar solution offcut area (Ctrl+Alt+Shift+I); "
            "the area with unit, without offar.; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_bounding_area": (
            "Copy the status-bar solution bounding area (Ctrl+Alt+Shift+1); "
            "the area with unit, without bnd.; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_waste_area": (
            "Copy the status-bar solution internal gap area (Ctrl+Alt+Shift+2); "
            "the area with unit, without gapar.; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_board_waste_area": (
            "Copy the status-bar solution unused board area (Ctrl+Alt+Shift+3); "
            "the area with unit, without remar.; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_panel_area": (
            "Copy the status-bar solution consumed board area (Ctrl+Alt+Shift+4); "
            "the area with unit, without pnlar.; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_board_utilization": (
            "Copy the status-bar solution board utilization (Ctrl+Alt+Shift+5); "
            "the percentage, without util.; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_rotated": (
            "Copy the status-bar solution rotated pieces (Ctrl+Alt+Shift+6); "
            "the count, without rot; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_unrotated": (
            "Copy the status-bar solution unrotated pieces (Ctrl+Alt+Shift+7); "
            "the count, without unrot; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_rotated_ratio": (
            "Copy the status-bar solution rotated pieces percentage (Ctrl+Alt+Shift+8); "
            "the percentage, without rot%; disabled when the label is hidden; "
            "does not step to the next solution"
        ),
        "tip.copy_solution_unrotated_ratio": (
            "Copy the status-bar solution unrotated pieces percentage "
            "(Ctrl+Alt+Shift+9); the percentage, without unrot%; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_bounding_utilization": (
            "Copy the status-bar solution bounding utilization "
            "(Ctrl+Alt+Shift+0); the percentage, without bnd%; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_offcut_ratio": (
            "Copy the status-bar solution offcut percentage "
            "(Ctrl+Alt+Shift+F1); the percentage, without off%; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_waste_score": (
            "Copy the status-bar solution waste score "
            "(Ctrl+Alt+Shift+F2); the value, without ptsw; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_material_usage_score": (
            "Copy the status-bar solution material usage score "
            "(Ctrl+Alt+Shift+F3); the value, without ptsu; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_cuts_score": (
            "Copy the status-bar solution cuts score "
            "(Ctrl+Alt+Shift+F4); the value, without ptsc; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_regularity_score": (
            "Copy the status-bar solution regularity score "
            "(Ctrl+Alt+Shift+F5); the value, without ptsr; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_grain_score": (
            "Copy the status-bar solution grain score "
            "(Ctrl+Alt+Shift+F6); the value, without ptsg; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_complete": (
            "Copy the status-bar solution completeness "
            "(Ctrl+Alt+Shift+F7); the value, without full; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_largest_offcut": (
            "Copy the status-bar largest offcut area "
            "(Ctrl+Alt+Shift+F8); the area with unit, without maxo; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_smallest_offcut": (
            "Copy the status-bar smallest offcut area "
            "(Ctrl+Alt+Shift+F9); the area with unit, without mino; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_largest_offcut_size": (
            "Copy the status-bar largest offcut size "
            "(Ctrl+Alt+Shift+F10); the L×W with unit, without maxd; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_smallest_offcut_size": (
            "Copy the status-bar smallest offcut size "
            "(Ctrl+Alt+Shift+F11); the L×W with unit, without mind; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_mean_offcut": (
            "Copy the status-bar average offcut area "
            "(Ctrl+Alt+Shift+F12); the area with unit, without avgo; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_median_offcut": (
            "Copy the status-bar median offcut area "
            "(Ctrl+Alt+Shift+-); the area with unit, without medo; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_median_offcut_size": (
            "Copy the status-bar median-area offcut size "
            "(Ctrl+Alt+Shift+=); the L×W with unit, without medd; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_mean_offcut_size": (
            "Copy the status-bar mean-area offcut size "
            "(Ctrl+Alt+Shift+[); the L×W with unit, without avgd; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_offcut_area_span": (
            "Copy the status-bar offcut area span "
            "(Ctrl+Alt+Shift+]); the area with unit, without spno; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_largest_offcut_share": (
            "Copy the status-bar largest offcut share "
            "(Ctrl+Alt+Shift+\\); the percentage, without lsh; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_smallest_offcut_share": (
            "Copy the status-bar smallest offcut share "
            "(Ctrl+Alt+Shift+;); the percentage, without ssh; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_largest_offcut_aspect": (
            "Copy the status-bar largest offcut aspect ratio "
            "(Ctrl+Alt+Shift+'); the value, without aspr; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_smallest_offcut_aspect": (
            "Copy the status-bar smallest offcut aspect ratio "
            "(Ctrl+Alt+Shift+`); the value, without asps; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_median_offcut_aspect": (
            "Copy the status-bar median-area offcut aspect ratio "
            "(Ctrl+Alt+Shift+,); the value, without aspm; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_mean_offcut_aspect": (
            "Copy the status-bar mean-area offcut aspect ratio "
            "(Ctrl+Alt+Shift+.); the value, without aspa; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_offcut_aspect_span": (
            "Copy the status-bar offcut aspect-ratio span "
            "(Ctrl+Alt+Shift+/); the value, without spna; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_offcut_aspect_average": (
            "Copy the status-bar mean offcut aspect ratio "
            "(Ctrl+Alt+Shift+?); the value, without asav; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_offcut_aspect_median": (
            "Copy the status-bar median offcut aspect ratio "
            "(Ctrl+Alt+Shift+{); the value, without mdas; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_offcut_aspect_stddev": (
            "Copy the status-bar stddev of offcut aspect ratios "
            "(Ctrl+Alt+Shift+}); the value, without sdas; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_solution_offcut_aspect_geomean": (
            "Copy the status-bar geometric mean of offcut aspect ratios "
            "(Ctrl+Alt+Shift+|); the value, without gmas; disabled when "
            "the label is hidden; does not step to the next solution"
        ),
        "tip.copy_board_material": (
            "Copy the status-bar board material (Ctrl+Alt+Shift+M); "
            "the focused board, or the only type; disabled when the "
            "label is hidden; does not open the dialog"
        ),
        "tip.copy_solution_offcut_aspect_max": (
            "Copy the status-bar maximum offcut aspect ratio; the value, "
            "without mxas; disabled when the label is hidden; does not "
            "step to the next solution"
        ),
        "tip.copy_inspector": (
            "Copy the visible Inspector text (Ctrl+Alt+I); "
            "includes metrics for the selection"
        ),
        "status.inspector_copied": "Inspector text copied",
        "status.nothing_to_copy_inspector": "The Inspector has no text to copy",
        "tip.duplicate_piece": (
            "Duplicate the selected piece or board (Ctrl+D); "
            "assigns a unique ID; if the piece is placed, the copy is too; "
            "if it is not placed and there are boards, "
            "places it on the first one"
        ),
        "tip.delete_piece": (
            "Delete the selected piece or board (Backspace or Delete); "
            "asks for confirmation (if a board, pieces are kept)"
        ),
        "tip.select_all_pieces": (
            "Select every piece on the canvas (Ctrl+A); "
            "keeps the last focused board for placing"
        ),
        "tip.deselect_pieces": (
            "Clear the piece selection on the canvas (Escape); "
            "keeps the last focused board for placing"
        ),
        "tip.invert_selection": (
            "Invert the piece selection on the canvas (Ctrl+Shift+I); "
            "keeps the last focused board for placing"
        ),
        "tip.preferences": (
            "Open global preferences: language, theme, units, grid, "
            "algorithms, and export (Ctrl+,); applied when you accept"
        ),
        "status.pieces_selected": "{n} pieces selected",
        "status.no_pieces_to_select": "No pieces to select",
        "status.nothing_to_deselect": "No pieces are selected",
        "status.selection_cleared": "Selection cleared",
        "status.nothing_to_fit_selection": ("Select a piece or board to fit the view"),
        "status.nothing_to_fit_board": "No boards to fit the view",
        "status.nothing_to_fit_placed": "No placed pieces to fit the view",
        "tip.fit_board": "Zoom to fit all boards (Ctrl+0); ignores the selection",
        "tip.fit_selection": (
            "Zoom to fit the selected pieces or the focused board (Ctrl+Shift+0)"
        ),
        "tip.zoom_in": "Zoom in on the Workspace (wheel, Ctrl+=)",
        "tip.zoom_out": "Zoom out on the Workspace (wheel, Ctrl+-)",
        "tip.zoom_100": "Reset Workspace zoom to 100% (Ctrl+Alt+0)",
        "status.zoom_already_100": "Zoom is already at 100%",
        "status.zoom_at_maximum": "Already at maximum zoom",
        "status.zoom_at_minimum": "Already at minimum zoom",
        "tip.toggle_grid": (
            "Show or hide the canvas grid (Ctrl+G); remembered across sessions"
        ),
        "tip.toggle_grid_show": (
            "Show the canvas grid (Ctrl+G); remembered across sessions"
        ),
        "tip.toggle_grid_hide": (
            "Hide the canvas grid (Ctrl+G); remembered across sessions"
        ),
        "status.grid_shown": "Grid visible",
        "status.grid_hidden": "Grid hidden",
        "tip.reset_window_layout": (
            "Restore the default dock, toolbar and window size layout "
            "(Ctrl+Shift+W); saves that layout"
        ),
        "status.window_layout_reset": "Window layout reset",
        "tip.solve_layout": (
            "Calculate layout solutions (Ctrl+Return); "
            "needs board and piece inventory; shows progress and can be cancelled; "
            "replaces previous candidates (cannot be undone)"
        ),
        "tip.solve_layout_outdated": (
            "Solutions outdated: recalculate now (Ctrl+Return); "
            "shows progress and can be cancelled; "
            "replaces previous candidates (cannot be undone)"
        ),
        "tip.repack_omitted": (
            "Freeze placed pieces and re-pack only omitted ones "
            "(Ctrl+Alt+F); uses leftover offcuts and free stock; "
            "does not move the OK layout"
        ),
        "tip.repack_omitted_none": (
            "No omitted pieces on the selected candidate: nothing to "
            "re-pack (Ctrl+Alt+F)"
        ),
        "tip.repack_omitted_outdated": (
            "Solutions outdated: recalculate layout before re-packing "
            "omitted pieces (Ctrl+Alt+F)"
        ),
        "tip.promote_offcuts": (
            "Add usable offcuts from the candidate to inventory "
            "(Ctrl+Alt+R); does not consume source sheets; can be undone"
        ),
        "tip.promote_offcuts_none": (
            "The selected candidate has no offcuts ≥ 50 mm: nothing to add (Ctrl+Alt+R)"
        ),
        "tip.promote_offcuts_outdated": (
            "Solutions outdated: recalculate layout before adding offcuts "
            "to inventory (Ctrl+Alt+R)"
        ),
        "tip.previous_solution": (
            "Select the previous solution (Page Up); without applying it"
        ),
        "tip.previous_solution_outdated": (
            "Solutions outdated: browsing stale candidates (Page Up); "
            "without applying it; recalculate via the Comparator banner CTA "
            "or Ctrl+Return"
        ),
        "tip.next_solution": (
            "Select the next solution (Page Down); without applying it"
        ),
        "tip.next_solution_outdated": (
            "Solutions outdated: browsing stale candidates (Page Down); "
            "without applying it; recalculate via the Comparator banner CTA "
            "or Ctrl+Return"
        ),
        "tip.apply_layout": (
            "Apply the selected solution to the project (Ctrl+Shift+Return); "
            "replaces current placements (cannot be undone)"
        ),
        "tip.apply_layout_outdated": (
            "Solutions outdated: when applying (Ctrl+Shift+Return) "
            "prompts to recalculate / apply anyway / cancel"
        ),
        "tip.whats_new": (
            "Show recent CHANGELOG highlights in a dialog (Ctrl+Shift+U); "
            "prefers Unreleased Added"
        ),
        "tip.explain_solution": (
            "Show strengths, weaknesses, and notes for the selected candidate "
            "(Ctrl+Alt+E); deterministic explanation (no cloud AI); "
            "Copy is available in the dialog"
        ),
        "tip.explain_solution_outdated": (
            "Solutions outdated: deterministic explanation (no cloud AI) "
            "describes the stale candidate; "
            "recalculate via the Comparator banner CTA or Ctrl+Return "
            "(Ctrl+Alt+E)"
        ),
        "help.explain_solution_title": "Explain candidate",
        "help.explain_solution_heading": (
            "Deterministic explanation (no cloud AI). IDE-0007 MVP."
        ),
        "help.explain_solution_outdated_heading": (
            "Solutions outdated: this explanation describes the candidate "
            "computed before the project edit. "
            "Deterministic explanation (no cloud AI). IDE-0007 MVP."
        ),
        "help.explain_strengths": "Strengths",
        "help.explain_weaknesses": "Weaknesses",
        "help.explain_notes": "Notes",
        "help.explain_empty": "No explanation available for this candidate.",
        "help.explain_copy": "Copy",
        "tip.explain_copy": "Copy the full explanation to the clipboard",
        "status.explain_copied": "Explanation copied to the clipboard",
        "tip.shortcuts": (
            "Open the active shortcuts dialog (F1); includes contextual Timeline rows"
        ),
        "tip.open_docs": (
            "Open the local end-user quick guide in the system app (Shift+F1); "
            "if missing, the docs index or README"
        ),
        "tip.about": (
            "Open About with the BoardComposer Studio version (Ctrl+Shift+A)"
        ),
        "tip.clear_recent": (
            "Clear the list of recent projects (Ctrl+Shift+X); "
            "asks for confirmation (does not delete files on disk)"
        ),
        "tip.remove_recent": (
            "Remove this project from the list (Delete or Backspace); "
            "does not delete the file on disk"
        ),
        "tip.pin_recent": (
            "Pin this project to the top of the recent list; remembered across sessions"
        ),
        "tip.unpin_recent": ("Unpin this recent project; remembered across sessions"),
        "tip.reveal_recent": "Show the .bcproj file in the file manager",
        "tip.recent_row": (
            "{path}\nClick opens; asks to confirm unsaved changes · "
            "menu: pin / Show in folder / remove"
        ),
        "tip.recent_row_pinned": (
            "{path}\nClick opens; asks to confirm unsaved changes · "
            "menu: unpin / Show in folder / remove"
        ),
        "tip.recent_menu": "{path} — Open · pin · folder · remove",
        "tip.recent_menu_pinned": ("{path} (pinned) — Open · unpin · folder · remove"),
        "tip.recent_menu_open": (
            "Open {path}; asks to confirm if there are unsaved changes"
        ),
        "tip.recent_menu_pin": (
            "Pin {path} to the top of recent projects; remembered across sessions"
        ),
        "tip.recent_menu_unpin": ("Unpin {path}; remembered across sessions"),
        "tip.recent_menu_reveal": "Show {path} in the file manager",
        "tip.recent_menu_remove": (
            "Remove {path} from recent projects; does not delete the file on disk"
        ),
        "help.whats_new_title": "What’s new",
        "help.whats_new_heading": "Recent changes ({section})",
        "help.whats_new_unavailable": "No release notes available.",
        "help.whats_new_read_error": "Could not read CHANGELOG.md.",
        "help.whats_new_see_changelog": (
            "See CHANGELOG.md for the full version details."
        ),
        "help.about_title": "About",
        "help.about_version": "Version {version}",
        "help.about_blurb": (
            "Studio for optimizing board cutting. "
            "See the local documentation and the repository CHANGELOG."
        ),
        "help.shortcuts_title": "Keyboard shortcuts",
        "help.shortcuts_intro": (
            "Active shortcuts in BoardComposer Studio. "
            "The same bindings apply from the menu and the keyboard. "
            "On macOS, ⌘ (Command) is the primary modifier "
            "(not the Control ⌃ key). "
            "In the Workspace: Space+drag, middle or right button to pan; "
            "arrow keys (Shift = grid size) to nudge a piece; "
            "mouse wheel to zoom. "
            "In the Timeline (list focused): Space play/pause, Home "
            "restarts, ← / → step; Ctrl+C copies the event line."
        ),
        "help.shortcuts_col_action": "Action",
        "help.shortcuts_col_keys": "Shortcut",
        "action.timeline_replay_play": "Timeline — Play / Pause (list focused)",
        "action.timeline_replay_reset": "Timeline — Restart replay (list focused)",
        "action.timeline_replay_back": "Timeline — Step back (list focused)",
        "action.timeline_replay_forward": ("Timeline — Step forward (list focused)"),
        "action.timeline_copy_line": ("Timeline — Copy event line (list focused)"),
        "help.docs_missing": "Documentation not found at:\n{path}",
        "status.docs_opened": "Quick guide opened",
        "dock.explorer": "Explorer",
        "dock.inspector": "Inspector",
        "dock.timeline": "Timeline",
        "dock.comparator": "Solution comparator",
        "timeline.placeholder": "Timeline / Console / Events",
        "timeline.filter": "Filter:",
        "timeline.filter_all": "All events",
        "timeline.filter_algorithm": "Algorithm:",
        "timeline.filter_algorithm_all": "All algorithms",
        "timeline.filter_period": "Period:",
        "timeline.filter_period_all": "Full history",
        "timeline.filter_period_1m": "Last minute",
        "timeline.filter_period_5m": "Last 5 min",
        "timeline.filter_period_15m": "Last 15 min",
        "timeline.filter_period_1h": "Last hour",
        "timeline.filter_piece_moves": "Only moves",
        "timeline.filter_markers": "Only markers",
        "timeline.follow_latest": "Follow",
        "timeline.clear_filters": "Clear filters",
        "timeline.count_empty": "0 events",
        "timeline.count_all": "{n} events",
        "timeline.count_filtered": "{visible} of {total} events",
        "timeline.detail.duration_ms": "{n} ms",
        "timeline.clear": "Clear",
        "timeline.clear_confirm_title": "Clear Timeline",
        "timeline.clear_confirm": (
            "Clear the Timeline history ({n} events)? This cannot be undone."
        ),
        "timeline.copy_line": "Copy line",
        "timeline.copy_payload": "Copy payload JSON",
        "status.timeline_copied": "Timeline event copied to clipboard",
        "tip.timeline_clear": (
            "Clear the Timeline history (asks for confirmation; cannot be undone)"
        ),
        "tip.timeline_clear_filters": (
            "Clear event, algorithm, and period filters; remembered across sessions"
        ),
        "tip.timeline_follow": (
            "Keep the view on the latest Timeline event; remembered across sessions"
        ),
        "tip.timeline_filter_piece_moves": (
            "Show only piece moves (turn off = all events); remembered across sessions"
        ),
        "tip.timeline_filter_markers": (
            "Show only markers (turn off = all events); remembered across sessions"
        ),
        "tip.timeline_filter_event": (
            "Limit the history to one event type; remembered across sessions"
        ),
        "tip.timeline_filter_algorithm": (
            "Show only events from one solve algorithm; remembered across sessions"
        ),
        "tip.timeline_filter_period": (
            "Limit the history to a recent period; remembered across sessions"
        ),
        "tip.timeline_replay_mode": (
            "Replay solution placements or solver phases; remembered across sessions"
        ),
        "tip.timeline_replay_speed": (
            "Speed of automatic Timeline replay; remembered across sessions"
        ),
        "tip.timeline_list": (
            "List focused: Space play/pause, Home, ← / → "
            "(without applying it); Ctrl+C copies the line; "
            "context menu = JSON payload"
        ),
        "tip.timeline_copy_line": "Copy the visible event line (Ctrl+C)",
        "tip.timeline_copy_payload": "Copy the event JSON payload",
        "status.timeline_clear_filters_idle": "No filters active",
        "status.timeline_filters_cleared": "Timeline filters cleared",
        "tip.timeline_replay_reset": ("Restart replay (Home); without applying it"),
        "tip.timeline_replay_back": ("Step back (←); without applying it"),
        "tip.timeline_replay_forward": ("Step forward (→); without applying it"),
        "tip.timeline_replay_play": ("Play / Pause (Space); without applying it"),
        "status.timeline_replay_idle": (
            "Calculate a layout to replay the solution in the Timeline"
        ),
        "tip.timeline_mark": (
            "Add a marker with a note (dialog); optional step/algorithm "
            "from the active replay"
        ),
        "timeline.export": "Export…",
        "timeline.mark": "Marker…",
        "timeline.mark_dialog_title": "Add marker",
        "timeline.mark_dialog_label": "Note:",
        "timeline.detail.step": "step {n}",
        "dialog.export_timeline": "Export Timeline history",
        "dialog.filter_timeline": "JSON (*.json);;CSV (*.csv)",
        "status.timeline_exported": "Timeline history exported: {path}",
        "status.timeline_export_empty": ("No Timeline events to export"),
        "status.timeline_clear_empty": ("No Timeline events to clear"),
        "status.timeline_export_failed": "Could not export Timeline: {error}",
        "timeline.empty": "No events yet. Studio actions will appear here.",
        "timeline.detail.count": "{n} item(s)",
        "timeline.detail.index": "#{n}",
        "timeline.event.ProjectCreated": "Project created",
        "timeline.event.ProjectModified": "Project modified",
        "timeline.event.ProjectSaved": "Project saved",
        "timeline.event.ProjectOpened": "Project opened",
        "timeline.event.CsvImported": "CSV imported",
        "timeline.event.PieceMoved": "Piece moved",
        "timeline.event.SolutionGenerationStarted": "Solve started",
        "timeline.event.SolutionGenerated": "Solve finished",
        "timeline.event.SolutionSelected": "Solution selected",
        "timeline.event.SolutionsMarkedOutdated": "Solutions marked outdated",
        "timeline.event.ExportCompleted": "Export completed",
        "timeline.event.WorkspaceUpdated": "Workspace updated",
        "timeline.event.TimelineMarked": "Marker",
        "comparator.solutions_outdated": (
            "Outdated solutions: the project changed. "
            "Regenerate the layout to refresh them."
        ),
        "comparator.recalculate_layout": "Calculate layout",
        "inspector.solutions_outdated": (
            "⚠ Solutions pending regeneration (project modified)."
        ),
        "status.solutions_outdated": "Solutions marked as outdated",
        "dialog.outdated_solutions_title": "Outdated solutions",
        "dialog.outdated_solutions_apply": (
            "Solutions no longer match the current project. "
            "Recalculating is the safe option; apply uses the stale candidate."
        ),
        "dialog.outdated_solutions_apply_anyway": "Apply anyway",
        "dialog.outdated_solutions_export": (
            "Solutions no longer match the current project. "
            "Recalculating is the safe option; export uses the stale candidate."
        ),
        "dialog.outdated_solutions_export_anyway": "Export anyway",
        "timeline.replay_none": "Replay: no solution",
        "timeline.replay_mode": "Mode:",
        "timeline.replay_mode_placements": "Placements",
        "timeline.replay_mode_phases": "Solver phases",
        "timeline.replay_speed": "Speed:",
        "timeline.replay_speed_slow": "Slow",
        "timeline.replay_speed_normal": "Normal",
        "timeline.replay_speed_fast": "Fast",
        "timeline.phase_none": "No phase trace. Calculate a layout first.",
        "timeline.phase_progress_idle": "Phases · 0/{total}",
        "timeline.phase_progress": "{kind} · {current}/{total}",
        "timeline.phase_progress_algo": ("{kind} · {algorithm} · {current}/{total}"),
        "timeline.phase_idle_detail": "start",
        "timeline.phase.generator_started": "Algorithm start",
        "timeline.phase.generator_finished": "Algorithm end",
        "timeline.phase.placement_failures_summary": "Failures summary",
        "timeline.phase.placement_failed": "Placement failure",
        "timeline.phase.evaluation_started": "Evaluation start",
        "timeline.phase.evaluation_finished": "Evaluation end",
        "timeline.phase.build_order": "Build order",
        "timeline.phase.cancelled": "Cancelled",
        "timeline.replay_progress": "Replay: {current}/{total} pieces",
        "timeline.replay_progress_algo": (
            "Algorithm {algorithm} · {current}/{total} pieces"
        ),
        "timeline.replay_progress_algo_piece": (
            "Algorithm {algorithm} · {piece} · {current}/{total}"
        ),
        "timeline.replay_algorithm_unknown": "unknown",
        "timeline.detail.accepted": "accepted {n}",
        "timeline.detail.rejected": "rejected {n}",
        "timeline.detail.total": "total {n}",
        "timeline.detail.no_fit": "no fit {n}",
        "timeline.detail.incompatible": "incompatible {n}",
        "timeline.reason.incompatible": "incompatible material/thickness",
        "timeline.reason.no_fit": "no fit",
        "timeline.event.AlgorithmStarted": "Algorithm started",
        "timeline.event.AlgorithmFinished": "Algorithm finished",
        "timeline.event.EvaluationFinished": "Evaluation finished",
        "timeline.event.PlacementFailed": "Placement failed",
        "timeline.event.PlacementFailuresSummary": "Placement failures summary",
        "timeline.replay_reset": "Start",
        "timeline.replay_back": "◀",
        "timeline.replay_forward": "▶",
        "timeline.replay_play": "Play",
        "timeline.replay_pause": "Pause",
        "status.timeline_replay": "Replay {current}/{total}",
        "status.timeline_phase": "Phase {current}/{total}: {detail}",
        "status.timeline_seek": "Timeline: {detail}",
        "explorer.boards": "Boards ({n})",
        "explorer.pieces": "Pieces ({n})",
        "explorer.solutions": "Solutions ({n})",
        "explorer.units": "pcs",
        "explorer.solution": "Solution {n} — {pieces} pieces — {waste} gaps",
        "explorer.context.rename": "Rename…",
        "explorer.context.reveal_folder": "Open folder…",
        "explorer.context.copy_path": "Copy path",
        "explorer.context.edit": "Edit…",
        "explorer.context.duplicate": "Duplicate",
        "explorer.context.copy_id": "Copy ID",
        "explorer.context.copy_size": "Copy size",
        "explorer.context.copy_board_size": "Copy size",
        "explorer.context.delete": "Delete",
        "explorer.context.add_board": "Add board…",
        "explorer.context.add_piece": "Add piece…",
        "explorer.context.preview_solution": "Preview",
        "explorer.context.place_on_board": "Place on focused board",
        "tip.preview_solution": (
            "Show the solution in the Workspace without applying it; "
            "to keep it use Apply layout (Ctrl+Shift+Return)"
        ),
        "tip.preview_solution_outdated": (
            "Solutions outdated: preview shows a stale candidate; "
            "recalculate via the Comparator banner CTA or Ctrl+Return"
        ),
        "explorer.unplaced_mark": "unplaced",
        "explorer.remnant_mark": "offcut",
        "inspector.title": "Inspector",
        "inspector.none": "No selection",
        "inspector.project": "Project",
        "inspector.client": "Client",
        "inspector.reference": "Reference",
        "inspector.notes": "Notes",
        "inspector.empty_value": "—",
        "inspector.board": "Board",
        "inspector.piece": "Piece",
        "inspector.dimensions": "Dimensions",
        "inspector.piece_area": "Area",
        "inspector.thickness": "Thickness",
        "inspector.rotation": "Rotation",
        "inspector.quantity": "Quantity",
        "inspector.material": "Material",
        "inspector.remnant": "Inventory offcut",
        "inspector.grain": "Grain",
        "inspector.grain_free": "free (may rotate)",
        "inspector.grain_locked": "locked (do not rotate)",
        "inspector.position": "Position",
        "inspector.unplaced": "Not placed in the Workspace",
        "inspector.place_hint": (
            "Tip: focus a board in the Explorer, then use "
            "“Place on focused board” (or double-click)."
        ),
        "inspector.no_panel": "No board assigned",
        "inspector.panel_instance": "{board} · instance {instance}/{quantity}",
        "inspector.layout_title": "Calculated layout",
        "inspector.solution": "Solution: {current} / {total}",
        "inspector.strategy": "Strategy: {name}",
        "inspector.placed": "Pieces placed: {n}",
        "inspector.total_length": "Total length: {value}",
        "inspector.total_width": "Total width: {value}",
        "inspector.free_material": "Free material: {value}",
        "inspector.material_cost": "Material cost: {value}",
        "inspector.omitted": "Omitted pieces: {value}",
        "inspector.offcuts": ("Usable offcuts: {n} (total area {area})"),
        "inspector.section_summary": "Summary",
        "inspector.section_areas": "Areas",
        "inspector.section_rotation": "Rotation",
        "inspector.section_scores": "Score",
        "inspector.section_offcuts": "Offcuts",
        "inspector.complete": "Complete: {value}",
        "inspector.panels_used": "Boards used: {n}",
        "inspector.total_score": "Total score: {value}",
        "inspector.area_panels": "Boards consumed: {area}",
        "inspector.area_used": "Used area: {area} ({value} of the boards)",
        "inspector.area_free": "Free material: {area} ({value} of the boards)",
        "inspector.area_offcuts": "Offcut area: {area} ({value} of the boards)",
        "inspector.area_bounding": "Bounding area: {area} (utilization {value})",
        "inspector.area_gaps": "Internal gaps: {area} ({value} of the bounding area)",
        "inspector.rotation_counts": (
            "Rotated: {rotated} ({rotated_ratio}) · Unrotated: {unrotated} "
            "({unrotated_ratio})"
        ),
        "inspector.partial_scores": (
            "Waste: {waste} · Material usage: {usage} · Cuts: {cuts} · "
            "Regularity: {regularity} · Grain: {grain}"
        ),
        "inspector.offcut_largest": (
            "Largest: {area} · {size} · {share} of the total · aspect ratio {aspect}"
        ),
        "inspector.offcut_smallest": (
            "Smallest: {area} · {size} · {share} of the total · aspect ratio {aspect}"
        ),
        "inspector.offcut_median_area": "Median area: {area}",
        "inspector.offcut_median_piece": (
            "Middle offcut by area: {size} · aspect ratio {aspect}"
        ),
        "inspector.offcut_mean_area": "Mean area: {area}",
        "inspector.offcut_mean_piece": (
            "Offcut closest to the mean: {size} · aspect ratio {aspect}"
        ),
        "inspector.offcut_area_span": "Area span: {area}",
        "inspector.offcut_aspects": (
            "Aspect ratios: mean {average} · median {median} · geometric mean "
            "{geomean} · standard deviation {stddev} · span {span} · maximum {maximum}"
        ),
        "inspector.highlights": "Key points: {items}",
        "inspector.no_solution": "No solution",
        "inspector.layout_cancelled": "Calculation cancelled",
        "inspector.strategy_unknown": "unknown",
        "inspector.boards_summary": ("Boards: {types} types · {physical} physical"),
        "inspector.pieces_summary": (
            "Pieces: {total} ({placed} placed, {unplaced} unplaced)"
        ),
        "inspector.solutions_summary": "Solutions: {n}",
        "inspector.materials": "Materials: {items}",
        "inspector.stock_area": "Stock area: {area}",
        "inspector.pieces_area": "Piece area: {area}",
        "inspector.category_boards": "Boards",
        "inspector.category_pieces": "Pieces",
        "inspector.category_solutions": "Solutions",
        "inspector.board_types": "Types: {n}",
        "inspector.board_physical": "Physical: {n}",
        "inspector.board_remnants": "Inventory offcuts: {n}",
        "inspector.pieces_total": "Total: {n}",
        "inspector.pieces_placed": "Placed: {n}",
        "inspector.pieces_unplaced": "Unplaced: {n}",
        "inspector.solutions_candidates": "Candidates: {n}",
        "inspector.solutions_selected": "Selected: {current} / {total}",
        "inspector.solutions_none": "No calculated candidates",
        "inspector.board_instances_used": "Instances used: {used} / {quantity}",
        "inspector.board_utilization": "Utilization: {value}",
        "inspector.board_no_layout": "No layout on this board",
        "inspector.board_unused": "No pieces on this board",
        "comparator.pieces": "Pieces",
        "comparator.waste": "Gaps",
        "comparator.board_free": "Free board",
        "comparator.cost": "Cost",
        "comparator.length": "Length",
        "comparator.width": "Width",
        "comparator.score": "Score",
        "comparator.sort_by": "Sort by:",
        "comparator.complete_only": "Complete solutions only",
        "comparator.pin_reference": "Pin as reference",
        "tip.pin_reference": (
            "Pin the selected candidate as the diff reference (needs ≥2 solutions); "
            "cleared when you recalculate"
        ),
        "tip.pin_reference_outdated": (
            "Solutions outdated: the diff uses stale candidates; "
            "recalculate via the Comparator banner CTA or Ctrl+Return"
        ),
        "tip.comparator_sort": (
            "Sort candidates by solver ranking, pieces, gaps, free board, or score "
            "(this session only)"
        ),
        "tip.comparator_complete_only": (
            "Show only complete candidates (no omitted pieces); "
            "turn off = include partial ones too (this session only)"
        ),
        "comparator.reference_mark": "Ref {n}",
        "comparator.reference_thumb": "#{n} · ref",
        "comparator.reference_tooltip": "Pinned reference (solution {n})",
        "comparator.diff_title": "Differences vs reference",
        "comparator.diff_placeholder": (
            "Differences relative to the reference solution"
        ),
        "comparator.best_in": "Best at: {items}",
        "comparator.unplaced_suffix": " ({n} unplaced)",
        "sort.ranking": "Solver order",
        "sort.pieces": "Pieces placed",
        "sort.waste": "Internal gaps",
        "sort.board_waste": "Free board",
        "sort.cost": "Material cost",
        "sort.score": "Score",
        "highlight.pieces": "Pieces placed",
        "highlight.waste": "Fewer internal gaps",
        "highlight.score": "Best score",
        "highlight.board_free": "Less free board",
        "highlight.cost": "Lower material cost",
        "highlight.length": "Shorter length",
        "highlight.width": "Narrower width",
        "diag.title": "Solver diagnosis",
        "diag.cancelled": "Cancelled by the user",
        "diag.generated": "Candidates generated: {n}",
        "diag.unique": "Unique candidates: {n}",
        "diag.accepted": "Accepted: {n}",
        "diag.rejected": "Rejected: {n}",
        "diag.reasons": "Rejection reasons:",
        "diag.missing_board": "Omitted pieces",
        "diag.duplicate_board": "Duplicate pieces",
        "diag.unknown_board": "Unknown pieces",
        "diag.overlap": "Overlaps",
        "diag.exceeds_constraints": "Outside board",
        "diag.unassigned_stock_panel": "No board assigned",
        "diag.unknown_stock_panel": "Unknown board",
        "diag.exceeds_stock_panel": "Outside physical board",
        "diag.panel_thickness_mismatch": "Incompatible thickness",
        "diag.panel_material_mismatch": "Incompatible material",
        "workspace.empty_title": "Start your project",
        "workspace.empty_blurb": (
            "Add boards and pieces, or import them from CSV/Excel to begin composing."
        ),
        "status.ready": "BoardComposer Studio ready",
        "status.project_unsaved": "Project not saved yet",
        "status.placed_pieces": "{placed}/{total}",
        "tip.status_placed_pieces": "Pieces placed: {placed} of {total}",
        "tip.status_placed_pieces_click": (
            "Pieces placed: {placed} of {total}. Click fits the placed pieces"
        ),
        "status.omitted_pieces": "{n} om.",
        "tip.status_omitted_pieces": (
            "Omitted pieces: {n}. Click selects and fits them"
        ),
        "status.omitted_selected": (
            "Omitted pieces selected: {n}. They are not on the Workspace"
        ),
        "status.nothing_to_select_omitted": "No omitted pieces to select",
        "status.physical_boards": "{n} tab.",
        "tip.status_physical_boards": (
            "Physical boards: {n}. Click fits all boards (Ctrl+0)"
        ),
        "status.solution": "{current}/{total} sol.",
        "tip.status_solution": (
            "Selected solution: {current} of {total}. Click steps to the next"
        ),
        "status.solution_waste": "gap {value}",
        "tip.status_solution_waste": (
            "Internal gaps in the selected solution: {value}. "
            "Click selects the solution"
        ),
        "status.solution_strategy": "str. {name}",
        "tip.status_solution_strategy": (
            "Strategy of the selected solution: {name}. Click selects the solution"
        ),
        "status.solution_pieces": "{n} pcs",
        "tip.status_solution_pieces": (
            "Pieces in the selected solution: {n}. Click selects the solution"
        ),
        "status.solution_omitted": "out {n}",
        "tip.status_solution_omitted": (
            "Pieces left out of the selected solution: {n}. Click selects the solution"
        ),
        "status.solution_panels": "pnl {n}",
        "tip.status_solution_panels": (
            "Boards consumed by the selected solution: {n}. Click selects the solution"
        ),
        "status.solution_score": "pts {value}",
        "tip.status_solution_score": (
            "Score of the selected solution: {value}. Click selects the solution"
        ),
        "status.solution_board_waste": "rem. {value}",
        "tip.status_solution_board_waste": (
            "Unused board of the selected solution: {value}. Click selects the solution"
        ),
        "status.solution_length": "len. {length}",
        "tip.status_solution_length": (
            "Total length of the selected solution: {length}. "
            "Click selects the solution"
        ),
        "status.solution_width": "wid. {length}",
        "tip.status_solution_width": (
            "Total width of the selected solution: {length}. Click selects the solution"
        ),
        "status.solution_used_area": "area {area}",
        "tip.status_solution_used_area": (
            "Used area of the selected solution: {area}. Click selects the solution"
        ),
        "status.solution_offcut_area": "offar. {area}",
        "tip.status_solution_offcut_area": (
            "Offcut area of the selected solution: {area}. Click selects the solution"
        ),
        "status.solution_bounding_area": "bnd. {area}",
        "tip.status_solution_bounding_area": (
            "Bounding area of the selected solution: {area}. Click selects the solution"
        ),
        "status.solution_waste_area": "gapar. {area}",
        "tip.status_solution_waste_area": (
            "Internal gap area of the selected solution: {area}. "
            "Click selects the solution"
        ),
        "status.solution_board_waste_area": "remar. {area}",
        "tip.status_solution_board_waste_area": (
            "Unused board area of the selected solution: {area}. "
            "Click selects the solution"
        ),
        "status.solution_panel_area": "pnlar. {area}",
        "tip.status_solution_panel_area": (
            "Consumed board area of the selected solution: {area}. "
            "Click selects the solution"
        ),
        "status.solution_board_utilization": "util. {value}",
        "tip.status_solution_board_utilization": (
            "Board utilization of the selected solution: {value}. "
            "Click selects the solution"
        ),
        "status.solution_rotated": "rot {n}",
        "tip.status_solution_rotated": (
            "Rotated pieces in the selected solution: {n}. Click selects the solution"
        ),
        "status.solution_unrotated": "unrot {n}",
        "tip.status_solution_unrotated": (
            "Unrotated pieces in the selected solution: {n}. Click selects the solution"
        ),
        "status.solution_rotated_ratio": "rot% {value}",
        "tip.status_solution_rotated_ratio": (
            "Rotated pieces percentage in the selected solution: {value}. "
            "Click selects the solution"
        ),
        "status.solution_unrotated_ratio": "unrot% {value}",
        "tip.status_solution_unrotated_ratio": (
            "Unrotated pieces percentage in the selected solution: {value}. "
            "Click selects the solution"
        ),
        "status.solution_bounding_utilization": "bnd% {value}",
        "tip.status_solution_bounding_utilization": (
            "Bounding utilization of the selected solution: {value}. "
            "Click selects the solution"
        ),
        "status.solution_offcut_ratio": "off% {value}",
        "tip.status_solution_offcut_ratio": (
            "Offcut percentage of the selected solution: {value}. "
            "Click selects the solution"
        ),
        "status.solution_waste_score": "ptsw {value}",
        "tip.status_solution_waste_score": (
            "Waste score of the selected solution: {value}. Click selects the solution"
        ),
        "status.solution_material_usage_score": "ptsu {value}",
        "tip.status_solution_material_usage_score": (
            "Material usage score of the selected solution: {value}. "
            "Click selects the solution"
        ),
        "status.solution_cuts_score": "ptsc {value}",
        "tip.status_solution_cuts_score": (
            "Cuts score of the selected solution: {value}. Click selects the solution"
        ),
        "status.solution_regularity_score": "ptsr {value}",
        "tip.status_solution_regularity_score": (
            "Regularity score of the selected solution: {value}. "
            "Click selects the solution"
        ),
        "status.solution_grain_score": "ptsg {value}",
        "tip.status_solution_grain_score": (
            "Grain score of the selected solution: {value}. Click selects the solution"
        ),
        "status.solution_complete": "full {value}",
        "status.solution_complete_yes": "yes",
        "status.solution_complete_no": "no",
        "tip.status_solution_complete": (
            "Completeness of the selected solution: {value}. Click selects the solution"
        ),
        "status.solution_largest_offcut": "maxo {area}",
        "tip.status_solution_largest_offcut": (
            "Largest offcut area of the selected solution: {area}. "
            "Click selects the solution"
        ),
        "status.solution_smallest_offcut": "mino {area}",
        "tip.status_solution_smallest_offcut": (
            "Smallest offcut area of the selected solution: {area}. "
            "Click selects the solution"
        ),
        "status.solution_largest_offcut_size": "maxd {size}",
        "tip.status_solution_largest_offcut_size": (
            "Largest offcut size of the selected solution: {size}. "
            "Click selects the solution"
        ),
        "status.solution_smallest_offcut_size": "mind {size}",
        "tip.status_solution_smallest_offcut_size": (
            "Smallest offcut size of the selected solution: {size}. "
            "Click selects the solution"
        ),
        "status.solution_mean_offcut": "avgo {area}",
        "tip.status_solution_mean_offcut": (
            "Average offcut area of the selected solution: {area}. "
            "Click selects the solution"
        ),
        "status.solution_median_offcut": "medo {area}",
        "tip.status_solution_median_offcut": (
            "Median offcut area of the selected solution: {area}. "
            "Click selects the solution"
        ),
        "status.solution_median_offcut_size": "medd {size}",
        "tip.status_solution_median_offcut_size": (
            "Median-area offcut size of the selected solution: {size}. "
            "Click selects the solution"
        ),
        "status.solution_mean_offcut_size": "avgd {size}",
        "tip.status_solution_mean_offcut_size": (
            "Mean-area offcut size of the selected solution: {size}. "
            "Click selects the solution"
        ),
        "status.solution_offcut_area_span": "spno {area}",
        "tip.status_solution_offcut_area_span": (
            "Offcut area span of the selected solution: {area}. "
            "Click selects the solution"
        ),
        "status.solution_largest_offcut_share": "lsh {value}",
        "tip.status_solution_largest_offcut_share": (
            "Largest offcut share of the selected solution's offcut area: "
            "{value}. Click selects the solution"
        ),
        "status.solution_smallest_offcut_share": "ssh {value}",
        "tip.status_solution_smallest_offcut_share": (
            "Smallest offcut share of the selected solution's offcut area: "
            "{value}. Click selects the solution"
        ),
        "status.solution_largest_offcut_aspect": "aspr {value}",
        "tip.status_solution_largest_offcut_aspect": (
            "Aspect ratio of the selected solution's largest offcut: "
            "{value}. Click selects the solution"
        ),
        "status.solution_smallest_offcut_aspect": "asps {value}",
        "tip.status_solution_smallest_offcut_aspect": (
            "Aspect ratio of the selected solution's smallest offcut: "
            "{value}. Click selects the solution"
        ),
        "status.solution_median_offcut_aspect": "aspm {value}",
        "tip.status_solution_median_offcut_aspect": (
            "Aspect ratio of the selected solution's median-area offcut: "
            "{value}. Click selects the solution"
        ),
        "status.solution_mean_offcut_aspect": "aspa {value}",
        "tip.status_solution_mean_offcut_aspect": (
            "Aspect ratio of the selected solution's mean-area offcut: "
            "{value}. Click selects the solution"
        ),
        "status.solution_offcut_aspect_span": "spna {value}",
        "tip.status_solution_offcut_aspect_span": (
            "Offcut aspect-ratio span of the selected solution: {value}. "
            "Click selects the solution"
        ),
        "status.solution_offcut_aspect_average": "asav {value}",
        "tip.status_solution_offcut_aspect_average": (
            "Mean offcut aspect ratio of the selected solution: {value}. "
            "Click selects the solution"
        ),
        "status.solution_offcut_aspect_median": "mdas {value}",
        "tip.status_solution_offcut_aspect_median": (
            "Median offcut aspect ratio of the selected solution: {value}. "
            "Click selects the solution"
        ),
        "status.solution_offcut_aspect_stddev": "sdas {value}",
        "tip.status_solution_offcut_aspect_stddev": (
            "Stddev of offcut aspect ratios of the selected solution: {value}. "
            "Click selects the solution"
        ),
        "status.solution_offcut_aspect_geomean": "gmas {value}",
        "tip.status_solution_offcut_aspect_geomean": (
            "Geometric mean of offcut aspect ratios of the selected "
            "solution: {value}. Click selects the solution"
        ),
        "status.solution_offcut_aspect_max": "mxas {value}",
        "tip.status_solution_offcut_aspect_max": (
            "Maximum offcut aspect ratio of the selected solution: {value}. "
            "Click selects the solution"
        ),
        "status.offcuts": "{n} ret.",
        "tip.status_offcuts": (
            "Offcuts in the selected solution: {n}. Click selects their board"
        ),
        "status.board_thickness": "thk. {length}",
        "tip.status_board_thickness": "Board thickness: {length}. Click edits it",
        "status.board_material": "mat. {material}",
        "tip.status_board_material": "Board material: {material}. Click edits it",
        "status.board_utilization": "use {value}",
        "tip.status_board_utilization": (
            "Board utilization: {value}. Click selects it"
        ),
        "status.board_free_material": "free {value}",
        "tip.status_board_free_material": (
            "Free board material: {value}. Complement of utilization. Click selects it"
        ),
        "status.selection_count": "{n} sel.",
        "tip.status_selection": (
            "Selected pieces: {n}. Click fits the selection (Ctrl+Shift+0)"
        ),
        "status.project_kerf": "kerf {length}",
        "tip.status_project_kerf": (
            "Project saw kerf: {length}. Click edits it (Ctrl+Alt+K)"
        ),
        "status.zoom_copied": "Zoom copied: {n}",
        "status.offcuts_copied": "Offcuts copied: {n}",
        "status.nothing_to_copy_offcuts": "No offcuts to copy",
        "status.solution_copied": "Solution index copied: {n}",
        "status.nothing_to_copy_solution": "No solution to copy",
        "status.solution_waste_copied": "Internal gaps copied: {n}",
        "status.nothing_to_copy_solution_waste": "No internal gaps to copy",
        "status.solution_strategy_copied": "Strategy copied: {n}",
        "status.nothing_to_copy_solution_strategy": "No strategy to copy",
        "status.solution_pieces_copied": "Solution pieces copied: {n}",
        "status.nothing_to_copy_solution_pieces": "No solution pieces to copy",
        "status.solution_omitted_copied": "Solution omissions copied: {n}",
        "status.nothing_to_copy_solution_omitted": "No solution omissions to copy",
        "status.solution_panels_copied": "Solution boards copied: {n}",
        "status.nothing_to_copy_solution_panels": "No solution boards to copy",
        "status.solution_score_copied": "Solution score copied: {value}",
        "status.nothing_to_copy_solution_score": "No solution score to copy",
        "status.solution_board_waste_copied": ("Solution unused board copied: {value}"),
        "status.nothing_to_copy_solution_board_waste": (
            "No solution unused board to copy"
        ),
        "status.solution_length_copied": ("Solution total length copied: {length}"),
        "status.nothing_to_copy_solution_length": ("No solution total length to copy"),
        "status.solution_width_copied": ("Solution total width copied: {length}"),
        "status.nothing_to_copy_solution_width": ("No solution total width to copy"),
        "status.solution_used_area_copied": ("Solution used area copied: {area}"),
        "status.nothing_to_copy_solution_used_area": ("No solution used area to copy"),
        "status.solution_offcut_area_copied": ("Solution offcut area copied: {area}"),
        "status.nothing_to_copy_solution_offcut_area": (
            "No solution offcut area to copy"
        ),
        "status.solution_bounding_area_copied": (
            "Solution bounding area copied: {area}"
        ),
        "status.nothing_to_copy_solution_bounding_area": (
            "No solution bounding area to copy"
        ),
        "status.solution_waste_area_copied": (
            "Solution internal gap area copied: {area}"
        ),
        "status.nothing_to_copy_solution_waste_area": (
            "No solution internal gap area to copy"
        ),
        "status.solution_board_waste_area_copied": (
            "Solution unused board area copied: {area}"
        ),
        "status.nothing_to_copy_solution_board_waste_area": (
            "No solution unused board area to copy"
        ),
        "status.solution_panel_area_copied": (
            "Solution consumed board area copied: {area}"
        ),
        "status.nothing_to_copy_solution_panel_area": (
            "No solution consumed board area to copy"
        ),
        "status.solution_board_utilization_copied": (
            "Solution board utilization copied: {value}"
        ),
        "status.nothing_to_copy_solution_board_utilization": (
            "No solution board utilization to copy"
        ),
        "status.solution_rotated_copied": ("Solution rotated pieces copied: {n}"),
        "status.nothing_to_copy_solution_rotated": (
            "No solution rotated pieces to copy"
        ),
        "status.solution_unrotated_copied": ("Solution unrotated pieces copied: {n}"),
        "status.nothing_to_copy_solution_unrotated": (
            "No solution unrotated pieces to copy"
        ),
        "status.solution_rotated_ratio_copied": (
            "Solution rotated pieces percentage copied: {value}"
        ),
        "status.nothing_to_copy_solution_rotated_ratio": (
            "No solution rotated pieces percentage to copy"
        ),
        "status.solution_unrotated_ratio_copied": (
            "Solution unrotated pieces percentage copied: {value}"
        ),
        "status.nothing_to_copy_solution_unrotated_ratio": (
            "No solution unrotated pieces percentage to copy"
        ),
        "status.solution_bounding_utilization_copied": (
            "Solution bounding utilization copied: {value}"
        ),
        "status.nothing_to_copy_solution_bounding_utilization": (
            "No solution bounding utilization to copy"
        ),
        "status.solution_offcut_ratio_copied": (
            "Solution offcut percentage copied: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_ratio": (
            "No solution offcut percentage to copy"
        ),
        "status.solution_waste_score_copied": ("Solution waste score copied: {value}"),
        "status.nothing_to_copy_solution_waste_score": (
            "No solution waste score to copy"
        ),
        "status.solution_material_usage_score_copied": (
            "Solution material usage score copied: {value}"
        ),
        "status.nothing_to_copy_solution_material_usage_score": (
            "No solution material usage score to copy"
        ),
        "status.solution_cuts_score_copied": ("Solution cuts score copied: {value}"),
        "status.nothing_to_copy_solution_cuts_score": (
            "No solution cuts score to copy"
        ),
        "status.solution_regularity_score_copied": (
            "Solution regularity score copied: {value}"
        ),
        "status.nothing_to_copy_solution_regularity_score": (
            "No solution regularity score to copy"
        ),
        "status.solution_grain_score_copied": ("Solution grain score copied: {value}"),
        "status.nothing_to_copy_solution_grain_score": (
            "No solution grain score to copy"
        ),
        "status.solution_complete_copied": ("Solution completeness copied: {value}"),
        "status.nothing_to_copy_solution_complete": (
            "No solution completeness to copy"
        ),
        "status.solution_largest_offcut_copied": (
            "Solution largest offcut area copied: {area}"
        ),
        "status.nothing_to_copy_solution_largest_offcut": (
            "No largest offcut area of the solution to copy"
        ),
        "status.solution_smallest_offcut_copied": (
            "Solution smallest offcut area copied: {area}"
        ),
        "status.nothing_to_copy_solution_smallest_offcut": (
            "No smallest offcut area of the solution to copy"
        ),
        "status.solution_largest_offcut_size_copied": (
            "Solution largest offcut size copied: {size}"
        ),
        "status.nothing_to_copy_solution_largest_offcut_size": (
            "No largest offcut size of the solution to copy"
        ),
        "status.solution_smallest_offcut_size_copied": (
            "Solution smallest offcut size copied: {size}"
        ),
        "status.nothing_to_copy_solution_smallest_offcut_size": (
            "No smallest offcut size of the solution to copy"
        ),
        "status.solution_mean_offcut_copied": (
            "Solution average offcut area copied: {area}"
        ),
        "status.nothing_to_copy_solution_mean_offcut": (
            "No average offcut area of the solution to copy"
        ),
        "status.solution_median_offcut_copied": (
            "Solution median offcut area copied: {area}"
        ),
        "status.nothing_to_copy_solution_median_offcut": (
            "No median offcut area of the solution to copy"
        ),
        "status.solution_median_offcut_size_copied": (
            "Solution median-area offcut size copied: {size}"
        ),
        "status.nothing_to_copy_solution_median_offcut_size": (
            "No median-area offcut size of the solution to copy"
        ),
        "status.solution_mean_offcut_size_copied": (
            "Solution mean-area offcut size copied: {size}"
        ),
        "status.nothing_to_copy_solution_mean_offcut_size": (
            "No mean-area offcut size of the solution to copy"
        ),
        "status.solution_offcut_area_span_copied": (
            "Solution offcut area span copied: {area}"
        ),
        "status.nothing_to_copy_solution_offcut_area_span": (
            "No offcut area span of the solution to copy"
        ),
        "status.solution_largest_offcut_share_copied": (
            "Solution largest offcut share copied: {value}"
        ),
        "status.nothing_to_copy_solution_largest_offcut_share": (
            "No largest offcut share of the solution to copy"
        ),
        "status.solution_smallest_offcut_share_copied": (
            "Solution smallest offcut share copied: {value}"
        ),
        "status.nothing_to_copy_solution_smallest_offcut_share": (
            "No smallest offcut share of the solution to copy"
        ),
        "status.solution_largest_offcut_aspect_copied": (
            "Solution largest offcut aspect ratio copied: {value}"
        ),
        "status.nothing_to_copy_solution_largest_offcut_aspect": (
            "No largest offcut aspect ratio of the solution to copy"
        ),
        "status.solution_smallest_offcut_aspect_copied": (
            "Solution smallest offcut aspect ratio copied: {value}"
        ),
        "status.nothing_to_copy_solution_smallest_offcut_aspect": (
            "No smallest offcut aspect ratio of the solution to copy"
        ),
        "status.solution_median_offcut_aspect_copied": (
            "Solution median-area offcut aspect ratio copied: {value}"
        ),
        "status.nothing_to_copy_solution_median_offcut_aspect": (
            "No median-area offcut aspect ratio of the solution to copy"
        ),
        "status.solution_mean_offcut_aspect_copied": (
            "Solution mean-area offcut aspect ratio copied: {value}"
        ),
        "status.nothing_to_copy_solution_mean_offcut_aspect": (
            "No mean-area offcut aspect ratio of the solution to copy"
        ),
        "status.solution_offcut_aspect_span_copied": (
            "Solution offcut aspect-ratio span copied: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_aspect_span": (
            "No offcut aspect-ratio span of the solution to copy"
        ),
        "status.solution_offcut_aspect_average_copied": (
            "Solution mean offcut aspect ratio copied: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_aspect_average": (
            "No mean offcut aspect ratio of the solution to copy"
        ),
        "status.solution_offcut_aspect_median_copied": (
            "Solution median offcut aspect ratio copied: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_aspect_median": (
            "No median offcut aspect ratio of the solution to copy"
        ),
        "status.solution_offcut_aspect_stddev_copied": (
            "Solution offcut aspect-ratio stddev copied: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_aspect_stddev": (
            "No offcut aspect-ratio stddev of the solution to copy"
        ),
        "status.solution_offcut_aspect_geomean_copied": (
            "Solution offcut aspect-ratio geometric mean copied: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_aspect_geomean": (
            "No offcut aspect-ratio geometric mean of the solution to copy"
        ),
        "status.solution_offcut_aspect_max_copied": (
            "Solution maximum offcut aspect ratio copied: {value}"
        ),
        "status.nothing_to_copy_solution_offcut_aspect_max": (
            "No maximum offcut aspect ratio of the solution to copy"
        ),
        "status.zoom": "{n}%",
        "tip.zoom_status": (
            "Workspace zoom level (wheel, Ctrl+= / Ctrl+-; "
            "Ctrl+0 fits all boards; ignores the selection). "
            "Click returns to 100% (Ctrl+Alt+0)"
        ),
        "status.project_folder_unavailable": (
            "Save the project to open its folder in the file manager"
        ),
        "status.project_folder_failed": "Could not open the project folder",
        "status.project_folder_opened": "Project folder opened",
        "status.project_path_copied": "Path copied",
        "status.project_path_unavailable": "Save the project to copy its path",
        "status.welcome": "Home screen",
        "status.new_empty": "Empty project created",
        "status.new_project_created": "Project “{name}” created",
        "project.untitled": "Untitled project",
        "status.demo_created": "Demo project created — Ctrl+Return computes several candidates",
        "status.demo_created_max_solutions_raised": (
            "Demo project created — Max solutions was 1; restored to {n} "
            "for the Comparator (Ctrl+Return)"
        ),
        "status.template_saved": "Template “{name}” saved",
        "status.template_loaded": "Project created from “{name}”",
        "status.template_empty": "No project templates saved yet",
        "status.template_missing_project": "No open project to save as a template",
        "template.pick_title": "New from template",
        "template.pick_intro": (
            "Choose a template. A new project will be created with its boards "
            "and pieces; if it stores placements, you can restore them."
        ),
        "template.pick_item": "{name} — {boards} board(s), {pieces} piece(s)",
        "template.pick_item_with_placements": (
            "{name} — {boards} board(s), {pieces} piece(s), {placements} placement(s)"
        ),
        "template.load_placements": "Also restore the template placements?",
        "template.rename": "Rename…",
        "template.rename_title": "Rename template",
        "template.rename_prompt": "New name:",
        "template.rename_failed": "Could not rename to “{name}”.",
        "template.delete": "Delete…",
        "template.delete_title": "Delete template",
        "template.delete_confirm": "Delete template “{name}”?",
        "template.delete_failed": "Could not delete “{name}”.",
        "template.save_title": "Save as template",
        "template.save_prompt": "Template name:",
        "template.save_placements": "Also include the current placements?",
        "template.empty_name": "Template name cannot be empty.",
        "status.board_id_exists": "A board with id {id} already exists",
        "status.board_id_empty": "The board id cannot be empty",
        "status.board_added": "Board added",
        "status.boards_imported": "{n} board(s) imported",
        "status.pieces_imported": "{n} piece(s) imported",
        "status.import_template_applied": "Mapping applied from template “{name}”",
        "status.import_template_saved": "Import template “{name}” saved",
        "status.piece_id_empty": "The piece id cannot be empty",
        "status.piece_id_exists": "A piece with id {id} already exists",
        "status.pieces_added": "{n} pieces added",
        "status.piece_added": "Piece added",
        "status.piece_duplicated": "Piece duplicated: {id}",
        "status.board_duplicated": "Board duplicated: {id}",
        "status.id_copied": "ID copied: {id}",
        "status.swap_need_two": ("Select exactly two placed pieces to swap"),
        "status.swap_need_placed": ("Both pieces must be placed on a board"),
        "status.swap_missing_board": (
            "The destination board for the swap was not found"
        ),
        "status.swap_incompatible": ("Incompatible material or thickness for the swap"),
        "status.swap_overflow": (
            "One piece does not fit in the other piece's position"
        ),
        "status.swap_overlap": ("The swap would overlap another piece or each other"),
        "status.swap_done": "Pieces swapped",
        "status.suggest_gap_done": "Piece {piece} placed in the suggested gap",
        "status.suggest_gap_already": ("Piece {piece} is already in the suggested gap"),
        "status.suggest_gap_no_space": ("No free gap for {piece} on {board}"),
        "status.suggest_gap_snapped": "Piece {piece} snapped to the nearest gap",
        "status.select_piece_first": "Select a piece first",
        "status.place_piece_before_rotate": (
            "Place the piece on a board before rotating it"
        ),
        "status.nothing_to_duplicate": "Select a piece or board to duplicate",
        "status.nothing_to_delete": "Select a piece or board to delete",
        "status.cannot_rotate": "The piece cannot be rotated in that position",
        "status.cannot_rotate_grain": "This piece has locked grain; it cannot be rotated",
        "status.piece_rotated": "Piece rotated 90°",
        "status.piece_placed": "Piece {piece} placed on {board}",
        "status.piece_already_placed": "Piece {id} is already placed",
        "status.place_needs_board_focus": (
            "Select a board in the Explorer to place the piece"
        ),
        "status.place_piece_missing": "Piece “{id}” was not found",
        "status.place_board_missing": "Board “{id}” was not found",
        "status.rename_unchanged": "Name unchanged",
        "status.edit_unchanged": "No changes to apply",
        "status.place_no_space": "{piece} does not fit on {board}",
        "status.place_incompatible_thickness": (
            "Incompatible thickness: {piece} ({piece_thickness}) ≠ "
            "{board} ({board_thickness}). Edit the piece or board."
        ),
        "status.place_incompatible_material": (
            "Incompatible material: {piece} (“{piece_material}”) ≠ "
            "{board} (“{board_material}”). Edit the piece or board."
        ),
        "status.place_incompatible_both": (
            "Incompatible material/thickness: {piece} "
            "({piece_thickness}, “{piece_material}”) ≠ {board} "
            "({board_thickness}, “{board_material}”)."
        ),
        "status.prefs_saved": "Preferences saved",
        "status.nothing_to_solve": "No project to calculate layout",
        "status.solve_needs_inventory": (
            "Add at least one board and one piece before calculating layout"
        ),
        "status.solve_needs_boards": (
            "Add at least one board before calculating layout"
        ),
        "status.solve_needs_pieces": (
            "Add at least one piece before calculating layout"
        ),
        "status.layout_failed": "Could not calculate layout",
        "status.layout_partial": "Partial layout: {omitted} unplaced piece(s) across {total} solutions",
        "status.repack_need_partial": "Calculate a partial layout before re-packing omitted pieces",
        "status.repack_no_omitted": "The selected candidate has no omitted pieces",
        "status.repack_no_gain": (
            "Repack: omitted pieces still do not fit; OK layout unchanged"
        ),
        "status.repack_ok": ("Repack: {added} more piece(s) placed; omitted {omitted}"),
        "status.promote_need_offcuts": (
            "Calculate a layout with offcuts before adding them to inventory"
        ),
        "status.promote_none": "The selected candidate has no usable offcuts",
        "status.promote_already": "Those offcuts are already in inventory",
        "status.promote_ok": (
            "Added {n} offcut(s) to inventory. Lower the quantity of "
            "already-cut sheets before the next solve"
        ),
        "status.layout_ok": (
            "Layout calculated: {n} solutions — Page Up/Down · "
            "Pin reference · Export Ctrl+Shift+E"
        ),
        "status.layout_ok_single": (
            "Layout calculated: 1 unique candidate (no more distinct ones; "
            "generated {generated}, unique {unique}). "
            "Multiple candidates: demo Ctrl+Shift+D → Calculate · Export Ctrl+Shift+E"
        ),
        "status.layout_truncated_by_limit": (
            "Showing {shown}/{accepted} solutions (Preferences limit: {limit}). "
            "Page Up/Down browse the visible ones."
        ),
        "status.layout_computing": "Calculating layout…",
        "status.layout_cancelled": "Layout calculation cancelled",
        "status.layout_error": "Layout calculation error: {error}",
        "progress.layout_title": "Generate solutions",
        "progress.layout_label": "Running packing algorithms…",
        "progress.layout_cancel": "Cancel",
        "status.select_solution_first": "Select a solution first",
        "status.reference_pinned": "Reference pinned to solution #{n}",
        "status.calculate_layout_first": (
            "Calculate a layout first (Ctrl+Return). "
            "Then Export (Ctrl+Shift+E) or Apply (Ctrl+Shift+Return)"
        ),
        "status.solution_applied": "Solution {current}/{total} applied to the project",
        "status.no_solutions": "No calculated solutions",
        "status.no_solutions_match_filter": (
            "No candidates match the Comparator filter "
            "(clear “complete only” or change the sort)"
        ),
        "status.only_one_visible_solution": (
            "Only 1 visible candidate — Page Up / Page Down have nowhere else to go"
        ),
        "status.only_one_visible_truncated": (
            "Only 1 visible of {accepted} accepted (Preferences limit: {limit}). "
            "Raise “Max solutions” to browse more with Page Up/Down"
        ),
        "status.previewing_solution": "Previewing solution {current}/{total}. Press 'Apply calculated layout' to keep it.",
        "status.export_failed": "Could not export {format}: {error}",
        "status.exported": "{format} exported: {path}",
        "status.exported_batch": "{count} solutions ({format}) exported: {path}",
        "status.export_open_failed": "Could not open the file: {path}",
        "status.export_reveal_failed": "Could not open the folder for: {path}",
        "status.nothing_to_undo": "No actions to undo",
        "status.nothing_to_redo": "No actions to redo",
        "status.undone": "Undone",
        "status.redone": "Redone",
        "status.nothing_to_save": "No project to save",
        "status.nothing_to_rename": "No project to rename",
        "status.nothing_to_edit_metadata": "No project to edit metadata",
        "status.nothing_to_rename_selection": (
            "Select a piece, board, or the project to rename"
        ),
        "status.nothing_to_edit_selection": "Select a piece or board to edit",
        "status.nothing_to_copy_id": "Select a piece or board to copy its ID",
        "status.piece_size_copied": "Size copied: {size}",
        "status.nothing_to_copy_piece_size": ("Select a single piece to copy its size"),
        "status.board_size_copied": "Board size copied: {size}",
        "status.nothing_to_copy_board_size": ("Select a single board to copy its size"),
        "status.board_thickness_copied": "Board thickness copied: {length}",
        "status.nothing_to_copy_board_thickness": "No board to copy its thickness",
        "status.board_material_copied": "Board material copied: {material}",
        "status.nothing_to_copy_board_material": "No board material to copy",
        "status.board_utilization_copied": "Board utilization copied: {value}",
        "status.nothing_to_copy_board_utilization": ("No board utilization to copy"),
        "status.board_free_material_copied": "Free material copied: {value}",
        "status.nothing_to_copy_board_free_material": (
            "No free board material to copy"
        ),
        "status.placed_pieces_copied": "Placed pieces copied: {value}",
        "status.omitted_pieces_copied": "Omitted pieces copied: {n}",
        "status.nothing_to_copy_omitted_pieces": "No omitted pieces to copy",
        "status.physical_boards_copied": "Physical boards copied: {n}",
        "status.nothing_to_copy_physical_boards": "No physical boards to copy",
        "status.selection_count_copied": "Selection copied: {n}",
        "status.nothing_to_copy_selection_count": "No selected pieces to copy",
        "status.kerf_copied": "Saw kerf copied: {length}",
        "status.nothing_to_copy_kerf": "No project to copy the saw kerf",
        "status.no_recent_to_clear": "No recent projects to clear",
        "status.save_failed": "Could not save: {error}",
        "status.project_renamed": "Project renamed: {name}",
        "status.piece_renamed": "Piece renamed: {id}",
        "status.board_renamed": "Board renamed: {id}",
        "status.project_saved": "Project saved: {path}",
        "status.project_saved_with_revision": (
            "Project saved: {path} (previous revision: {revision})"
        ),
        "status.project_opened": "Project opened: {path}",
        "status.board_updated": "Board updated",
        "status.board_deleted": "Board deleted: {id}",
        "status.piece_deleted": "Piece deleted: {id}",
        "status.piece_updated": "Piece updated",
        "dialog.open_project": "Open project",
        "dialog.save_project": "Save project",
        "dialog.unsaved_title": "Unsaved changes",
        "dialog.unsaved_body": (
            "The project “{name}” has unsaved changes.\n"
            "{location}\n\n"
            "Do you want to save them before continuing?"
        ),
        "dialog.unsaved_unnamed": "Untitled",
        "dialog.unsaved_location_file": "File: {path}",
        "dialog.unsaved_location_new": "It has not been saved to a file yet.",
        "dialog.unsaved_save": "Save",
        "dialog.unsaved_discard": "Discard",
        "dialog.unsaved_cancel": "Cancel",
        "dialog.save_failed_title": "Could not save",
        "dialog.import_boards": "Import board inventory (CSV/Excel)",
        "dialog.import_boards_short": "Import board inventory",
        "dialog.import_pieces": "Import pieces (CSV/Excel)",
        "dialog.import_pieces_short": "Import pieces",
        "dialog.export_selected": "Export selected solution",
        "dialog.export_batch_folder": "Folder for ranked solutions",
        "dialog.export_cut_list": "Export cut list",
        "dialog.export_quote": "Export quote",
        "dialog.filter_cut_list": "CSV (*.csv);;PDF (*.pdf)",
        "dialog.filter_csv_excel": "CSV / Excel (*.csv *.xlsx);;CSV (*.csv);;Excel (*.xlsx);;All files (*)",
        "dialog.filter_bcproj": "BoardComposer Project (*.bcproj)",
        "dialog.edit_board": "Edit board",
        "dialog.edit_piece": "Edit piece",
        "dialog.rename_project_title": "Rename project",
        "dialog.project_metadata_title": "Project metadata",
        "dialog.project_kerf_title": "Saw kerf",
        "form.project_kerf": "Kerf / saw:",
        "form.project_kerf_help": (
            "Minimum gap between pieces when calculating and moving. 0 = no gap."
        ),
        "status.project_kerf_saved": "Saw kerf updated",
        "status.project_kerf_unchanged": "Saw kerf unchanged",
        "status.nothing_to_edit_kerf": "No project to edit saw kerf",
        "prefs.default_kerf": "Kerf for new projects:",
        "prefs.default_material": "Material for new boards and pieces:",
        "tip.prefs_default_material": (
            "Starting material when adding a board or a piece. "
            "Not stored in the .bcproj."
        ),
        "inspector.kerf": "Saw kerf",
        "form.project_client": "Client:",
        "form.project_reference": "Reference:",
        "form.project_notes": "Notes:",
        "form.project_notes_placeholder": "Order, finish, constraints…",
        "status.project_metadata_saved": "Project metadata updated",
        "status.project_metadata_unchanged": "Metadata unchanged",
        "dialog.rename_piece_title": "Rename piece",
        "dialog.rename_board_title": "Rename board",
        "dialog.delete_board_title": "Delete board",
        "dialog.delete_board_confirm": "Delete board “{id}”?",
        "dialog.delete_board_confirm_placements": (
            "Delete board “{id}”?\n\n"
            "{n} placement(s) on that board will be removed; pieces are kept."
        ),
        "dialog.delete_piece_title": "Delete piece",
        "dialog.delete_piece_confirm": "Delete piece “{id}”?",
        "dialog.delete_piece_confirm_placed": (
            "Delete piece “{id}”?\n\n"
            "Its placement on the Workspace will also be removed."
        ),
        "export.title": "Export solution",
        "export.intro": "Choose the format and content. The preview reflects the selected options.",
        "export.template": "Template:",
        "export.no_template": "(no template)",
        "export.save": "Save…",
        "export.delete": "Delete",
        "tip.export_save_template": (
            "Save the current options as an export template; asks for the name"
        ),
        "tip.export_delete_template": (
            "Delete the selected export template; asks for confirmation"
        ),
        "tip.export_share_export": (
            "Export the template catalog to a JSON pack; "
            "respects the current client filter; "
            "remembers the last folder"
        ),
        "tip.export_share_import": (
            "Import an export-templates pack; remembers the last folder; "
            "asks to merge or replace the catalog"
        ),
        "export.format": "Format:",
        "export.metrics": "Include metrics (JSON)",
        "export.explanation": "Include explanation (JSON)",
        "export.offcuts": "Include offcuts",
        "export.labels": "Piece labels (id and size)",
        "export.offcut_labels": "Offcut labels (size)",
        "export.panel_dimensions": "Panel L×W dimensions",
        "export.plan_traceability": "Traceability (version, algorithm, date)",
        "export.pdf_paper": "Paper (PDF):",
        "export.pdf_orientation": "Orientation (PDF):",
        "export.pdf_scale": "Scale (PDF):",
        "export.pdf_margin": "Margins (PDF):",
        "export.raster_dpi": "Resolution (DPI):",
        "export.jpeg_quality": "JPEG quality:",
        "export.paper_drawing": "Fit drawing",
        "export.paper_a4": "A4",
        "export.paper_a3": "A3",
        "export.paper_letter": "Letter",
        "export.orientation_auto": "Automatic",
        "export.orientation_portrait": "Portrait",
        "export.orientation_landscape": "Landscape",
        "export.scale_fit": "Fit page",
        "export.scale_1_1": "1:1",
        "export.scale_1_2": "1:2",
        "export.scale_1_5": "1:5",
        "export.scale_1_10": "1:10",
        "export.batch": "Export all {count} ranked candidates",
        "export.graphic": "Graphic preview",
        "export.summary": "Summary / content",
        "export.export_btn": "Export…",
        "export.save_template_title": "Save template",
        "export.save_template_prompt": "Template name:",
        "export.empty_name": "The template name cannot be empty.",
        "export.delete_title": "Delete template",
        "export.delete_confirm": "Delete template “{name}”?",
        "export.no_preview": "No preview",
        "export.client": "Client:",
        "export.client_all": "(all clients)",
        "export.client_general": "(general)",
        "export.client_prompt": "Client (optional):",
        "export.share_export": "Export pack…",
        "export.share_import": "Import pack…",
        "export.share_export_title": "Export templates",
        "export.share_import_title": "Import templates",
        "export.share_filter": "BoardComposer templates (*.json)",
        "export.share_export_done": "Exported {count} template(s).",
        "export.share_import_mode": (
            "Merge with existing templates?\n\n"
            "Yes = merge (overwrite same client+name)\n"
            "No = replace the whole catalog\n"
            "Cancel = do not import"
        ),
        "export.share_import_done": (
            "Imported {imported} template(s) ({mode}). Current catalog: {total}."
        ),
        "export.share_mode_merge": "merge",
        "export.share_mode_replace": "replace",
        "export.share_error": "Could not complete the operation:\n{error}",
        "export.done_title": "Export completed",
        "export.done_message": "File saved:\n{path}",
        "export.done_message_folder": "Folder created:\n{path}",
        "export.open_file": "Open file",
        "export.open_folder": "Open folder",
        "export.reveal_folder": "Show in folder",
        "import.boards_title": "Import board inventory (CSV)",
        "import.pieces_title": "Import pieces (CSV)",
        "import.file_error_header": "Could not process the file:",
        "import.file_failed": "The file could not be imported.",
        "import.boards_summary": "{valid} valid board(s), {invalid} row(s) with errors.",
        "import.pieces_summary": "{pieces} valid piece(s) in {rows} row(s); {invalid} row(s) with errors.",
        "import.col.row": "Row",
        "import.col.id": "Id",
        "import.col.base_id": "Base id",
        "import.col.quantity": "Quantity",
        "import.col.generated_ids": "Generated ids",
        "import.col.length": "Length",
        "import.col.width": "Width",
        "import.col.thickness": "Thickness",
        "import.col.material": "Material",
        "import.col.status": "Status",
        "import.mapping_title": "Map columns",
        "import.mapping_intro": (
            "Required columns were not recognized ({fields}). "
            "Assign each field to a column from the file:"
        ),
        "import.mapping_none": "(none)",
        "import.mapping_incomplete": ("Required columns are still missing: {fields}"),
        "import.mapping_template": "Template:",
        "import.mapping_delete": "Delete…",
        "tip.import_mapping_delete": (
            "Delete the selected mapping template; prompts for confirmation"
        ),
        "import.mapping_delete_title": "Delete import template",
        "import.mapping_delete_confirm": "Delete template “{name}”?",
        "import.mapping_save_title": "Save import template",
        "import.mapping_save_prompt": (
            "Save this column mapping as a reusable template?"
        ),
        "import.mapping_save_name": "Template name:",
        "import.mapping.field.board_id": "Board id",
        "import.mapping.field.piece_id": "Piece id",
        "import.mapping.field.length_mm": "Length",
        "import.mapping.field.width_mm": "Width",
        "import.mapping.field.thickness_mm": "Thickness",
        "import.mapping.field.quantity": "Quantity",
        "import.mapping.field.material": "Material",
        "import.sheet_title": "Select sheet",
        "import.sheet_label": "Worksheet:",
        "form.new_project": "New project",
        "form.project_name": "Project name:",
        "form.project_name_placeholder": "E.g. Nordik kitchen",
        "dialog.project_name_required": "The project name cannot be empty.",
        "form.new_board": "New board",
        "form.new_piece": "New piece",
        "form.id": "Identifier:",
        "form.length": "Length ({unit}):",
        "form.width": "Width ({unit}):",
        "form.board_size": "Board size:",
        "form.size_custom": "Custom",
        "form.thickness": "Thickness ({unit}):",
        "form.quantity": "Quantity:",
        "form.material": "Material:",
        "form.allow_rotation": "Allow rotation:",
        "catalog.title": "Material catalog",
        "catalog.intro": (
            "These names, thicknesses, L×W sheet sizes and €/m² prices are "
            "reused across every project. They are not part of the `.bcproj` "
            "file."
        ),
        "catalog.name": "Name:",
        "catalog.thicknesses": "Thicknesses (mm):",
        "catalog.thickness_hint": "16, 19, 22",
        "catalog.sizes": "Board sizes (mm):",
        "catalog.sizes_hint": "2800x2070, 2440x1220",
        "catalog.price": "Price (€/m²):",
        "catalog.price_suffix": " €/m²",
        "catalog.add": "Add",
        "catalog.update": "Update",
        "catalog.remove": "Remove",
        "catalog.restore": "Restore factory values",
        "catalog.share_export": "Export…",
        "catalog.share_import": "Import…",
        "catalog.share_export_title": "Export catalog",
        "catalog.share_import_title": "Import catalog",
        "catalog.share_filter": "BoardComposer catalog (*.json)",
        "catalog.share_export_done": "Exported {count} material(s).",
        "catalog.share_import_mode": (
            "Merge with the existing catalog?\n\n"
            "Yes = merge (incoming names replace matches)\n"
            "No = replace the whole catalog\n"
            "Cancel = do not import"
        ),
        "catalog.share_import_done": (
            "Imported {imported} material(s) ({mode}). Current catalog: {total}."
        ),
        "catalog.share_mode_merge": "merge",
        "catalog.share_mode_replace": "replace",
        "catalog.share_error": "Could not complete the operation:\n{error}",
        "tip.catalog_material": "Pick a catalog material or type a new name",
        "tip.catalog_thickness": "Typical thicknesses: {thicknesses} mm",
        "tip.catalog_thickness_custom": "Free thickness (not in the catalog)",
        "tip.catalog_size": "Typical sizes: {sizes} mm",
        "tip.catalog_size_custom": "Free size (not in the catalog)",
        "tip.catalog_sizes_edit": (
            "Typical L×W sizes in mm; empty = no suggestion when adding a board"
        ),
        "tip.catalog_price": ("Board price per square metre; 0 = no estimated cost"),
        "tip.catalog_share_export": (
            "Save the catalog as JSON for another PC; remembers the folder"
        ),
        "tip.catalog_share_import": ("Load a catalog JSON; merge or replace; no cloud"),
        "cost.none": "—",
        "cost.amount": "{value} €",
        "cost.partial_mark": "*",
        "diff.title": "Differences",
        "diff.identical": "Solution #{candidate} is identical to reference #{reference}.",
        "diff.header": "Differences of #{candidate} vs reference #{reference}",
        "diff.sync_header": (
            "Synced replay · step {step}/{total} (#{candidate} vs ref. #{reference})"
        ),
        "diff.sync_empty": "No pieces revealed yet. Press ▶ or Play.",
        "diff.sync_same_solution": (
            "Reference is the solution being replayed "
            "({revealed}/{total} pieces visible)."
        ),
        "diff.sync_matched": (
            "Up to step {step}, candidate and reference match on the revealed pieces."
        ),
        "diff.metrics": "Metrics",
        "diff.placements": "Placements",
        "diff.none": "No relevant differences in metrics or placements.",
        "diff.better_here": "  ↑ better here",
        "diff.better_reference": "  ↑ better in reference",
        "diff.need_two": (
            "At least 2 solutions are needed for the diff. "
            "Try demo Ctrl+Shift+D → Calculate layout."
        ),
        "diff.select_solution": "Select a solution in the Comparator.",
        "diff.metric.pieces": "Pieces placed",
        "diff.metric.omitted": "Omitted pieces",
        "diff.metric.waste": "Internal gaps",
        "diff.metric.board_free": "Free material",
        "diff.metric.length": "Total length",
        "diff.metric.width": "Total width",
        "diff.metric.panels": "Panels used",
        "diff.metric.offcuts": "Offcuts",
        "diff.metric.score": "Score",
        "diff.metric.cost": "Material cost (€)",
        "diff.metric.completeness": "Completeness",
        "diff.complete": "complete",
        "diff.partial": "partial",
        "diff.no_panel": "no panel",
        "diff.panel": "panel {stock}.{instance}",
        "diff.rotated": " rotated",
        "diff.only_reference": "only in reference ({placement})",
        "diff.only_candidate": "only here ({placement})",
    },
}

_MENU_KEYS = (
    "file",
    "edit",
    "view",
    "project",
    "generate",
    "compare",
    "export",
    "help",
)

_ACTION_KEYS = (
    "new_project",
    "new_demo_project",
    "new_from_template",
    "save_as_template",
    "show_welcome",
    "open",
    "save",
    "save_as",
    "rename_project",
    "edit_project_metadata",
    "edit_project_kerf",
    "copy_project_kerf",
    "material_catalog",
    "reveal_project_folder",
    "copy_project_path",
    "diff_bcproj",
    "restore_local_revision",
    "export_revision_backup",
    "add_board",
    "add_piece",
    "import_boards_csv",
    "import_pieces_csv",
    "export_selected",
    "export_timeline",
    "export_cut_list",
    "export_quote",
    "exit",
    "clear_recent",
    "undo",
    "redo",
    "rotate_piece",
    "swap_pieces",
    "suggest_gap",
    "rename_selection",
    "edit_selection",
    "copy_selection_id",
    "copy_piece_size",
    "copy_board_size",
    "copy_board_thickness",
    "copy_board_material",
    "copy_board_utilization",
    "copy_board_free_material",
    "copy_placed_pieces",
    "copy_omitted_pieces",
    "copy_physical_boards",
    "copy_selection_count",
    "copy_zoom",
    "copy_offcuts",
    "copy_solution_index",
    "copy_solution_waste",
    "copy_solution_strategy",
    "copy_solution_pieces",
    "copy_solution_omitted",
    "copy_solution_panels",
    "copy_solution_score",
    "copy_solution_board_waste",
    "copy_solution_length",
    "copy_solution_width",
    "copy_solution_used_area",
    "copy_solution_offcut_area",
    "copy_solution_bounding_area",
    "copy_solution_waste_area",
    "copy_solution_board_waste_area",
    "copy_solution_panel_area",
    "copy_solution_board_utilization",
    "copy_solution_rotated",
    "copy_solution_unrotated",
    "copy_solution_rotated_ratio",
    "copy_solution_unrotated_ratio",
    "copy_solution_bounding_utilization",
    "copy_solution_offcut_ratio",
    "copy_solution_waste_score",
    "copy_solution_material_usage_score",
    "copy_solution_cuts_score",
    "copy_solution_regularity_score",
    "copy_solution_grain_score",
    "copy_solution_complete",
    "copy_solution_largest_offcut",
    "copy_solution_smallest_offcut",
    "copy_solution_largest_offcut_size",
    "copy_solution_smallest_offcut_size",
    "copy_solution_mean_offcut",
    "copy_solution_median_offcut",
    "copy_solution_median_offcut_size",
    "copy_solution_mean_offcut_size",
    "copy_solution_offcut_area_span",
    "copy_solution_largest_offcut_share",
    "copy_solution_smallest_offcut_share",
    "copy_solution_largest_offcut_aspect",
    "copy_solution_smallest_offcut_aspect",
    "copy_solution_median_offcut_aspect",
    "copy_solution_mean_offcut_aspect",
    "copy_solution_offcut_aspect_span",
    "copy_solution_offcut_aspect_average",
    "copy_solution_offcut_aspect_median",
    "copy_solution_offcut_aspect_stddev",
    "copy_solution_offcut_aspect_geomean",
    "copy_solution_offcut_aspect_max",
    "copy_inspector",
    "duplicate_piece",
    "delete_piece",
    "select_all_pieces",
    "deselect_pieces",
    "invert_selection",
    "preferences",
    "fit_board",
    "fit_selection",
    "zoom_in",
    "zoom_out",
    "zoom_100",
    "toggle_grid",
    "reset_window_layout",
    "solve_layout",
    "repack_omitted",
    "promote_offcuts",
    "previous_solution",
    "next_solution",
    "apply_layout",
    "whats_new",
    "explain_solution",
    "shortcuts",
    "open_docs",
    "about",
)


def normalize_language(language: str) -> str:
    return language if language in VALID_LANGUAGES else DEFAULT_LANGUAGE


# Language used when the system prefers a language Studio does not ship.
FALLBACK_SYSTEM_LANGUAGE = "en"


def system_default_language(ui_languages: Iterable[str] | None = None) -> str:
    """Pick the first-run UI language from the system preferred languages.

    Walks the ordered preference list (``QLocale.system().uiLanguages()`` by
    default, e.g. ``["en-GB", "es-ES"]``) and returns the first supported
    language. Unsupported systems get English rather than Spanish, so App
    Review and non-Spanish users see a localized UI on first launch.
    """
    tags: Iterable[str]
    if ui_languages is None:
        try:
            from PySide6.QtCore import QLocale
        except ImportError:
            return DEFAULT_LANGUAGE
        tags = QLocale.system().uiLanguages()
    else:
        tags = ui_languages
    for tag in tags:
        code = tag.replace("_", "-").split("-", 1)[0].lower()
        if code in VALID_LANGUAGES:
            return code
    return FALLBACK_SYSTEM_LANGUAGE


def tr(key: str, language: str = DEFAULT_LANGUAGE, **kwargs: object) -> str:
    """Translate `key` for the selected language, falling back to Spanish."""
    lang = normalize_language(language)
    template = _STRINGS.get(lang, _STRINGS[DEFAULT_LANGUAGE]).get(
        key, _STRINGS[DEFAULT_LANGUAGE].get(key, key)
    )
    if kwargs:
        return template.format(**kwargs)
    return template


def menu_keys() -> tuple[str, ...]:
    return _MENU_KEYS


def action_keys() -> tuple[str, ...]:
    return _ACTION_KEYS
