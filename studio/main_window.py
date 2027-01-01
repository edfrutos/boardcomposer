"""Main window for BoardComposer Studio."""

from pathlib import Path
from statistics import geometric_mean, median, pstdev

from PySide6.QtCore import QByteArray, QEvent, QPoint, QSize, Qt, QTimer
from PySide6.QtGui import QAction, QBrush, QCloseEvent, QColor, QIcon
from PySide6.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
    QComboBox,
    QDockWidget,
    QFileDialog,
    QHBoxLayout,
    QInputDialog,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMenu,
    QMenuBar,
    QMessageBox,
    QPushButton,
    QSizePolicy,
    QStatusBar,
    QStackedWidget,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QToolBar,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)
from shiboken6 import isValid as _qt_is_valid

from boardcomposer.domain.grain import grain_allows_rotation
from boardcomposer.export import (
    CutListMeta,
    QuoteMeta,
    build_cut_list,
    build_quote,
    quote_to_pdf,
    render_cut_list,
    solution_to_svg,
)
from boardcomposer.io.bcproj_revisions import (
    export_project_backup,
    latest_revision,
    list_revisions,
)
from studio.export_batch import export_ranked_solutions, write_export_payload
from studio.export_options import ExportOptions, render_export
from dataclasses import replace as dataclass_replace
from studio.board_ids import allocate_unique_board_id, casefolded_board_ids
from studio.branding import app_icon
from studio.commands import (
    AddBoardCommand,
    AddPieceCommand,
    DeleteBoardCommand,
    DeletePieceCommand,
    DuplicateBoardCommand,
    DuplicatePieceCommand,
    EditBoardCommand,
    EditPieceCommand,
    EditProjectKerfCommand,
    EditProjectMetadataCommand,
    ImportBoardsCommand,
    ImportPiecesCommand,
    PlacePieceCommand,
    PromoteOffcutsCommand,
    RenameProjectCommand,
    RotatePieceCommand,
    SuggestGapCommand,
    SwapPiecesCommand,
)
from studio.panel_compatibility import incompatibility_reason
from studio.swap_pieces import swap_block_reason
from studio.suggest_gap import suggest_gap_for_piece
from studio.models import StudioBoard, StudioPiece, StudioPlacement, StudioProject
from studio.offcut_inventory import remnant_studio_boards
from studio.project_serializer import (
    UnsupportedProjectVersionError,
    load_project,
    project_to_dict,
    save_project,
)
from studio.i18n import action_keys, menu_keys, tr
from studio.workspace.board_workspace import BoardWorkspace
from studio.dialogs import (
    AboutDialog,
    BcprojDiffDialog,
    ExportDialog,
    ExplainSolutionDialog,
    ImportBoardsPreviewDialog,
    ImportPiecesPreviewDialog,
    MaterialCatalogDialog,
    NewBoardDialog,
    NewPieceDialog,
    NewProjectDialog,
    PreferencesDialog,
    ProjectKerfDialog,
    ProjectMetadataDialog,
    ProjectTemplatePickerDialog,
    ShortcutsDialog,
    WhatsNewDialog,
)
from studio.dialogs.dialog_chrome import (
    polish_primary_button,
    polish_secondary_button,
    repolish_secondary_buttons,
)
from studio.keyboard_shortcuts import apply_shortcuts, with_native_shortcuts
from studio.project_ids import new_project_id
from studio.board_csv_importer import import_boards_from_rows
from studio.piece_csv_importer import import_pieces_from_rows
from studio.import_headers import (
    BOARD_FIELD_ORDER,
    BOARD_HEADER_ALIASES,
    BOARD_REQUIRED_FIELDS,
    PIECE_FIELD_ORDER,
    PIECE_HEADER_ALIASES,
    PIECE_REQUIRED_FIELDS,
    missing_required_fields,
    resolve_header_map,
    sanitize_header_map,
)
from studio.tabular_file import TabularLoadResult, list_xlsx_sheets, load_tabular_file
from studio.piece_ids import allocate_unique_piece_id, casefolded_piece_ids
from studio.unique_ids import expand_ids_for_quantity, id_taken
from studio.explorer_actions import explorer_context_actions, parse_explorer_role
from studio.dialogs.import_column_mapping_dialog import ImportColumnMappingDialog
from studio.solution_diff import (
    compare_solutions,
    compare_solutions_at_step,
    format_diff_unavailable,
)
from studio.solution_ordering import (
    SORT_LABELS,
    ordered_solution_indexes,
    step_display_index,
)
from studio.solution_thumbnail import DEFAULT_THUMBNAIL_SIZE, solution_thumbnails
from studio.units import (
    format_area,
    format_length,
    format_size,
    normalize_units,
    plan_length_label,
)
from studio.welcome_screen import WelcomeScreen
from studio.timeline import TimelinePanel
from studio.events import catalog as events


def _qbytearray_to_bytes(value: QByteArray) -> bytes:
    """Convert ``QByteArray`` to ``bytes`` for storage / typing stubs."""
    return bytes(value.data())


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self, services):
        super().__init__()
        self.services = services
        self.current_project_path = None
        self._solution_display_indexes: list[int] = []
        self._comparator_sort_by = "ranking"
        self._comparator_complete_only = False
        self._comparator_reference_index: int | None = None
        self._comparator_reference_pinned = False
        self.setWindowTitle("BoardComposer Studio")
        icon = app_icon()
        if not icon.isNull():
            self.setWindowIcon(icon)
        self.resize(1400, 900)

        self._build_menu()
        self._build_toolbar()
        self._build_workspace()
        self._build_panels()
        self._build_statusbar()
        self._factory_window_geometry = _qbytearray_to_bytes(self.saveGeometry())
        self._factory_window_state = _qbytearray_to_bytes(self.saveState())
        self._restore_window_layout()
        self._reload_explorer()
        self._reload_solution_table()
        self.update_window_title()
        self._apply_preferences()

    def _build_menu(self):
        menu = QMenuBar(self)
        self.setMenuBar(menu)

        self._menus = {}
        for key in menu_keys():
            self._menus[key] = menu.addMenu("")

        self._actions = {}
        for key in action_keys():
            self._actions[key] = QAction("", self)

        self._actions["about"].setMenuRole(QAction.MenuRole.AboutRole)
        self._actions["preferences"].setMenuRole(QAction.MenuRole.PreferencesRole)
        self._actions["exit"].setMenuRole(QAction.MenuRole.QuitRole)

        self._recent_menu = self._menus["file"].addMenu("")

        apply_shortcuts(self._actions)

        self._menus["file"].addAction(self._actions["new_project"])
        self._menus["file"].addAction(self._actions["new_from_template"])
        self._menus["file"].addAction(self._actions["new_demo_project"])
        self._menus["file"].addAction(self._actions["show_welcome"])
        self._menus["file"].addSeparator()
        self._menus["file"].addAction(self._actions["open"])
        self._menus["file"].addMenu(self._recent_menu)
        self._menus["file"].addSeparator()
        self._menus["file"].addAction(self._actions["save"])
        self._menus["file"].addAction(self._actions["save_as"])
        self._menus["file"].addAction(self._actions["save_as_template"])
        self._menus["file"].addSeparator()
        self._menus["file"].addAction(self._actions["exit"])

        self._menus["edit"].addAction(self._actions["undo"])
        self._menus["edit"].addAction(self._actions["redo"])
        self._menus["edit"].addSeparator()
        self._menus["edit"].addAction(self._actions["rotate_piece"])
        self._menus["edit"].addAction(self._actions["swap_pieces"])
        self._menus["edit"].addAction(self._actions["suggest_gap"])
        self._menus["edit"].addAction(self._actions["rename_selection"])
        self._menus["edit"].addAction(self._actions["edit_selection"])
        self._menus["edit"].addAction(self._actions["copy_selection_id"])
        self._menus["edit"].addAction(self._actions["copy_piece_size"])
        self._menus["edit"].addAction(self._actions["copy_board_size"])
        self._menus["edit"].addAction(self._actions["copy_board_thickness"])
        self._menus["edit"].addAction(self._actions["copy_board_material"])
        self._menus["edit"].addAction(self._actions["copy_board_utilization"])
        self._menus["edit"].addAction(self._actions["copy_board_free_material"])
        self._menus["edit"].addAction(self._actions["copy_placed_pieces"])
        self._menus["edit"].addAction(self._actions["copy_omitted_pieces"])
        self._menus["edit"].addAction(self._actions["copy_physical_boards"])
        self._menus["edit"].addAction(self._actions["copy_selection_count"])
        self._menus["edit"].addAction(self._actions["copy_zoom"])
        self._menus["edit"].addAction(self._actions["copy_offcuts"])
        self._menus["edit"].addAction(self._actions["copy_solution_index"])
        self._menus["edit"].addAction(self._actions["copy_solution_waste"])
        self._menus["edit"].addAction(self._actions["copy_solution_strategy"])
        self._menus["edit"].addAction(self._actions["copy_solution_pieces"])
        self._menus["edit"].addAction(self._actions["copy_solution_omitted"])
        self._menus["edit"].addAction(self._actions["copy_solution_panels"])
        self._menus["edit"].addAction(self._actions["copy_solution_score"])
        self._menus["edit"].addAction(self._actions["copy_solution_board_waste"])
        self._menus["edit"].addAction(self._actions["copy_solution_length"])
        self._menus["edit"].addAction(self._actions["copy_solution_width"])
        self._menus["edit"].addAction(self._actions["copy_solution_used_area"])
        self._menus["edit"].addAction(self._actions["copy_solution_offcut_area"])
        self._menus["edit"].addAction(self._actions["copy_solution_bounding_area"])
        self._menus["edit"].addAction(self._actions["copy_solution_waste_area"])
        self._menus["edit"].addAction(self._actions["copy_solution_board_waste_area"])
        self._menus["edit"].addAction(self._actions["copy_solution_panel_area"])
        self._menus["edit"].addAction(self._actions["copy_solution_board_utilization"])
        self._menus["edit"].addAction(self._actions["copy_solution_rotated"])
        self._menus["edit"].addAction(self._actions["copy_solution_unrotated"])
        self._menus["edit"].addAction(self._actions["copy_solution_rotated_ratio"])
        self._menus["edit"].addAction(self._actions["copy_solution_unrotated_ratio"])
        self._menus["edit"].addAction(
            self._actions["copy_solution_bounding_utilization"]
        )
        self._menus["edit"].addAction(self._actions["copy_solution_offcut_ratio"])
        self._menus["edit"].addAction(self._actions["copy_solution_waste_score"])
        self._menus["edit"].addAction(
            self._actions["copy_solution_material_usage_score"]
        )
        self._menus["edit"].addAction(self._actions["copy_solution_cuts_score"])
        self._menus["edit"].addAction(self._actions["copy_solution_regularity_score"])
        self._menus["edit"].addAction(self._actions["copy_solution_grain_score"])
        self._menus["edit"].addAction(self._actions["copy_solution_complete"])
        self._menus["edit"].addAction(self._actions["copy_solution_largest_offcut"])
        self._menus["edit"].addAction(self._actions["copy_solution_smallest_offcut"])
        self._menus["edit"].addAction(
            self._actions["copy_solution_largest_offcut_size"]
        )
        self._menus["edit"].addAction(
            self._actions["copy_solution_smallest_offcut_size"]
        )
        self._menus["edit"].addAction(self._actions["copy_solution_mean_offcut"])
        self._menus["edit"].addAction(self._actions["copy_solution_median_offcut"])
        self._menus["edit"].addAction(self._actions["copy_solution_median_offcut_size"])
        self._menus["edit"].addAction(self._actions["copy_solution_mean_offcut_size"])
        self._menus["edit"].addAction(self._actions["copy_solution_offcut_area_span"])
        self._menus["edit"].addAction(
            self._actions["copy_solution_largest_offcut_share"]
        )
        self._menus["edit"].addAction(
            self._actions["copy_solution_smallest_offcut_share"]
        )
        self._menus["edit"].addAction(
            self._actions["copy_solution_largest_offcut_aspect"]
        )
        self._menus["edit"].addAction(
            self._actions["copy_solution_smallest_offcut_aspect"]
        )
        self._menus["edit"].addAction(
            self._actions["copy_solution_median_offcut_aspect"]
        )
        self._menus["edit"].addAction(self._actions["copy_solution_mean_offcut_aspect"])
        self._menus["edit"].addAction(self._actions["copy_solution_offcut_aspect_span"])
        self._menus["edit"].addAction(
            self._actions["copy_solution_offcut_aspect_average"]
        )
        self._menus["edit"].addAction(
            self._actions["copy_solution_offcut_aspect_median"]
        )
        self._menus["edit"].addAction(
            self._actions["copy_solution_offcut_aspect_stddev"]
        )
        self._menus["edit"].addAction(
            self._actions["copy_solution_offcut_aspect_geomean"]
        )
        self._menus["edit"].addAction(self._actions["copy_solution_offcut_aspect_max"])
        self._menus["edit"].addAction(self._actions["copy_inspector"])
        self._menus["edit"].addAction(self._actions["duplicate_piece"])
        self._menus["edit"].addAction(self._actions["delete_piece"])
        self._menus["edit"].addSeparator()
        self._menus["edit"].addAction(self._actions["select_all_pieces"])
        self._menus["edit"].addAction(self._actions["deselect_pieces"])
        self._menus["edit"].addAction(self._actions["invert_selection"])
        self._menus["edit"].addSeparator()
        self._menus["edit"].addAction(self._actions["preferences"])

        self._actions["toggle_grid"].setCheckable(True)
        self._menus["view"].addAction(self._actions["fit_board"])
        self._menus["view"].addAction(self._actions["fit_selection"])
        self._menus["view"].addAction(self._actions["zoom_in"])
        self._menus["view"].addAction(self._actions["zoom_out"])
        self._menus["view"].addAction(self._actions["zoom_100"])
        self._menus["view"].addSeparator()
        self._menus["view"].addAction(self._actions["toggle_grid"])

        self._menus["project"].addAction(self._actions["rename_project"])
        self._menus["project"].addAction(self._actions["edit_project_metadata"])
        self._menus["project"].addAction(self._actions["edit_project_kerf"])
        self._menus["project"].addAction(self._actions["copy_project_kerf"])
        self._menus["project"].addAction(self._actions["material_catalog"])
        self._menus["project"].addAction(self._actions["reveal_project_folder"])
        self._menus["project"].addAction(self._actions["copy_project_path"])
        self._menus["project"].addAction(self._actions["diff_bcproj"])
        self._menus["project"].addAction(self._actions["restore_local_revision"])
        self._menus["project"].addAction(self._actions["export_revision_backup"])
        self._menus["project"].addSeparator()
        self._menus["project"].addAction(self._actions["add_board"])
        self._menus["project"].addAction(self._actions["add_piece"])
        self._menus["project"].addAction(self._actions["import_boards_csv"])
        self._menus["project"].addAction(self._actions["import_pieces_csv"])

        self._menus["generate"].addAction(self._actions["solve_layout"])
        self._menus["generate"].addAction(self._actions["repack_omitted"])
        self._menus["generate"].addAction(self._actions["promote_offcuts"])

        self._menus["compare"].addAction(self._actions["previous_solution"])
        self._menus["compare"].addAction(self._actions["next_solution"])
        self._menus["compare"].addSeparator()
        self._menus["compare"].addAction(self._actions["apply_layout"])

        self._menus["export"].addAction(self._actions["export_selected"])
        self._menus["export"].addAction(self._actions["export_cut_list"])
        self._menus["export"].addAction(self._actions["export_quote"])
        self._menus["export"].addAction(self._actions["export_timeline"])

        self._menus["help"].addAction(self._actions["whats_new"])
        self._menus["help"].addAction(self._actions["explain_solution"])
        self._menus["help"].addAction(self._actions["shortcuts"])
        self._menus["help"].addAction(self._actions["open_docs"])
        self._menus["help"].addSeparator()
        self._menus["help"].addAction(self._actions["about"])

        self._actions["open"].triggered.connect(self._open_project)
        self._actions["save"].triggered.connect(self._save_project)
        self._actions["save_as"].triggered.connect(self._save_project_as)
        self._actions["exit"].triggered.connect(self.close)
        self._actions["clear_recent"].triggered.connect(self._clear_recent_files)
        self._actions["new_project"].triggered.connect(self._new_project)
        self._actions["new_from_template"].triggered.connect(self._new_from_template)
        self._actions["new_demo_project"].triggered.connect(self._new_demo_project)
        self._actions["show_welcome"].triggered.connect(self._show_welcome_screen)
        self._actions["save_as_template"].triggered.connect(self._save_as_template)
        self._actions["rename_project"].triggered.connect(self._rename_project)
        self._actions["edit_project_metadata"].triggered.connect(
            self._edit_project_metadata
        )
        self._actions["edit_project_kerf"].triggered.connect(self._edit_project_kerf)
        self._actions["copy_project_kerf"].triggered.connect(self._copy_project_kerf)
        self._actions["material_catalog"].triggered.connect(self._open_material_catalog)
        self._actions["reveal_project_folder"].triggered.connect(
            self._reveal_project_folder
        )
        self._actions["copy_project_path"].triggered.connect(self._copy_project_path)
        self._actions["diff_bcproj"].triggered.connect(self._diff_bcproj)
        self._actions["restore_local_revision"].triggered.connect(
            self._restore_latest_local_revision
        )
        self._actions["export_revision_backup"].triggered.connect(
            self._export_revision_backup
        )
        self._actions["add_board"].triggered.connect(self._add_board)
        self._actions["add_piece"].triggered.connect(self._add_piece)
        self._actions["import_boards_csv"].triggered.connect(
            self._import_boards_from_csv
        )
        self._actions["import_pieces_csv"].triggered.connect(
            self._import_pieces_from_csv
        )

        self._actions["undo"].triggered.connect(self._undo)
        self._actions["redo"].triggered.connect(self._redo)
        self._actions["rotate_piece"].triggered.connect(self._rotate_selected_piece)
        self._actions["swap_pieces"].triggered.connect(self._swap_selected_pieces)
        self._actions["suggest_gap"].triggered.connect(self._suggest_gap_for_selected)
        self._actions["rename_selection"].triggered.connect(self._rename_selection)
        self._actions["edit_selection"].triggered.connect(self._edit_selection)
        self._actions["copy_selection_id"].triggered.connect(self._copy_selection_id)
        self._actions["copy_piece_size"].triggered.connect(self._copy_piece_size)
        self._actions["copy_board_size"].triggered.connect(self._copy_board_size)
        self._actions["copy_board_thickness"].triggered.connect(
            self._copy_board_thickness
        )
        self._actions["copy_board_material"].triggered.connect(
            self._copy_board_material
        )
        self._actions["copy_board_utilization"].triggered.connect(
            self._copy_board_utilization
        )
        self._actions["copy_board_free_material"].triggered.connect(
            self._copy_board_free_material
        )
        self._actions["copy_placed_pieces"].triggered.connect(self._copy_placed_pieces)
        self._actions["copy_omitted_pieces"].triggered.connect(
            self._copy_omitted_pieces
        )
        self._actions["copy_physical_boards"].triggered.connect(
            self._copy_physical_boards
        )
        self._actions["copy_selection_count"].triggered.connect(
            self._copy_selection_count
        )
        self._actions["copy_zoom"].triggered.connect(self._copy_zoom)
        self._actions["copy_offcuts"].triggered.connect(self._copy_offcuts)
        self._actions["copy_solution_index"].triggered.connect(
            self._copy_solution_index
        )
        self._actions["copy_solution_waste"].triggered.connect(
            self._copy_solution_waste
        )
        self._actions["copy_solution_strategy"].triggered.connect(
            self._copy_solution_strategy
        )
        self._actions["copy_solution_pieces"].triggered.connect(
            self._copy_solution_pieces
        )
        self._actions["copy_solution_omitted"].triggered.connect(
            self._copy_solution_omitted
        )
        self._actions["copy_solution_panels"].triggered.connect(
            self._copy_solution_panels
        )
        self._actions["copy_solution_score"].triggered.connect(
            self._copy_solution_score
        )
        self._actions["copy_solution_board_waste"].triggered.connect(
            self._copy_solution_board_waste
        )
        self._actions["copy_solution_length"].triggered.connect(
            self._copy_solution_length
        )
        self._actions["copy_solution_width"].triggered.connect(
            self._copy_solution_width
        )
        self._actions["copy_solution_used_area"].triggered.connect(
            self._copy_solution_used_area
        )
        self._actions["copy_solution_offcut_area"].triggered.connect(
            self._copy_solution_offcut_area
        )
        self._actions["copy_solution_bounding_area"].triggered.connect(
            self._copy_solution_bounding_area
        )
        self._actions["copy_solution_waste_area"].triggered.connect(
            self._copy_solution_waste_area
        )
        self._actions["copy_solution_board_waste_area"].triggered.connect(
            self._copy_solution_board_waste_area
        )
        self._actions["copy_solution_panel_area"].triggered.connect(
            self._copy_solution_panel_area
        )
        self._actions["copy_solution_board_utilization"].triggered.connect(
            self._copy_solution_board_utilization
        )
        self._actions["copy_solution_rotated"].triggered.connect(
            self._copy_solution_rotated
        )
        self._actions["copy_solution_unrotated"].triggered.connect(
            self._copy_solution_unrotated
        )
        self._actions["copy_solution_rotated_ratio"].triggered.connect(
            self._copy_solution_rotated_ratio
        )
        self._actions["copy_solution_unrotated_ratio"].triggered.connect(
            self._copy_solution_unrotated_ratio
        )
        self._actions["copy_solution_bounding_utilization"].triggered.connect(
            self._copy_solution_bounding_utilization
        )
        self._actions["copy_solution_offcut_ratio"].triggered.connect(
            self._copy_solution_offcut_ratio
        )
        self._actions["copy_solution_waste_score"].triggered.connect(
            self._copy_solution_waste_score
        )
        self._actions["copy_solution_material_usage_score"].triggered.connect(
            self._copy_solution_material_usage_score
        )
        self._actions["copy_solution_cuts_score"].triggered.connect(
            self._copy_solution_cuts_score
        )
        self._actions["copy_solution_regularity_score"].triggered.connect(
            self._copy_solution_regularity_score
        )
        self._actions["copy_solution_grain_score"].triggered.connect(
            self._copy_solution_grain_score
        )
        self._actions["copy_solution_complete"].triggered.connect(
            self._copy_solution_complete
        )
        self._actions["copy_solution_largest_offcut"].triggered.connect(
            self._copy_solution_largest_offcut
        )
        self._actions["copy_solution_smallest_offcut"].triggered.connect(
            self._copy_solution_smallest_offcut
        )
        self._actions["copy_solution_largest_offcut_size"].triggered.connect(
            self._copy_solution_largest_offcut_size
        )
        self._actions["copy_solution_smallest_offcut_size"].triggered.connect(
            self._copy_solution_smallest_offcut_size
        )
        self._actions["copy_solution_mean_offcut"].triggered.connect(
            self._copy_solution_mean_offcut
        )
        self._actions["copy_solution_median_offcut"].triggered.connect(
            self._copy_solution_median_offcut
        )
        self._actions["copy_solution_median_offcut_size"].triggered.connect(
            self._copy_solution_median_offcut_size
        )
        self._actions["copy_solution_mean_offcut_size"].triggered.connect(
            self._copy_solution_mean_offcut_size
        )
        self._actions["copy_solution_offcut_area_span"].triggered.connect(
            self._copy_solution_offcut_area_span
        )
        self._actions["copy_solution_largest_offcut_share"].triggered.connect(
            self._copy_solution_largest_offcut_share
        )
        self._actions["copy_solution_smallest_offcut_share"].triggered.connect(
            self._copy_solution_smallest_offcut_share
        )
        self._actions["copy_solution_largest_offcut_aspect"].triggered.connect(
            self._copy_solution_largest_offcut_aspect
        )
        self._actions["copy_solution_smallest_offcut_aspect"].triggered.connect(
            self._copy_solution_smallest_offcut_aspect
        )
        self._actions["copy_solution_median_offcut_aspect"].triggered.connect(
            self._copy_solution_median_offcut_aspect
        )
        self._actions["copy_solution_mean_offcut_aspect"].triggered.connect(
            self._copy_solution_mean_offcut_aspect
        )
        self._actions["copy_solution_offcut_aspect_span"].triggered.connect(
            self._copy_solution_offcut_aspect_span
        )
        self._actions["copy_solution_offcut_aspect_average"].triggered.connect(
            self._copy_solution_offcut_aspect_average
        )
        self._actions["copy_solution_offcut_aspect_median"].triggered.connect(
            self._copy_solution_offcut_aspect_median
        )
        self._actions["copy_solution_offcut_aspect_stddev"].triggered.connect(
            self._copy_solution_offcut_aspect_stddev
        )
        self._actions["copy_solution_offcut_aspect_geomean"].triggered.connect(
            self._copy_solution_offcut_aspect_geomean
        )
        self._actions["copy_solution_offcut_aspect_max"].triggered.connect(
            self._copy_solution_offcut_aspect_max
        )
        self._actions["copy_inspector"].triggered.connect(self._copy_inspector)
        self._actions["duplicate_piece"].triggered.connect(
            self._duplicate_selected_piece
        )
        self._actions["delete_piece"].triggered.connect(self._delete_selected_piece)
        self._actions["select_all_pieces"].triggered.connect(self._select_all_pieces)
        self._actions["deselect_pieces"].triggered.connect(self._deselect_pieces)
        self._actions["invert_selection"].triggered.connect(self._invert_selection)
        self._actions["preferences"].triggered.connect(self._open_preferences)
        self._actions["fit_board"].triggered.connect(self._fit_board)
        self._actions["fit_selection"].triggered.connect(self._fit_selection)
        self._actions["zoom_in"].triggered.connect(self._zoom_in)
        self._actions["zoom_out"].triggered.connect(self._zoom_out)
        self._actions["zoom_100"].triggered.connect(self._zoom_100)
        self._actions["toggle_grid"].toggled.connect(self._toggle_grid)
        self._actions["reset_window_layout"].triggered.connect(
            self._reset_window_layout
        )
        self._actions["solve_layout"].triggered.connect(self._solve_layout)
        self._actions["repack_omitted"].triggered.connect(self._repack_omitted)
        self._actions["promote_offcuts"].triggered.connect(self._promote_offcuts)
        self._actions["previous_solution"].triggered.connect(
            self._previous_layout_solution
        )
        self._actions["next_solution"].triggered.connect(self._next_layout_solution)
        self._actions["apply_layout"].triggered.connect(self._apply_layout)
        self._actions["export_selected"].triggered.connect(
            self._export_selected_solution
        )
        self._actions["export_cut_list"].triggered.connect(self._export_cut_list)
        self._actions["export_quote"].triggered.connect(self._export_quote)
        self._actions["export_timeline"].triggered.connect(
            self._export_timeline_history
        )
        self._actions["whats_new"].triggered.connect(self._show_whats_new)
        self._actions["explain_solution"].triggered.connect(self._show_explain_solution)
        self._actions["shortcuts"].triggered.connect(self._show_shortcuts)
        self._actions["open_docs"].triggered.connect(self._open_documentation)
        self._actions["about"].triggered.connect(self._show_about)

        self._reload_recent_files_menu()

    def _build_toolbar(self) -> None:
        """Primary toolbar reusing existing menu actions (SCR-002)."""
        toolbar = QToolBar(self._tr("toolbar.main"), self)
        toolbar.setObjectName("mainToolbar")
        toolbar.setMovable(False)
        toolbar.setFloatable(False)
        toolbar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextOnly)

        for key in ("new_project", "open", "save"):
            toolbar.addAction(self._actions[key])
        toolbar.addSeparator()
        for key in ("undo", "redo"):
            toolbar.addAction(self._actions[key])
        toolbar.addSeparator()
        for key in (
            "fit_board",
            "fit_selection",
            "zoom_in",
            "zoom_out",
            "zoom_100",
            "toggle_grid",
        ):
            toolbar.addAction(self._actions[key])
        toolbar.addSeparator()
        toolbar.addAction(self._actions["solve_layout"])
        toolbar.addAction(self._actions["repack_omitted"])
        toolbar.addAction(self._actions["promote_offcuts"])
        toolbar.addSeparator()
        for key in ("previous_solution", "next_solution", "apply_layout"):
            toolbar.addAction(self._actions[key])
        toolbar.addSeparator()
        toolbar.addAction(self._actions["export_selected"])

        self.addToolBar(Qt.ToolBarArea.TopToolBarArea, toolbar)
        self._toolbar = toolbar

        self._menus["view"].addSeparator()
        self._toolbar_toggle = toolbar.toggleViewAction()
        self._toolbar_toggle.setText(self._tr("action.toggle_toolbar"))
        self._actions["toggle_toolbar"] = self._toolbar_toggle
        apply_shortcuts(self._actions)
        self._toolbar_toggle.toggled.connect(self._on_toolbar_toggled)
        self._sync_toolbar_toggle_tip()
        self._menus["view"].addAction(self._toolbar_toggle)

    def _on_toolbar_toggled(self, checked: bool) -> None:
        """Announce toolbar visibility changes in the status bar."""
        if not _qt_is_valid(self):
            return
        self._sync_toolbar_toggle_tip()
        self._status(
            "status.toolbar_shown" if checked else "status.toolbar_hidden",
        )

    def _sync_toolbar_toggle_tip(self) -> None:
        """Tip Mostrar/Ocultar según visibilidad de la barra principal."""
        action = getattr(self, "_toolbar_toggle", None)
        if action is None or not _qt_is_valid(action):
            return
        tip_key = (
            "tip.toggle_toolbar_hide"
            if action.isChecked()
            else "tip.toggle_toolbar_show"
        )
        tip = self._tr(tip_key)
        if tip == tip_key:
            tip = self._tr("tip.toggle_toolbar")
        action.setStatusTip(with_native_shortcuts(tip) if tip else "")

    def _build_workspace(self):
        self.workspace = BoardWorkspace(self.services)
        self.workspace.add_board_requested.connect(self._add_board)
        self.workspace.add_piece_requested.connect(self._add_piece)
        self.workspace.import_boards_requested.connect(self._import_boards_from_csv)
        self.workspace.import_pieces_requested.connect(self._import_pieces_from_csv)
        self.workspace.rotate_requested.connect(self._rotate_selected_piece)
        self.workspace.selection_or_focus_changed.connect(self._sync_view_actions)
        self.workspace.selection_or_focus_changed.connect(
            self._sync_edit_selection_actions
        )
        self.workspace.selection_or_focus_changed.connect(
            self._update_board_thickness_status
        )
        self.workspace.selection_or_focus_changed.connect(
            self._update_board_material_status
        )
        self.workspace.selection_or_focus_changed.connect(
            self._update_board_utilization_status
        )
        # Ensure Edit→Rotar / R is available while the canvas has focus.
        self.workspace.addAction(self._actions["rotate_piece"])
        self.workspace.addAction(self._actions["swap_pieces"])
        self.workspace.addAction(self._actions["suggest_gap"])
        self.welcome = WelcomeScreen()
        self.welcome.new_project_requested.connect(self._new_project)
        self.welcome.open_project_requested.connect(self._open_project)
        self.welcome.open_recent_requested.connect(self._open_recent_project)
        self.welcome.clear_recent_requested.connect(self._clear_recent_files)
        self.welcome.remove_recent_requested.connect(self._remove_recent_file)
        self.welcome.pin_recent_requested.connect(self._toggle_pin_recent_file)
        self.welcome.reveal_recent_requested.connect(self._reveal_recent_file)
        self.welcome.import_pieces_requested.connect(self._import_pieces_from_csv)
        self.welcome.preferences_requested.connect(self._open_preferences)
        self.welcome.demo_project_requested.connect(self._new_demo_project)
        self.welcome.from_template_requested.connect(self._new_from_template)
        self.welcome.docs_requested.connect(self._open_documentation)
        self.welcome.whats_new_requested.connect(self._show_whats_new)
        self.welcome.shortcuts_requested.connect(self._show_shortcuts)
        self.welcome.about_requested.connect(self._show_about)

        self._central_stack = QStackedWidget()
        self._central_stack.setSizePolicy(
            QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored
        )
        self._central_stack.addWidget(self.welcome)
        self._central_stack.addWidget(self.workspace)
        self.setCentralWidget(self._central_stack)
        self._show_welcome_screen()

    def _show_welcome_screen(self) -> None:
        if self._central_stack.currentWidget() is self.welcome:
            self._status("status.already_on_welcome")
            self._sync_welcome_action()
            return
        self.welcome.set_recent_files(
            self.services.recent_files.existing_ordered_files(),
            pinned=list(self.services.recent_files.pinned),
        )
        self._sync_template_actions()
        self._central_stack.setCurrentWidget(self.welcome)
        self._sync_welcome_action()
        self._status("status.welcome", 2000)

    def _show_workspace(self) -> None:
        self._central_stack.setCurrentWidget(self.workspace)
        self._sync_welcome_action()
        self._emit(events.WORKSPACE_OPENED)

    def _sync_welcome_action(self) -> None:
        """Disable «Pantalla de inicio» while already on Welcome."""
        action = self._actions.get("show_welcome")
        if action is None or not hasattr(self, "welcome"):
            return
        on_welcome = self._central_stack.currentWidget() is self.welcome
        action.setEnabled(not on_welcome)
        action.setStatusTip(
            self._tr("status.already_on_welcome")
            if on_welcome
            else with_native_shortcuts(self._tr("tip.show_welcome"))
        )

    def _build_panels(self):
        self.explorer = QTreeWidget()
        self.explorer.setHeaderHidden(True)
        # Stretch the single column to the dock width so item hit-rects stay
        # inside the viewport (resizeColumnToContents made labels wider than
        # a narrow dock and broke selection clicks under offscreen CI).
        self.explorer.header().setStretchLastSection(True)
        # Keep items stable: expand-on-double-click fights leaf activation.
        self.explorer.setExpandsOnDoubleClick(False)
        self.explorer.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.explorer.itemSelectionChanged.connect(self._on_explorer_selection_changed)
        self.explorer.itemSelectionChanged.connect(self._sync_edit_selection_actions)
        # Prefer activated (double-click or Enter) over double-clicked alone.
        self.explorer.itemActivated.connect(self._on_explorer_item_activated)
        self.explorer.customContextMenuRequested.connect(self._on_explorer_context_menu)

        self.explorer_dock = QDockWidget("", self)
        self.explorer_dock.setObjectName("explorerDock")
        self.explorer_dock.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea)
        self.explorer_dock.setWidget(self.explorer)
        self.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.explorer_dock)

        self.inspector = QTextEdit()
        self.inspector.setObjectName("inspectorPanel")
        self.inspector.setReadOnly(True)
        self.inspector.textChanged.connect(self._sync_copy_inspector_action)
        self._sync_copy_inspector_action()

        self.inspector_dock = QDockWidget("", self)
        self.inspector_dock.setObjectName("inspectorDock")
        self.inspector_dock.setAllowedAreas(Qt.DockWidgetArea.RightDockWidgetArea)
        self.inspector_dock.setWidget(self.inspector)
        self.addDockWidget(
            Qt.DockWidgetArea.RightDockWidgetArea,
            self.inspector_dock,
        )

        self.console = TimelinePanel(
            self.services.timeline,
            language=self._ui_language(),
        )
        self.console.replay_step_changed.connect(self._on_timeline_replay_step)
        self.console.phase_step_changed.connect(self._on_timeline_phase_step)
        self.console.entry_selected.connect(self._on_timeline_entry_selected)
        self.console.export_requested.connect(self._export_timeline_history)
        self.console.filters_changed.connect(self._on_timeline_filters_changed)
        self.console.status_requested.connect(self._on_timeline_status_requested)
        self.services.timeline.add_changed_listener(self._sync_timeline_actions)
        prefs = self.services.preferences.current
        self.console.set_replay_mode(prefs.timeline_replay_mode)
        self.console.set_replay_interval_ms(prefs.timeline_replay_interval_ms)
        self.console.set_follow_latest(prefs.timeline_follow_latest)
        self.console.set_filters(
            event_name=prefs.timeline_event_filter,
            algorithm=prefs.timeline_algorithm_filter,
            period_seconds=prefs.timeline_period_seconds,
        )
        self._sync_timeline_actions()

        self.console_dock = QDockWidget("", self)
        self.console_dock.setObjectName("timelineDock")
        self.console_dock.setAllowedAreas(Qt.DockWidgetArea.BottomDockWidgetArea)
        self.console_dock.setWidget(self.console)

        self.addDockWidget(
            Qt.DockWidgetArea.BottomDockWidgetArea,
            self.console_dock,
        )

        self.solutions_table = QTableWidget()
        self.solutions_table.setColumnCount(8)
        self.solutions_table.cellDoubleClicked.connect(
            self._on_solution_table_double_clicked
        )
        self.solutions_table.cellClicked.connect(
            lambda row, column: self._select_solution_from_table(row)
        )

        self.comparator_sort = QComboBox()
        self.comparator_sort.currentIndexChanged.connect(
            self._on_comparator_sort_changed
        )

        self.comparator_complete_only = QCheckBox()
        self.comparator_complete_only.toggled.connect(
            self._on_comparator_filter_toggled
        )

        controls = QHBoxLayout()
        self.comparator_sort_label = QLabel()
        controls.addWidget(self.comparator_sort_label)
        controls.addWidget(self.comparator_sort)
        controls.addWidget(self.comparator_complete_only)
        controls.addStretch(1)

        self.pin_reference_button = polish_secondary_button(QPushButton())
        self.pin_reference_button.clicked.connect(self._pin_selected_as_reference)
        controls.addWidget(self.pin_reference_button)

        self.solutions_outdated_row = QWidget()
        outdated_row = QHBoxLayout(self.solutions_outdated_row)
        outdated_row.setContentsMargins(0, 0, 0, 0)
        outdated_row.setSpacing(8)
        self.solutions_outdated_banner = QLabel()
        self.solutions_outdated_banner.setWordWrap(True)
        self.solutions_outdated_banner.setObjectName("solutionsOutdatedBanner")
        outdated_row.addWidget(self.solutions_outdated_banner, stretch=1)
        self.solutions_outdated_recalculate = polish_primary_button(
            QPushButton(),
            min_height=36,
        )
        self.solutions_outdated_recalculate.clicked.connect(self._solve_layout)
        outdated_row.addWidget(self.solutions_outdated_recalculate)
        self.solutions_outdated_row.hide()

        self.solution_thumbnails = QListWidget()
        self.solution_thumbnails.setViewMode(QListWidget.ViewMode.IconMode)
        self.solution_thumbnails.setFlow(QListWidget.Flow.LeftToRight)
        self.solution_thumbnails.setWrapping(False)
        self.solution_thumbnails.setResizeMode(QListWidget.ResizeMode.Adjust)
        self.solution_thumbnails.setMovement(QListWidget.Movement.Static)
        self.solution_thumbnails.setIconSize(DEFAULT_THUMBNAIL_SIZE)
        self.solution_thumbnails.setSpacing(8)
        self.solution_thumbnails.setMaximumHeight(DEFAULT_THUMBNAIL_SIZE.height() + 48)
        self.solution_thumbnails.setSelectionMode(
            QAbstractItemView.SelectionMode.SingleSelection
        )
        self.solution_thumbnails.itemClicked.connect(
            self._on_solution_thumbnail_clicked
        )

        self.solution_differences = QTextEdit()
        self.solution_differences.setReadOnly(True)
        self.solution_differences.setMaximumHeight(140)

        comparator_panel = QWidget()
        comparator_layout = QVBoxLayout(comparator_panel)
        comparator_layout.setContentsMargins(0, 0, 0, 0)
        comparator_layout.addWidget(self.solutions_outdated_row)
        comparator_layout.addLayout(controls)
        comparator_layout.addWidget(self.solution_thumbnails)
        comparator_layout.addWidget(self.solutions_table)
        self.comparator_diff_label = QLabel()
        comparator_layout.addWidget(self.comparator_diff_label)
        comparator_layout.addWidget(self.solution_differences)

        self.solutions_dock = QDockWidget("", self)
        self.solutions_dock.setObjectName("comparatorDock")
        self.solutions_dock.setAllowedAreas(Qt.DockWidgetArea.BottomDockWidgetArea)
        self.solutions_dock.setWidget(comparator_panel)
        self.addDockWidget(
            Qt.DockWidgetArea.BottomDockWidgetArea,
            self.solutions_dock,
        )
        # tabify only after both docks are added — otherwise Qt 6.11/macOS
        # can leave a dangling dock layout and SIGSEGV on raise_().
        self.tabifyDockWidget(self.console_dock, self.solutions_dock)
        self._raise_dock(self.console_dock)

        self._menus["view"].addSeparator()
        self._dock_toggles = {
            "explorer": self.explorer_dock.toggleViewAction(),
            "inspector": self.inspector_dock.toggleViewAction(),
            "timeline": self.console_dock.toggleViewAction(),
            "comparator": self.solutions_dock.toggleViewAction(),
        }
        for key, action in self._dock_toggles.items():
            action.setText(self._tr(f"dock.{key}"))
            tip_key = f"tip.toggle_{key}"
            tip = self._tr(tip_key)
            action.setStatusTip(with_native_shortcuts(tip) if tip != tip_key else "")
            action.toggled.connect(
                lambda checked, dock_key=key: self._on_dock_toggled(dock_key, checked)
            )
            self._menus["view"].addAction(action)
        self._actions["toggle_explorer"] = self._dock_toggles["explorer"]
        self._actions["toggle_inspector"] = self._dock_toggles["inspector"]
        self._actions["toggle_timeline"] = self._dock_toggles["timeline"]
        self._actions["toggle_comparator"] = self._dock_toggles["comparator"]
        apply_shortcuts(self._actions)
        self._sync_dock_toggle_tips()

        self._menus["view"].addSeparator()
        self._menus["view"].addAction(self._actions["reset_window_layout"])

        self.clear_inspector()

    def _on_dock_toggled(self, key: str, checked: bool) -> None:
        """Announce dock visibility changes in the status bar."""
        if not _qt_is_valid(self):
            return
        self._sync_dock_toggle_tips()
        name = self._tr(f"dock.{key}")
        self._status(
            "status.dock_shown" if checked else "status.dock_hidden",
            name=name,
        )

    def _sync_dock_toggle_tips(self) -> None:
        """Tip Mostrar/Ocultar según visibilidad actual de cada dock."""
        if not _qt_is_valid(self):
            return
        toggles = getattr(self, "_dock_toggles", None)
        if not toggles:
            return
        for key, action in toggles.items():
            if not _qt_is_valid(action):
                continue
            visible = action.isChecked()
            tip_key = f"tip.toggle_{key}_{'hide' if visible else 'show'}"
            tip = self._tr(tip_key)
            if tip == tip_key:
                tip = self._tr(f"tip.toggle_{key}")
            action.setStatusTip(with_native_shortcuts(tip) if tip else "")

    def _build_statusbar(self):
        status = QStatusBar(self)
        status.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed)
        self.setStatusBar(status)
        self._project_path_label = QLabel()
        self._project_path_label.setObjectName("statusProjectPath")
        self._project_path_label.installEventFilter(self)
        self._placed_label = QLabel()
        self._placed_label.setObjectName("statusPlacedPieces")
        self._placed_label_armed = False
        self._placed_label.installEventFilter(self)
        self._omitted_label = QLabel()
        self._omitted_label.setObjectName("statusOmittedPieces")
        self._omitted_label_armed = False
        self._omitted_label.installEventFilter(self)
        self._boards_label = QLabel()
        self._boards_label.setObjectName("statusPhysicalBoards")
        self._boards_label_armed = False
        self._boards_label.installEventFilter(self)
        self._board_thickness_label = QLabel()
        self._board_thickness_label.setObjectName("statusBoardThickness")
        self._board_thickness_label_armed = False
        self._board_thickness_label.installEventFilter(self)
        self._board_material_label = QLabel()
        self._board_material_label.setObjectName("statusBoardMaterial")
        self._board_material_label_armed = False
        self._board_material_label.installEventFilter(self)
        self._board_utilization_label = QLabel()
        self._board_utilization_label.setObjectName("statusBoardUtilization")
        self._board_utilization_label_armed = False
        self._board_utilization_label.installEventFilter(self)
        self._board_free_material_label = QLabel()
        self._board_free_material_label.setObjectName("statusBoardFreeMaterial")
        self._board_free_material_label_armed = False
        self._board_free_material_label.installEventFilter(self)
        self._solution_label = QLabel()
        self._solution_label.setObjectName("statusSolution")
        self._solution_label_armed = False
        self._solution_label.installEventFilter(self)
        self._solution_waste_label = QLabel()
        self._solution_waste_label.setObjectName("statusSolutionWaste")
        self._solution_waste_label_armed = False
        self._solution_waste_label.installEventFilter(self)
        self._solution_strategy_label = QLabel()
        self._solution_strategy_label.setObjectName("statusSolutionStrategy")
        self._solution_strategy_label_armed = False
        self._solution_strategy_label.installEventFilter(self)
        self._solution_pieces_label = QLabel()
        self._solution_pieces_label.setObjectName("statusSolutionPieces")
        self._solution_pieces_label_armed = False
        self._solution_pieces_label.installEventFilter(self)
        self._solution_omitted_label = QLabel()
        self._solution_omitted_label.setObjectName("statusSolutionOmitted")
        self._solution_omitted_label_armed = False
        self._solution_omitted_label.installEventFilter(self)
        self._solution_panels_label = QLabel()
        self._solution_panels_label.setObjectName("statusSolutionPanels")
        self._solution_panels_label_armed = False
        self._solution_panels_label.installEventFilter(self)
        self._solution_score_label = QLabel()
        self._solution_score_label.setObjectName("statusSolutionScore")
        self._solution_score_label_armed = False
        self._solution_score_label.installEventFilter(self)
        self._solution_board_waste_label = QLabel()
        self._solution_board_waste_label.setObjectName("statusSolutionBoardWaste")
        self._solution_board_waste_label_armed = False
        self._solution_board_waste_label.installEventFilter(self)
        self._solution_length_label = QLabel()
        self._solution_length_label.setObjectName("statusSolutionLength")
        self._solution_length_label_armed = False
        self._solution_length_label.installEventFilter(self)
        self._solution_width_label = QLabel()
        self._solution_width_label.setObjectName("statusSolutionWidth")
        self._solution_width_label_armed = False
        self._solution_width_label.installEventFilter(self)
        self._solution_used_area_label = QLabel()
        self._solution_used_area_label.setObjectName("statusSolutionUsedArea")
        self._solution_used_area_label_armed = False
        self._solution_used_area_label.installEventFilter(self)
        self._solution_offcut_area_label = QLabel()
        self._solution_offcut_area_label.setObjectName("statusSolutionOffcutArea")
        self._solution_offcut_area_label_armed = False
        self._solution_offcut_area_label.installEventFilter(self)
        self._solution_bounding_area_label = QLabel()
        self._solution_bounding_area_label.setObjectName("statusSolutionBoundingArea")
        self._solution_bounding_area_label_armed = False
        self._solution_bounding_area_label.installEventFilter(self)
        self._solution_waste_area_label = QLabel()
        self._solution_waste_area_label.setObjectName("statusSolutionWasteArea")
        self._solution_waste_area_label_armed = False
        self._solution_waste_area_label.installEventFilter(self)
        self._solution_board_waste_area_label = QLabel()
        self._solution_board_waste_area_label.setObjectName(
            "statusSolutionBoardWasteArea"
        )
        self._solution_board_waste_area_label_armed = False
        self._solution_board_waste_area_label.installEventFilter(self)
        self._solution_panel_area_label = QLabel()
        self._solution_panel_area_label.setObjectName("statusSolutionPanelArea")
        self._solution_panel_area_label_armed = False
        self._solution_panel_area_label.installEventFilter(self)
        self._solution_board_utilization_label = QLabel()
        self._solution_board_utilization_label.setObjectName(
            "statusSolutionBoardUtilization"
        )
        self._solution_board_utilization_label_armed = False
        self._solution_board_utilization_label.installEventFilter(self)
        self._solution_rotated_label = QLabel()
        self._solution_rotated_label.setObjectName("statusSolutionRotated")
        self._solution_rotated_label_armed = False
        self._solution_rotated_label.installEventFilter(self)
        self._solution_unrotated_label = QLabel()
        self._solution_unrotated_label.setObjectName("statusSolutionUnrotated")
        self._solution_unrotated_label_armed = False
        self._solution_unrotated_label.installEventFilter(self)
        self._solution_rotated_ratio_label = QLabel()
        self._solution_rotated_ratio_label.setObjectName("statusSolutionRotatedRatio")
        self._solution_rotated_ratio_label_armed = False
        self._solution_rotated_ratio_label.installEventFilter(self)
        self._solution_unrotated_ratio_label = QLabel()
        self._solution_unrotated_ratio_label.setObjectName(
            "statusSolutionUnrotatedRatio"
        )
        self._solution_unrotated_ratio_label_armed = False
        self._solution_unrotated_ratio_label.installEventFilter(self)
        self._solution_bounding_utilization_label = QLabel()
        self._solution_bounding_utilization_label.setObjectName(
            "statusSolutionBoundingUtilization"
        )
        self._solution_bounding_utilization_label_armed = False
        self._solution_bounding_utilization_label.installEventFilter(self)
        self._solution_offcut_ratio_label = QLabel()
        self._solution_offcut_ratio_label.setObjectName("statusSolutionOffcutRatio")
        self._solution_offcut_ratio_label_armed = False
        self._solution_offcut_ratio_label.installEventFilter(self)
        self._solution_waste_score_label = QLabel()
        self._solution_waste_score_label.setObjectName("statusSolutionWasteScore")
        self._solution_waste_score_label_armed = False
        self._solution_waste_score_label.installEventFilter(self)
        self._solution_material_usage_score_label = QLabel()
        self._solution_material_usage_score_label.setObjectName(
            "statusSolutionMaterialUsageScore"
        )
        self._solution_material_usage_score_label_armed = False
        self._solution_material_usage_score_label.installEventFilter(self)
        self._solution_cuts_score_label = QLabel()
        self._solution_cuts_score_label.setObjectName("statusSolutionCutsScore")
        self._solution_cuts_score_label_armed = False
        self._solution_cuts_score_label.installEventFilter(self)
        self._solution_regularity_score_label = QLabel()
        self._solution_regularity_score_label.setObjectName(
            "statusSolutionRegularityScore"
        )
        self._solution_regularity_score_label_armed = False
        self._solution_regularity_score_label.installEventFilter(self)
        self._solution_grain_score_label = QLabel()
        self._solution_grain_score_label.setObjectName("statusSolutionGrainScore")
        self._solution_grain_score_label_armed = False
        self._solution_grain_score_label.installEventFilter(self)
        self._solution_complete_label = QLabel()
        self._solution_complete_label.setObjectName("statusSolutionComplete")
        self._solution_complete_label_armed = False
        self._solution_complete_label.installEventFilter(self)
        self._solution_largest_offcut_label = QLabel()
        self._solution_largest_offcut_label.setObjectName("statusSolutionLargestOffcut")
        self._solution_largest_offcut_label_armed = False
        self._solution_largest_offcut_label.installEventFilter(self)
        self._solution_smallest_offcut_label = QLabel()
        self._solution_smallest_offcut_label.setObjectName(
            "statusSolutionSmallestOffcut"
        )
        self._solution_smallest_offcut_label_armed = False
        self._solution_smallest_offcut_label.installEventFilter(self)
        self._solution_largest_offcut_size_label = QLabel()
        self._solution_largest_offcut_size_label.setObjectName(
            "statusSolutionLargestOffcutSize"
        )
        self._solution_largest_offcut_size_label_armed = False
        self._solution_largest_offcut_size_label.installEventFilter(self)
        self._solution_smallest_offcut_size_label = QLabel()
        self._solution_smallest_offcut_size_label.setObjectName(
            "statusSolutionSmallestOffcutSize"
        )
        self._solution_smallest_offcut_size_label_armed = False
        self._solution_smallest_offcut_size_label.installEventFilter(self)
        self._solution_mean_offcut_label = QLabel()
        self._solution_mean_offcut_label.setObjectName("statusSolutionMeanOffcut")
        self._solution_mean_offcut_label_armed = False
        self._solution_mean_offcut_label.installEventFilter(self)
        self._solution_median_offcut_label = QLabel()
        self._solution_median_offcut_label.setObjectName("statusSolutionMedianOffcut")
        self._solution_median_offcut_label_armed = False
        self._solution_median_offcut_label.installEventFilter(self)
        self._solution_median_offcut_size_label = QLabel()
        self._solution_median_offcut_size_label.setObjectName(
            "statusSolutionMedianOffcutSize"
        )
        self._solution_median_offcut_size_label_armed = False
        self._solution_median_offcut_size_label.installEventFilter(self)
        self._solution_mean_offcut_size_label = QLabel()
        self._solution_mean_offcut_size_label.setObjectName(
            "statusSolutionMeanOffcutSize"
        )
        self._solution_mean_offcut_size_label_armed = False
        self._solution_mean_offcut_size_label.installEventFilter(self)
        self._solution_offcut_area_span_label = QLabel()
        self._solution_offcut_area_span_label.setObjectName(
            "statusSolutionOffcutAreaSpan"
        )
        self._solution_offcut_area_span_label_armed = False
        self._solution_offcut_area_span_label.installEventFilter(self)
        self._solution_largest_offcut_share_label = QLabel()
        self._solution_largest_offcut_share_label.setObjectName(
            "statusSolutionLargestOffcutShare"
        )
        self._solution_largest_offcut_share_label_armed = False
        self._solution_largest_offcut_share_label.installEventFilter(self)
        self._solution_smallest_offcut_share_label = QLabel()
        self._solution_smallest_offcut_share_label.setObjectName(
            "statusSolutionSmallestOffcutShare"
        )
        self._solution_smallest_offcut_share_label_armed = False
        self._solution_smallest_offcut_share_label.installEventFilter(self)
        self._solution_largest_offcut_aspect_label = QLabel()
        self._solution_largest_offcut_aspect_label.setObjectName(
            "statusSolutionLargestOffcutAspect"
        )
        self._solution_largest_offcut_aspect_label_armed = False
        self._solution_largest_offcut_aspect_label.installEventFilter(self)
        self._solution_smallest_offcut_aspect_label = QLabel()
        self._solution_smallest_offcut_aspect_label.setObjectName(
            "statusSolutionSmallestOffcutAspect"
        )
        self._solution_smallest_offcut_aspect_label_armed = False
        self._solution_smallest_offcut_aspect_label.installEventFilter(self)
        self._solution_median_offcut_aspect_label = QLabel()
        self._solution_median_offcut_aspect_label.setObjectName(
            "statusSolutionMedianOffcutAspect"
        )
        self._solution_median_offcut_aspect_label_armed = False
        self._solution_median_offcut_aspect_label.installEventFilter(self)
        self._solution_mean_offcut_aspect_label = QLabel()
        self._solution_mean_offcut_aspect_label.setObjectName(
            "statusSolutionMeanOffcutAspect"
        )
        self._solution_mean_offcut_aspect_label_armed = False
        self._solution_mean_offcut_aspect_label.installEventFilter(self)
        self._solution_offcut_aspect_span_label = QLabel()
        self._solution_offcut_aspect_span_label.setObjectName(
            "statusSolutionOffcutAspectSpan"
        )
        self._solution_offcut_aspect_span_label_armed = False
        self._solution_offcut_aspect_span_label.installEventFilter(self)
        self._solution_offcut_aspect_average_label = QLabel()
        self._solution_offcut_aspect_average_label.setObjectName(
            "statusSolutionOffcutAspectAverage"
        )
        self._solution_offcut_aspect_average_label_armed = False
        self._solution_offcut_aspect_average_label.installEventFilter(self)
        self._solution_offcut_aspect_median_label = QLabel()
        self._solution_offcut_aspect_median_label.setObjectName(
            "statusSolutionOffcutAspectMedian"
        )
        self._solution_offcut_aspect_median_label_armed = False
        self._solution_offcut_aspect_median_label.installEventFilter(self)
        self._solution_offcut_aspect_stddev_label = QLabel()
        self._solution_offcut_aspect_stddev_label.setObjectName(
            "statusSolutionOffcutAspectStddev"
        )
        self._solution_offcut_aspect_stddev_label_armed = False
        self._solution_offcut_aspect_stddev_label.installEventFilter(self)
        self._solution_offcut_aspect_geomean_label = QLabel()
        self._solution_offcut_aspect_geomean_label.setObjectName(
            "statusSolutionOffcutAspectGeomean"
        )
        self._solution_offcut_aspect_geomean_label_armed = False
        self._solution_offcut_aspect_geomean_label.installEventFilter(self)
        self._solution_offcut_aspect_max_label = QLabel()
        self._solution_offcut_aspect_max_label.setObjectName(
            "statusSolutionOffcutAspectMax"
        )
        self._solution_offcut_aspect_max_label_armed = False
        self._solution_offcut_aspect_max_label.installEventFilter(self)
        self._offcuts_label = QLabel()
        self._offcuts_label.setObjectName("statusOffcuts")
        self._offcuts_label_armed = False
        self._offcuts_label.installEventFilter(self)
        self._selection_label = QLabel()
        self._selection_label.setObjectName("statusSelection")
        self._selection_label_armed = False
        self._selection_label.installEventFilter(self)
        self._kerf_label = QLabel()
        self._kerf_label.setObjectName("statusProjectKerf")
        self._kerf_label_armed = False
        self._kerf_label.installEventFilter(self)
        self._zoom_label = QLabel()
        self._zoom_label.setObjectName("statusZoom")
        self._zoom_label_armed = False
        self._zoom_label.installEventFilter(self)
        status.addPermanentWidget(self._project_path_label, 1)
        status.addPermanentWidget(self._placed_label)
        status.addPermanentWidget(self._omitted_label)
        status.addPermanentWidget(self._boards_label)
        status.addPermanentWidget(self._board_thickness_label)
        status.addPermanentWidget(self._board_material_label)
        status.addPermanentWidget(self._board_utilization_label)
        status.addPermanentWidget(self._board_free_material_label)
        status.addPermanentWidget(self._solution_label)
        status.addPermanentWidget(self._solution_waste_label)
        status.addPermanentWidget(self._solution_strategy_label)
        status.addPermanentWidget(self._solution_pieces_label)
        status.addPermanentWidget(self._solution_omitted_label)
        status.addPermanentWidget(self._solution_panels_label)
        status.addPermanentWidget(self._solution_score_label)
        status.addPermanentWidget(self._solution_board_waste_label)
        status.addPermanentWidget(self._solution_length_label)
        status.addPermanentWidget(self._solution_width_label)
        status.addPermanentWidget(self._solution_used_area_label)
        status.addPermanentWidget(self._solution_offcut_area_label)
        status.addPermanentWidget(self._solution_bounding_area_label)
        status.addPermanentWidget(self._solution_waste_area_label)
        status.addPermanentWidget(self._solution_board_waste_area_label)
        status.addPermanentWidget(self._solution_panel_area_label)
        status.addPermanentWidget(self._solution_board_utilization_label)
        status.addPermanentWidget(self._solution_rotated_label)
        status.addPermanentWidget(self._solution_unrotated_label)
        status.addPermanentWidget(self._solution_rotated_ratio_label)
        status.addPermanentWidget(self._solution_unrotated_ratio_label)
        status.addPermanentWidget(self._solution_bounding_utilization_label)
        status.addPermanentWidget(self._solution_offcut_ratio_label)
        status.addPermanentWidget(self._solution_waste_score_label)
        status.addPermanentWidget(self._solution_material_usage_score_label)
        status.addPermanentWidget(self._solution_cuts_score_label)
        status.addPermanentWidget(self._solution_regularity_score_label)
        status.addPermanentWidget(self._solution_grain_score_label)
        status.addPermanentWidget(self._solution_complete_label)
        status.addPermanentWidget(self._solution_largest_offcut_label)
        status.addPermanentWidget(self._solution_smallest_offcut_label)
        status.addPermanentWidget(self._solution_largest_offcut_size_label)
        status.addPermanentWidget(self._solution_smallest_offcut_size_label)
        status.addPermanentWidget(self._solution_mean_offcut_label)
        status.addPermanentWidget(self._solution_median_offcut_label)
        status.addPermanentWidget(self._solution_median_offcut_size_label)
        status.addPermanentWidget(self._solution_mean_offcut_size_label)
        status.addPermanentWidget(self._solution_offcut_area_span_label)
        status.addPermanentWidget(self._solution_largest_offcut_share_label)
        status.addPermanentWidget(self._solution_smallest_offcut_share_label)
        status.addPermanentWidget(self._solution_largest_offcut_aspect_label)
        status.addPermanentWidget(self._solution_smallest_offcut_aspect_label)
        status.addPermanentWidget(self._solution_median_offcut_aspect_label)
        status.addPermanentWidget(self._solution_mean_offcut_aspect_label)
        status.addPermanentWidget(self._solution_offcut_aspect_span_label)
        status.addPermanentWidget(self._solution_offcut_aspect_average_label)
        status.addPermanentWidget(self._solution_offcut_aspect_median_label)
        status.addPermanentWidget(self._solution_offcut_aspect_stddev_label)
        status.addPermanentWidget(self._solution_offcut_aspect_geomean_label)
        status.addPermanentWidget(self._solution_offcut_aspect_max_label)
        status.addPermanentWidget(self._offcuts_label)
        status.addPermanentWidget(self._selection_label)
        status.addPermanentWidget(self._kerf_label)
        status.addPermanentWidget(self._zoom_label)
        status.showMessage(self._tr("status.ready"))
        self.workspace.camera_changed.connect(self._update_zoom_status)
        self._update_project_path_status()
        self._update_placed_status()
        self._update_omitted_status()
        self._update_boards_status()
        self._update_board_thickness_status()
        self._update_board_material_status()
        self._update_board_utilization_status()
        self._update_solution_status()
        self._update_offcuts_status()
        self._update_selection_status()
        self._update_kerf_status()
        self._update_zoom_status(self.workspace.zoom)

    def eventFilter(self, watched, event):  # noqa: N802 — Qt API
        label = getattr(self, "_project_path_label", None)
        if (
            label is not None
            and watched is label
            and event.type() == QEvent.Type.MouseButtonRelease
            and event.button() == Qt.MouseButton.LeftButton
            and self.services.projects.filename
        ):
            self._reveal_project_folder()
            return True
        placed = getattr(self, "_placed_label", None)
        if placed is not None and watched is placed:
            can_fit = self._placed_piece_counts()[0] > 0
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_fit
            ):
                self._placed_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._placed_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._placed_label_armed
                and not placed.rect().contains(event.position().toPoint())
            ):
                self._placed_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._placed_label_armed
                self._placed_label_armed = False
                if armed and self._placed_piece_counts()[0] > 0:
                    self._fit_placed()
                    return True
        omitted = getattr(self, "_omitted_label", None)
        if omitted is not None and watched is omitted:
            can_select = self._omitted_piece_count() > 0
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._omitted_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._omitted_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._omitted_label_armed
                and not omitted.rect().contains(event.position().toPoint())
            ):
                self._omitted_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._omitted_label_armed
                self._omitted_label_armed = False
                if armed and self._omitted_piece_count() > 0:
                    self._select_and_fit_omitted()
                    return True
        boards = getattr(self, "_boards_label", None)
        if boards is not None and watched is boards:
            can_fit = self._physical_board_count() > 0
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_fit
            ):
                self._boards_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._boards_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._boards_label_armed
                and not boards.rect().contains(event.position().toPoint())
            ):
                self._boards_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._boards_label_armed
                self._boards_label_armed = False
                if armed and self._physical_board_count() > 0:
                    self._fit_board()
                    return True
        thickness = getattr(self, "_board_thickness_label", None)
        if thickness is not None and watched is thickness:
            can_edit = self._board_for_thickness_status() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_edit
            ):
                self._board_thickness_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._board_thickness_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._board_thickness_label_armed
                and not thickness.rect().contains(event.position().toPoint())
            ):
                self._board_thickness_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._board_thickness_label_armed
                self._board_thickness_label_armed = False
                board = self._board_for_thickness_status()
                if armed and board is not None:
                    self._edit_board(board.board_id)
                    return True
        material = getattr(self, "_board_material_label", None)
        if material is not None and watched is material:
            can_edit = self._status_board_material() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_edit
            ):
                self._board_material_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._board_material_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._board_material_label_armed
                and not material.rect().contains(event.position().toPoint())
            ):
                self._board_material_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._board_material_label_armed
                self._board_material_label_armed = False
                board = self._board_for_thickness_status()
                if armed and board is not None and self._status_board_material():
                    self._edit_board(board.board_id)
                    return True
        utilization = getattr(self, "_board_utilization_label", None)
        if utilization is not None and watched is utilization:
            can_select = self._focused_board_utilization() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._board_utilization_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._board_utilization_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._board_utilization_label_armed
                and not utilization.rect().contains(event.position().toPoint())
            ):
                self._board_utilization_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._board_utilization_label_armed
                self._board_utilization_label_armed = False
                resolved = self._focused_board_utilization()
                if armed and resolved is not None:
                    board, _ratio = resolved
                    self.select_explorer_board(board.board_id)
                    return True
        free_material = getattr(self, "_board_free_material_label", None)
        if free_material is not None and watched is free_material:
            can_select = self._focused_board_free_material() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._board_free_material_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._board_free_material_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._board_free_material_label_armed
                and not free_material.rect().contains(event.position().toPoint())
            ):
                self._board_free_material_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._board_free_material_label_armed
                self._board_free_material_label_armed = False
                resolved = self._focused_board_utilization()
                if (
                    armed
                    and resolved is not None
                    and self._focused_board_free_material() is not None
                ):
                    board, _ratio = resolved
                    self.select_explorer_board(board.board_id)
                    return True
        solution = getattr(self, "_solution_label", None)
        if solution is not None and watched is solution:
            can_step = self._selected_solution_index_label() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_step
            ):
                self._solution_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_label_armed
                and not solution.rect().contains(event.position().toPoint())
            ):
                self._solution_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_label_armed
                self._solution_label_armed = False
                if armed and self._selected_solution_index_label() is not None:
                    self._step_layout_solution(1)
                    return True
        waste = getattr(self, "_solution_waste_label", None)
        if waste is not None and watched is waste:
            can_select = self._selected_solution_waste_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_waste_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_waste_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_waste_label_armed
                and not waste.rect().contains(event.position().toPoint())
            ):
                self._solution_waste_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_waste_label_armed
                self._solution_waste_label_armed = False
                if armed and self._selected_solution_waste_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        strategy = getattr(self, "_solution_strategy_label", None)
        if strategy is not None and watched is strategy:
            can_select = self._selected_solution_strategy_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_strategy_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_strategy_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_strategy_label_armed
                and not strategy.rect().contains(event.position().toPoint())
            ):
                self._solution_strategy_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_strategy_label_armed
                self._solution_strategy_label_armed = False
                if armed and self._selected_solution_strategy_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        pieces = getattr(self, "_solution_pieces_label", None)
        if pieces is not None and watched is pieces:
            can_select = self._selected_solution_piece_count() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_pieces_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_pieces_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_pieces_label_armed
                and not pieces.rect().contains(event.position().toPoint())
            ):
                self._solution_pieces_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_pieces_label_armed
                self._solution_pieces_label_armed = False
                if armed and self._selected_solution_piece_count() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        omitted = getattr(self, "_solution_omitted_label", None)
        if omitted is not None and watched is omitted:
            can_select = self._selected_solution_omitted_count() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_omitted_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_omitted_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_omitted_label_armed
                and not omitted.rect().contains(event.position().toPoint())
            ):
                self._solution_omitted_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_omitted_label_armed
                self._solution_omitted_label_armed = False
                if armed and self._selected_solution_omitted_count() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        panels = getattr(self, "_solution_panels_label", None)
        if panels is not None and watched is panels:
            can_select = self._selected_solution_panel_count() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_panels_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_panels_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_panels_label_armed
                and not panels.rect().contains(event.position().toPoint())
            ):
                self._solution_panels_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_panels_label_armed
                self._solution_panels_label_armed = False
                if armed and self._selected_solution_panel_count() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        score = getattr(self, "_solution_score_label", None)
        if score is not None and watched is score:
            can_select = self._selected_solution_score_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_score_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_score_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_score_label_armed
                and not score.rect().contains(event.position().toPoint())
            ):
                self._solution_score_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_score_label_armed
                self._solution_score_label_armed = False
                if armed and self._selected_solution_score_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        board_waste = getattr(self, "_solution_board_waste_label", None)
        if board_waste is not None and watched is board_waste:
            can_select = self._selected_solution_board_waste_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_board_waste_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_board_waste_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_board_waste_label_armed
                and not board_waste.rect().contains(event.position().toPoint())
            ):
                self._solution_board_waste_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_board_waste_label_armed
                self._solution_board_waste_label_armed = False
                if armed and self._selected_solution_board_waste_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_length = getattr(self, "_solution_length_label", None)
        if solution_length is not None and watched is solution_length:
            can_select = self._selected_solution_length_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_length_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_length_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_length_label_armed
                and not solution_length.rect().contains(event.position().toPoint())
            ):
                self._solution_length_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_length_label_armed
                self._solution_length_label_armed = False
                if armed and self._selected_solution_length_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_width = getattr(self, "_solution_width_label", None)
        if solution_width is not None and watched is solution_width:
            can_select = self._selected_solution_width_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_width_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_width_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_width_label_armed
                and not solution_width.rect().contains(event.position().toPoint())
            ):
                self._solution_width_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_width_label_armed
                self._solution_width_label_armed = False
                if armed and self._selected_solution_width_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_used_area = getattr(self, "_solution_used_area_label", None)
        if solution_used_area is not None and watched is solution_used_area:
            can_select = self._selected_solution_used_area_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_used_area_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_used_area_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_used_area_label_armed
                and not solution_used_area.rect().contains(event.position().toPoint())
            ):
                self._solution_used_area_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_used_area_label_armed
                self._solution_used_area_label_armed = False
                if armed and self._selected_solution_used_area_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_offcut_area = getattr(self, "_solution_offcut_area_label", None)
        if solution_offcut_area is not None and watched is solution_offcut_area:
            can_select = self._selected_solution_offcut_area_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_offcut_area_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_offcut_area_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_offcut_area_label_armed
                and not solution_offcut_area.rect().contains(event.position().toPoint())
            ):
                self._solution_offcut_area_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_offcut_area_label_armed
                self._solution_offcut_area_label_armed = False
                if armed and self._selected_solution_offcut_area_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_bounding_area = getattr(self, "_solution_bounding_area_label", None)
        if solution_bounding_area is not None and watched is solution_bounding_area:
            can_select = self._selected_solution_bounding_area_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_bounding_area_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_bounding_area_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_bounding_area_label_armed
                and not solution_bounding_area.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_bounding_area_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_bounding_area_label_armed
                self._solution_bounding_area_label_armed = False
                if armed and self._selected_solution_bounding_area_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_waste_area = getattr(self, "_solution_waste_area_label", None)
        if solution_waste_area is not None and watched is solution_waste_area:
            can_select = self._selected_solution_waste_area_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_waste_area_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_waste_area_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_waste_area_label_armed
                and not solution_waste_area.rect().contains(event.position().toPoint())
            ):
                self._solution_waste_area_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_waste_area_label_armed
                self._solution_waste_area_label_armed = False
                if armed and self._selected_solution_waste_area_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_board_waste_area = getattr(
            self, "_solution_board_waste_area_label", None
        )
        if (
            solution_board_waste_area is not None
            and watched is solution_board_waste_area
        ):
            can_select = self._selected_solution_board_waste_area_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_board_waste_area_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_board_waste_area_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_board_waste_area_label_armed
                and not solution_board_waste_area.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_board_waste_area_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_board_waste_area_label_armed
                self._solution_board_waste_area_label_armed = False
                if (
                    armed
                    and self._selected_solution_board_waste_area_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_panel_area = getattr(self, "_solution_panel_area_label", None)
        if solution_panel_area is not None and watched is solution_panel_area:
            can_select = self._selected_solution_panel_area_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_panel_area_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_panel_area_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_panel_area_label_armed
                and not solution_panel_area.rect().contains(event.position().toPoint())
            ):
                self._solution_panel_area_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_panel_area_label_armed
                self._solution_panel_area_label_armed = False
                if armed and self._selected_solution_panel_area_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_board_utilization = getattr(
            self, "_solution_board_utilization_label", None
        )
        if (
            solution_board_utilization is not None
            and watched is solution_board_utilization
        ):
            can_select = self._selected_solution_board_utilization_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_board_utilization_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_board_utilization_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_board_utilization_label_armed
                and not solution_board_utilization.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_board_utilization_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_board_utilization_label_armed
                self._solution_board_utilization_label_armed = False
                if (
                    armed
                    and self._selected_solution_board_utilization_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_rotated = getattr(self, "_solution_rotated_label", None)
        if solution_rotated is not None and watched is solution_rotated:
            can_select = self._selected_solution_rotated_count() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_rotated_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_rotated_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_rotated_label_armed
                and not solution_rotated.rect().contains(event.position().toPoint())
            ):
                self._solution_rotated_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_rotated_label_armed
                self._solution_rotated_label_armed = False
                if armed and self._selected_solution_rotated_count() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_unrotated = getattr(self, "_solution_unrotated_label", None)
        if solution_unrotated is not None and watched is solution_unrotated:
            can_select = self._selected_solution_unrotated_count() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_unrotated_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_unrotated_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_unrotated_label_armed
                and not solution_unrotated.rect().contains(event.position().toPoint())
            ):
                self._solution_unrotated_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_unrotated_label_armed
                self._solution_unrotated_label_armed = False
                if armed and self._selected_solution_unrotated_count() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_rotated_ratio = getattr(self, "_solution_rotated_ratio_label", None)
        if solution_rotated_ratio is not None and watched is solution_rotated_ratio:
            can_select = self._selected_solution_rotated_ratio_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_rotated_ratio_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_rotated_ratio_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_rotated_ratio_label_armed
                and not solution_rotated_ratio.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_rotated_ratio_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_rotated_ratio_label_armed
                self._solution_rotated_ratio_label_armed = False
                if armed and self._selected_solution_rotated_ratio_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_unrotated_ratio = getattr(
            self, "_solution_unrotated_ratio_label", None
        )
        if solution_unrotated_ratio is not None and watched is solution_unrotated_ratio:
            can_select = self._selected_solution_unrotated_ratio_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_unrotated_ratio_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_unrotated_ratio_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_unrotated_ratio_label_armed
                and not solution_unrotated_ratio.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_unrotated_ratio_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_unrotated_ratio_label_armed
                self._solution_unrotated_ratio_label_armed = False
                if armed and self._selected_solution_unrotated_ratio_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_bounding_utilization = getattr(
            self, "_solution_bounding_utilization_label", None
        )
        if (
            solution_bounding_utilization is not None
            and watched is solution_bounding_utilization
        ):
            can_select = self._selected_solution_bounding_utilization_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_bounding_utilization_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_bounding_utilization_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_bounding_utilization_label_armed
                and not solution_bounding_utilization.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_bounding_utilization_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_bounding_utilization_label_armed
                self._solution_bounding_utilization_label_armed = False
                if (
                    armed
                    and self._selected_solution_bounding_utilization_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_offcut_ratio = getattr(self, "_solution_offcut_ratio_label", None)
        if solution_offcut_ratio is not None and watched is solution_offcut_ratio:
            can_select = self._selected_solution_offcut_ratio_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_offcut_ratio_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_offcut_ratio_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_offcut_ratio_label_armed
                and not solution_offcut_ratio.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_offcut_ratio_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_offcut_ratio_label_armed
                self._solution_offcut_ratio_label_armed = False
                if armed and self._selected_solution_offcut_ratio_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_waste_score = getattr(self, "_solution_waste_score_label", None)
        if solution_waste_score is not None and watched is solution_waste_score:
            can_select = self._selected_solution_waste_score_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_waste_score_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_waste_score_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_waste_score_label_armed
                and not solution_waste_score.rect().contains(event.position().toPoint())
            ):
                self._solution_waste_score_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_waste_score_label_armed
                self._solution_waste_score_label_armed = False
                if armed and self._selected_solution_waste_score_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_material_usage_score = getattr(
            self, "_solution_material_usage_score_label", None
        )
        if (
            solution_material_usage_score is not None
            and watched is solution_material_usage_score
        ):
            can_select = self._selected_solution_material_usage_score_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_material_usage_score_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_material_usage_score_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_material_usage_score_label_armed
                and not solution_material_usage_score.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_material_usage_score_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_material_usage_score_label_armed
                self._solution_material_usage_score_label_armed = False
                if (
                    armed
                    and self._selected_solution_material_usage_score_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_cuts_score = getattr(self, "_solution_cuts_score_label", None)
        if solution_cuts_score is not None and watched is solution_cuts_score:
            can_select = self._selected_solution_cuts_score_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_cuts_score_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_cuts_score_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_cuts_score_label_armed
                and not solution_cuts_score.rect().contains(event.position().toPoint())
            ):
                self._solution_cuts_score_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_cuts_score_label_armed
                self._solution_cuts_score_label_armed = False
                if armed and self._selected_solution_cuts_score_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_regularity_score = getattr(
            self, "_solution_regularity_score_label", None
        )
        if (
            solution_regularity_score is not None
            and watched is solution_regularity_score
        ):
            can_select = self._selected_solution_regularity_score_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_regularity_score_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_regularity_score_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_regularity_score_label_armed
                and not solution_regularity_score.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_regularity_score_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_regularity_score_label_armed
                self._solution_regularity_score_label_armed = False
                if (
                    armed
                    and self._selected_solution_regularity_score_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_grain_score = getattr(self, "_solution_grain_score_label", None)
        if solution_grain_score is not None and watched is solution_grain_score:
            can_select = self._selected_solution_grain_score_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_grain_score_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_grain_score_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_grain_score_label_armed
                and not solution_grain_score.rect().contains(event.position().toPoint())
            ):
                self._solution_grain_score_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_grain_score_label_armed
                self._solution_grain_score_label_armed = False
                if armed and self._selected_solution_grain_score_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_complete = getattr(self, "_solution_complete_label", None)
        if solution_complete is not None and watched is solution_complete:
            can_select = self._selected_solution_complete_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_complete_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_complete_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_complete_label_armed
                and not solution_complete.rect().contains(event.position().toPoint())
            ):
                self._solution_complete_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_complete_label_armed
                self._solution_complete_label_armed = False
                if armed and self._selected_solution_complete_text() is not None:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_largest_offcut = getattr(self, "_solution_largest_offcut_label", None)
        if solution_largest_offcut is not None and watched is solution_largest_offcut:
            can_select = self._selected_solution_largest_offcut_area_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_largest_offcut_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_largest_offcut_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_largest_offcut_label_armed
                and not solution_largest_offcut.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_largest_offcut_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_largest_offcut_label_armed
                self._solution_largest_offcut_label_armed = False
                if (
                    armed
                    and self._selected_solution_largest_offcut_area_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_smallest_offcut = getattr(
            self, "_solution_smallest_offcut_label", None
        )
        if solution_smallest_offcut is not None and watched is solution_smallest_offcut:
            can_select = self._selected_solution_smallest_offcut_area_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_smallest_offcut_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_smallest_offcut_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_smallest_offcut_label_armed
                and not solution_smallest_offcut.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_smallest_offcut_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_smallest_offcut_label_armed
                self._solution_smallest_offcut_label_armed = False
                if (
                    armed
                    and self._selected_solution_smallest_offcut_area_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_largest_offcut_size = getattr(
            self, "_solution_largest_offcut_size_label", None
        )
        if (
            solution_largest_offcut_size is not None
            and watched is solution_largest_offcut_size
        ):
            can_select = self._selected_solution_largest_offcut_size_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_largest_offcut_size_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_largest_offcut_size_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_largest_offcut_size_label_armed
                and not solution_largest_offcut_size.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_largest_offcut_size_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_largest_offcut_size_label_armed
                self._solution_largest_offcut_size_label_armed = False
                if (
                    armed
                    and self._selected_solution_largest_offcut_size_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_smallest_offcut_size = getattr(
            self, "_solution_smallest_offcut_size_label", None
        )
        if (
            solution_smallest_offcut_size is not None
            and watched is solution_smallest_offcut_size
        ):
            can_select = self._selected_solution_smallest_offcut_size_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_smallest_offcut_size_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_smallest_offcut_size_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_smallest_offcut_size_label_armed
                and not solution_smallest_offcut_size.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_smallest_offcut_size_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_smallest_offcut_size_label_armed
                self._solution_smallest_offcut_size_label_armed = False
                if (
                    armed
                    and self._selected_solution_smallest_offcut_size_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_mean_offcut = getattr(self, "_solution_mean_offcut_label", None)
        if solution_mean_offcut is not None and watched is solution_mean_offcut:
            can_select = self._selected_solution_mean_offcut_area_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_mean_offcut_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_mean_offcut_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_mean_offcut_label_armed
                and not solution_mean_offcut.rect().contains(event.position().toPoint())
            ):
                self._solution_mean_offcut_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_mean_offcut_label_armed
                self._solution_mean_offcut_label_armed = False
                if (
                    armed
                    and self._selected_solution_mean_offcut_area_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_median_offcut = getattr(self, "_solution_median_offcut_label", None)
        if solution_median_offcut is not None and watched is solution_median_offcut:
            can_select = self._selected_solution_median_offcut_area_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_median_offcut_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_median_offcut_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_median_offcut_label_armed
                and not solution_median_offcut.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_median_offcut_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_median_offcut_label_armed
                self._solution_median_offcut_label_armed = False
                if (
                    armed
                    and self._selected_solution_median_offcut_area_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_median_offcut_size = getattr(
            self, "_solution_median_offcut_size_label", None
        )
        if (
            solution_median_offcut_size is not None
            and watched is solution_median_offcut_size
        ):
            can_select = self._selected_solution_median_offcut_size_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_median_offcut_size_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_median_offcut_size_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_median_offcut_size_label_armed
                and not solution_median_offcut_size.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_median_offcut_size_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_median_offcut_size_label_armed
                self._solution_median_offcut_size_label_armed = False
                if (
                    armed
                    and self._selected_solution_median_offcut_size_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_mean_offcut_size = getattr(
            self, "_solution_mean_offcut_size_label", None
        )
        if (
            solution_mean_offcut_size is not None
            and watched is solution_mean_offcut_size
        ):
            can_select = self._selected_solution_mean_offcut_size_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_mean_offcut_size_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_mean_offcut_size_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_mean_offcut_size_label_armed
                and not solution_mean_offcut_size.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_mean_offcut_size_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_mean_offcut_size_label_armed
                self._solution_mean_offcut_size_label_armed = False
                if (
                    armed
                    and self._selected_solution_mean_offcut_size_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_offcut_area_span = getattr(
            self, "_solution_offcut_area_span_label", None
        )
        if (
            solution_offcut_area_span is not None
            and watched is solution_offcut_area_span
        ):
            can_select = self._selected_solution_offcut_area_span_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_offcut_area_span_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_offcut_area_span_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_offcut_area_span_label_armed
                and not solution_offcut_area_span.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_offcut_area_span_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_offcut_area_span_label_armed
                self._solution_offcut_area_span_label_armed = False
                if (
                    armed
                    and self._selected_solution_offcut_area_span_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_largest_offcut_share = getattr(
            self, "_solution_largest_offcut_share_label", None
        )
        if (
            solution_largest_offcut_share is not None
            and watched is solution_largest_offcut_share
        ):
            can_select = self._selected_solution_largest_offcut_share_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_largest_offcut_share_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_largest_offcut_share_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_largest_offcut_share_label_armed
                and not solution_largest_offcut_share.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_largest_offcut_share_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_largest_offcut_share_label_armed
                self._solution_largest_offcut_share_label_armed = False
                if (
                    armed
                    and self._selected_solution_largest_offcut_share_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_smallest_offcut_share = getattr(
            self, "_solution_smallest_offcut_share_label", None
        )
        if (
            solution_smallest_offcut_share is not None
            and watched is solution_smallest_offcut_share
        ):
            can_select = (
                self._selected_solution_smallest_offcut_share_text() is not None
            )
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_smallest_offcut_share_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_smallest_offcut_share_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_smallest_offcut_share_label_armed
                and not solution_smallest_offcut_share.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_smallest_offcut_share_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_smallest_offcut_share_label_armed
                self._solution_smallest_offcut_share_label_armed = False
                if (
                    armed
                    and self._selected_solution_smallest_offcut_share_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_largest_offcut_aspect = getattr(
            self, "_solution_largest_offcut_aspect_label", None
        )
        if (
            solution_largest_offcut_aspect is not None
            and watched is solution_largest_offcut_aspect
        ):
            can_select = (
                self._selected_solution_largest_offcut_aspect_text() is not None
            )
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_largest_offcut_aspect_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_largest_offcut_aspect_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_largest_offcut_aspect_label_armed
                and not solution_largest_offcut_aspect.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_largest_offcut_aspect_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_largest_offcut_aspect_label_armed
                self._solution_largest_offcut_aspect_label_armed = False
                if (
                    armed
                    and self._selected_solution_largest_offcut_aspect_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_smallest_offcut_aspect = getattr(
            self, "_solution_smallest_offcut_aspect_label", None
        )
        if (
            solution_smallest_offcut_aspect is not None
            and watched is solution_smallest_offcut_aspect
        ):
            can_select = (
                self._selected_solution_smallest_offcut_aspect_text() is not None
            )
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_smallest_offcut_aspect_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_smallest_offcut_aspect_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_smallest_offcut_aspect_label_armed
                and not solution_smallest_offcut_aspect.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_smallest_offcut_aspect_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_smallest_offcut_aspect_label_armed
                self._solution_smallest_offcut_aspect_label_armed = False
                if (
                    armed
                    and self._selected_solution_smallest_offcut_aspect_text()
                    is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_median_offcut_aspect = getattr(
            self, "_solution_median_offcut_aspect_label", None
        )
        if (
            solution_median_offcut_aspect is not None
            and watched is solution_median_offcut_aspect
        ):
            can_select = self._selected_solution_median_offcut_aspect_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_median_offcut_aspect_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_median_offcut_aspect_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_median_offcut_aspect_label_armed
                and not solution_median_offcut_aspect.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_median_offcut_aspect_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_median_offcut_aspect_label_armed
                self._solution_median_offcut_aspect_label_armed = False
                if (
                    armed
                    and self._selected_solution_median_offcut_aspect_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_mean_offcut_aspect = getattr(
            self, "_solution_mean_offcut_aspect_label", None
        )
        if (
            solution_mean_offcut_aspect is not None
            and watched is solution_mean_offcut_aspect
        ):
            can_select = self._selected_solution_mean_offcut_aspect_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_mean_offcut_aspect_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_mean_offcut_aspect_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_mean_offcut_aspect_label_armed
                and not solution_mean_offcut_aspect.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_mean_offcut_aspect_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_mean_offcut_aspect_label_armed
                self._solution_mean_offcut_aspect_label_armed = False
                if (
                    armed
                    and self._selected_solution_mean_offcut_aspect_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_offcut_aspect_span = getattr(
            self, "_solution_offcut_aspect_span_label", None
        )
        if (
            solution_offcut_aspect_span is not None
            and watched is solution_offcut_aspect_span
        ):
            can_select = self._selected_solution_offcut_aspect_span_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_offcut_aspect_span_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_offcut_aspect_span_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_offcut_aspect_span_label_armed
                and not solution_offcut_aspect_span.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_offcut_aspect_span_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_offcut_aspect_span_label_armed
                self._solution_offcut_aspect_span_label_armed = False
                if (
                    armed
                    and self._selected_solution_offcut_aspect_span_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_offcut_aspect_average = getattr(
            self, "_solution_offcut_aspect_average_label", None
        )
        if (
            solution_offcut_aspect_average is not None
            and watched is solution_offcut_aspect_average
        ):
            can_select = (
                self._selected_solution_offcut_aspect_average_text() is not None
            )
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_offcut_aspect_average_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_offcut_aspect_average_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_offcut_aspect_average_label_armed
                and not solution_offcut_aspect_average.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_offcut_aspect_average_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_offcut_aspect_average_label_armed
                self._solution_offcut_aspect_average_label_armed = False
                if (
                    armed
                    and self._selected_solution_offcut_aspect_average_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_offcut_aspect_median = getattr(
            self, "_solution_offcut_aspect_median_label", None
        )
        if (
            solution_offcut_aspect_median is not None
            and watched is solution_offcut_aspect_median
        ):
            can_select = self._selected_solution_offcut_aspect_median_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_offcut_aspect_median_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_offcut_aspect_median_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_offcut_aspect_median_label_armed
                and not solution_offcut_aspect_median.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_offcut_aspect_median_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_offcut_aspect_median_label_armed
                self._solution_offcut_aspect_median_label_armed = False
                if (
                    armed
                    and self._selected_solution_offcut_aspect_median_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_offcut_aspect_stddev = getattr(
            self, "_solution_offcut_aspect_stddev_label", None
        )
        if (
            solution_offcut_aspect_stddev is not None
            and watched is solution_offcut_aspect_stddev
        ):
            can_select = self._selected_solution_offcut_aspect_stddev_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_offcut_aspect_stddev_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_offcut_aspect_stddev_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_offcut_aspect_stddev_label_armed
                and not solution_offcut_aspect_stddev.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_offcut_aspect_stddev_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_offcut_aspect_stddev_label_armed
                self._solution_offcut_aspect_stddev_label_armed = False
                if (
                    armed
                    and self._selected_solution_offcut_aspect_stddev_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_offcut_aspect_geomean = getattr(
            self, "_solution_offcut_aspect_geomean_label", None
        )
        if (
            solution_offcut_aspect_geomean is not None
            and watched is solution_offcut_aspect_geomean
        ):
            can_select = (
                self._selected_solution_offcut_aspect_geomean_text() is not None
            )
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_offcut_aspect_geomean_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_offcut_aspect_geomean_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_offcut_aspect_geomean_label_armed
                and not solution_offcut_aspect_geomean.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_offcut_aspect_geomean_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_offcut_aspect_geomean_label_armed
                self._solution_offcut_aspect_geomean_label_armed = False
                if (
                    armed
                    and self._selected_solution_offcut_aspect_geomean_text() is not None
                ):
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        solution_offcut_aspect_max = getattr(
            self, "_solution_offcut_aspect_max_label", None
        )
        if (
            solution_offcut_aspect_max is not None
            and watched is solution_offcut_aspect_max
        ):
            can_select = self._selected_solution_offcut_aspect_max_text() is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._solution_offcut_aspect_max_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._solution_offcut_aspect_max_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._solution_offcut_aspect_max_label_armed
                and not solution_offcut_aspect_max.rect().contains(
                    event.position().toPoint()
                )
            ):
                self._solution_offcut_aspect_max_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._solution_offcut_aspect_max_label_armed
                self._solution_offcut_aspect_max_label_armed = False
                if armed and can_select:
                    index = self.services.layout.selected_solution_index
                    if self._select_explorer_solution(index):
                        return True
        offcuts = getattr(self, "_offcuts_label", None)
        if offcuts is not None and watched is offcuts:
            can_select = bool(self._offcut_owner_board_ids())
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_select
            ):
                self._offcuts_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._offcuts_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._offcuts_label_armed
                and not offcuts.rect().contains(event.position().toPoint())
            ):
                self._offcuts_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._offcuts_label_armed
                self._offcuts_label_armed = False
                owners = self._offcut_owner_board_ids()
                if armed and owners:
                    self._select_offcut_boards(owners)
                    return True
        selection = getattr(self, "_selection_label", None)
        if selection is not None and watched is selection:
            can_fit = bool(self.workspace.selection.selected())
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_fit
            ):
                self._selection_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._selection_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._selection_label_armed
                and not selection.rect().contains(event.position().toPoint())
            ):
                self._selection_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._selection_label_armed
                self._selection_label_armed = False
                if armed and bool(self.workspace.selection.selected()):
                    self._fit_selection()
                    return True
        kerf = getattr(self, "_kerf_label", None)
        if kerf is not None and watched is kerf:
            can_edit = self.services.projects.current_project is not None
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and can_edit
            ):
                self._kerf_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._kerf_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._kerf_label_armed
                and not kerf.rect().contains(event.position().toPoint())
            ):
                self._kerf_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._kerf_label_armed
                self._kerf_label_armed = False
                if armed and self.services.projects.current_project is not None:
                    self._edit_project_kerf()
                    return True
        zoom = getattr(self, "_zoom_label", None)
        if zoom is not None and watched is zoom:
            if (
                event.type() == QEvent.Type.MouseButtonPress
                and event.button() == Qt.MouseButton.LeftButton
                and self.workspace.can_zoom_100
            ):
                self._zoom_label_armed = True
                return True
            if event.type() == QEvent.Type.Leave:
                self._zoom_label_armed = False
            if (
                event.type() == QEvent.Type.MouseMove
                and self._zoom_label_armed
                and not zoom.rect().contains(event.position().toPoint())
            ):
                self._zoom_label_armed = False
            if (
                event.type() == QEvent.Type.MouseButtonRelease
                and event.button() == Qt.MouseButton.LeftButton
            ):
                armed = self._zoom_label_armed
                self._zoom_label_armed = False
                if armed and self.workspace.can_zoom_100:
                    self._zoom_100()
                    return True
        return super().eventFilter(watched, event)

    def _load_empty_project(
        self,
        *,
        name: str | None = None,
        project_id: str | None = None,
    ) -> None:
        project = StudioProject(
            project_id=project_id or new_project_id(),
            name=name or self._tr("project.untitled"),
            boards=[],
            pieces=[],
            placements=[],
            kerf_mm=self.services.preferences.current.default_kerf_mm,
        )

        self.services.projects.new_project(project)
        self.services.layout.clear_solutions()
        self._clear_command_history()
        self.workspace.reload_project()
        self._reload_explorer()
        self._reload_solution_table()
        self.update_window_title()

    def _load_demo_project(self):
        project = StudioProject(
            project_id="PRJ-DEMO-001",
            name="Proyecto demo",
            boards=[StudioBoard("TAB-001", 3000, 1000)],
            pieces=[
                StudioPiece("P-001", 700, 300),
                StudioPiece("P-002", 520, 360),
                StudioPiece("P-003", 820, 240),
            ],
            placements=[
                StudioPlacement("P-001", 120, 120),
                StudioPlacement("P-002", 900, 120),
                StudioPlacement("P-003", 1500, 120),
            ],
        )

        self.services.projects.new_project(project)
        self.services.layout.clear_solutions()
        self._clear_command_history()
        self.workspace.reload_project()
        self._reload_explorer()
        self.update_window_title()

    def _reload_explorer(self):
        project = self.services.projects.current_project
        previous_signal_state = self.explorer.blockSignals(True)

        try:
            self.explorer.clear()

            if project is None:
                return

            root = QTreeWidgetItem([project.name])
            root.setData(0, Qt.ItemDataRole.UserRole, "project:root")
            boards_root = QTreeWidgetItem(
                [self._tr("explorer.boards", n=len(project.boards))]
            )
            boards_root.setData(0, Qt.ItemDataRole.UserRole, "category:boards")
            pieces_root = QTreeWidgetItem(
                [self._tr("explorer.pieces", n=len(project.pieces))]
            )
            pieces_root.setData(0, Qt.ItemDataRole.UserRole, "category:pieces")
            solutions_root = QTreeWidgetItem(
                [
                    self._tr(
                        "explorer.solutions",
                        n=len(self.services.layout.solutions),
                    )
                ]
            )
            solutions_root.setData(0, Qt.ItemDataRole.UserRole, "category:solutions")
            selected_solution_item = None

            for board in project.boards:
                board_label = (
                    f"{board.board_id} — "
                    f"{self._format_size(board.length_mm, board.width_mm, thickness_mm=board.thickness_mm)} "
                    f"— {board.quantity} {self._tr('explorer.units')}"
                )
                if board.remnant:
                    board_label = f"{board_label} — {self._tr('explorer.remnant_mark')}"
                item = QTreeWidgetItem([board_label])
                item.setData(
                    0,
                    Qt.ItemDataRole.UserRole,
                    f"board:{board.board_id}",
                )
                boards_root.addChild(item)

            for piece in project.pieces:
                placed = project.placement_by_piece_id(piece.piece_id) is not None
                piece_label = (
                    f"{piece.piece_id} — "
                    f"{self._format_size(piece.length_mm, piece.width_mm, thickness_mm=piece.thickness_mm)}"
                )
                if not placed:
                    piece_label = (
                        f"{piece_label} — {self._tr('explorer.unplaced_mark')}"
                    )
                item = QTreeWidgetItem([piece_label])
                item.setData(
                    0,
                    Qt.ItemDataRole.UserRole,
                    f"piece:{piece.piece_id}",
                )
                pieces_root.addChild(item)

            selected_solution_index = self.services.layout.selected_solution_index

            for index, solution in enumerate(self.services.layout.solutions):
                prefix = "✓ " if index == selected_solution_index else ""

                item = QTreeWidgetItem(
                    [
                        f"{prefix}"
                        + self._tr(
                            "explorer.solution",
                            n=index + 1,
                            pieces=len(solution.placements),
                            waste=f"{solution.waste_ratio:.1%}",
                        )
                    ]
                )

                item.setData(
                    0,
                    Qt.ItemDataRole.UserRole,
                    f"solution:{index}",
                )

                solutions_root.addChild(item)

                if index == selected_solution_index:
                    selected_solution_item = item

            root.addChild(boards_root)
            root.addChild(pieces_root)
            root.addChild(solutions_root)

            self.explorer.addTopLevelItem(root)
            self.explorer.expandAll()

            piece_ids = self.workspace.selection.selected()
            if len(piece_ids) == 1:
                piece_item = self._find_explorer_item_by_role(f"piece:{piece_ids[0]}")
                if piece_item is not None:
                    self.explorer.setCurrentItem(piece_item)
            elif selected_solution_item is not None:
                self.explorer.setCurrentItem(selected_solution_item)

        finally:
            self.explorer.blockSignals(previous_signal_state)
            self._update_placed_status()
            self._update_omitted_status()
            self._update_board_utilization_status()
            self._update_solution_status()
            self._update_offcuts_status()

    def _find_explorer_item_by_role(self, role: str) -> QTreeWidgetItem | None:
        """Return the first explorer item whose UserRole matches ``role``."""

        def walk(item: QTreeWidgetItem) -> QTreeWidgetItem | None:
            if item.data(0, Qt.ItemDataRole.UserRole) == role:
                return item
            for index in range(item.childCount()):
                found = walk(item.child(index))
                if found is not None:
                    return found
            return None

        for index in range(self.explorer.topLevelItemCount()):
            top = self.explorer.topLevelItem(index)
            if top is None:
                continue
            found = walk(top)
            if found is not None:
                return found
        return None

    def sync_explorer_piece_selection(self) -> None:
        """Mirror the Workspace piece selection onto the Explorador tree."""
        selected_ids = self.workspace.selection.selected()
        blocked = self.explorer.blockSignals(True)
        try:
            if len(selected_ids) == 1:
                item = self._find_explorer_item_by_role(f"piece:{selected_ids[0]}")
                if item is not None:
                    self.explorer.setCurrentItem(item)
                    self.explorer.scrollToItem(item)
                    return

            current = self.explorer.currentItem()
            if current is None:
                return
            parsed = parse_explorer_role(current.data(0, Qt.ItemDataRole.UserRole))
            if parsed is not None and parsed[0] == "piece":
                self.explorer.clearSelection()
                selection_model = self.explorer.selectionModel()
                if selection_model is not None:
                    selection_model.clearCurrentIndex()
        finally:
            self.explorer.blockSignals(blocked)

    def _on_explorer_selection_changed(self):
        selected = self.explorer.selectedItems()

        if not selected:
            self.clear_inspector()
            return

        item = selected[0]
        data = item.data(0, Qt.ItemDataRole.UserRole)
        project = self.services.projects.current_project

        if project is None or data is None:
            self.inspector.setText(f"{self._tr('inspector.title')}\n\n{item.text(0)}")
            return

        parsed = parse_explorer_role(data)
        if parsed is None:
            self.inspector.setText(f"{self._tr('inspector.title')}\n\n{item.text(0)}")
            return
        kind, object_id = parsed

        if kind == "category":
            self.workspace.clear_piece_selection()
            self._show_category_inspector(object_id)
            return
        if kind == "project":
            self.workspace.clear_piece_selection()
            self._show_project_inspector()
            return

        if kind == "solution":
            self.workspace.clear_piece_selection()
            self._select_layout_solution(int(object_id))
            return

        if kind == "board":
            self.select_explorer_board(object_id)
            return

        if kind == "piece":
            # select_piece → sync_inspector → full piece Inspector (position/panel).
            self.workspace.select_piece(object_id)
            self.workspace.center_on_piece(object_id)

    def select_explorer_board(self, board_id: str) -> None:
        """Focus a board on the canvas and mirror it in Explorador + Inspector."""
        self.workspace.clear_piece_selection()
        self.workspace.focus_board(board_id)
        self._show_board_inspector(board_id)

        item = self._find_explorer_item_by_role(f"board:{board_id}")
        if item is None:
            return
        blocked = self.explorer.blockSignals(True)
        try:
            self.explorer.setCurrentItem(item)
            self.explorer.scrollToItem(item)
        finally:
            self.explorer.blockSignals(blocked)

    def _show_board_inspector(self, board_id: str) -> None:
        project = self.services.projects.current_project
        if project is None:
            return
        board = next(
            (
                candidate
                for candidate in project.boards
                if candidate.board_id == board_id
            ),
            None,
        )
        if board is None:
            return
        lines = [
            self._tr("inspector.title"),
            "",
            f"{self._tr('inspector.board')}: {board.board_id}",
            f"{self._tr('inspector.dimensions')}: "
            f"{self._format_size(board.length_mm, board.width_mm)}",
            f"{self._tr('inspector.piece_area')}: "
            f"{self._format_summary_area(board.length_mm * board.width_mm)}",
            f"{self._tr('inspector.thickness')}: "
            f"{self._format_length(board.thickness_mm)}",
            f"{self._tr('inspector.quantity')}: {board.quantity}",
            f"{self._tr('inspector.material')}: {board.material}",
        ]
        if board.remnant:
            lines.append(self._tr("inspector.remnant"))
        lines.extend(self._board_usage_inspector_lines(project, board))
        self.inspector.setText("\n".join(lines))

    def _board_usage_metrics(self, project, board):
        """Usage from selected solution, else applied Workspace placements."""
        stock_index = next(
            (
                index
                for index, candidate in enumerate(project.boards)
                if candidate.board_id == board.board_id
            ),
            None,
        )
        solution = self.services.layout.selected_solution
        if solution is not None and stock_index is not None:
            placements = [
                placement
                for placement in solution.placements
                if placement.panel_reference is not None
                and placement.panel_reference.stock_panel_index == stock_index
            ]
            instances = {
                placement.panel_reference.instance_index
                for placement in placements
                if placement.panel_reference is not None
            }
            offcuts = [
                offcut
                for offcut in solution.offcuts
                if offcut.panel_reference.stock_panel_index == stock_index
            ]
            return (
                len(instances),
                board.quantity,
                len(placements),
                sum(placement.area_mm2 for placement in placements),
                len(offcuts),
                sum(offcut.area_mm2 for offcut in offcuts),
            )
        studio = [
            placement
            for placement in project.placements
            if placement.board_id == board.board_id
        ]
        if not studio:
            return None
        instances = {placement.board_instance for placement in studio}
        used_area = 0.0
        for placement in studio:
            try:
                piece = project.piece_by_id(placement.piece_id)
            except KeyError:
                continue
            used_area += piece.length_mm * piece.width_mm
        return (
            len(instances),
            board.quantity,
            len(studio),
            used_area,
            0,
            0.0,
        )

    def _board_usage_inspector_lines(self, project, board) -> list[str]:
        usage = self._board_usage_metrics(project, board)
        if usage is None:
            return [self._tr("inspector.board_no_layout")]
        used, quantity, pieces, used_area, offcut_n, offcut_area = usage
        lines = [
            self._tr(
                "inspector.board_instances_used",
                used=used,
                quantity=quantity,
            )
        ]
        if used == 0:
            lines.append(self._tr("inspector.board_unused"))
            return lines
        stock_area = board.length_mm * board.width_mm * used
        utilization = used_area / stock_area if stock_area else 0.0
        waste = max(0.0, 1.0 - utilization)
        lines.extend(
            [
                self._tr("inspector.placed", n=pieces),
                self._tr(
                    "inspector.board_utilization",
                    value=f"{utilization:.1%}",
                ),
                self._tr("inspector.free_material", value=f"{waste:.1%}"),
            ]
        )
        if offcut_n:
            lines.append(
                self._tr(
                    "inspector.offcuts",
                    n=offcut_n,
                    area=self._format_summary_area(offcut_area),
                )
            )
        return lines

    def _show_project_inspector(self) -> None:
        project = self.services.projects.current_project
        if project is None:
            return
        empty = self._tr("inspector.empty_value")

        def _value(text: str) -> str:
            cleaned = text.strip()
            return cleaned if cleaned else empty

        placed = sum(
            1
            for piece in project.pieces
            if project.placement_by_piece_id(piece.piece_id) is not None
        )
        physical = sum(board.quantity for board in project.boards)
        lines = [
            self._tr("inspector.title"),
            "",
            f"{self._tr('inspector.project')}: {project.name}",
            f"{self._tr('inspector.client')}: {_value(project.client)}",
            f"{self._tr('inspector.reference')}: {_value(project.reference)}",
            f"{self._tr('inspector.notes')}: {_value(project.notes)}",
            f"{self._tr('inspector.kerf')}: {self._format_length(project.kerf_mm)}",
            self._tr(
                "inspector.boards_summary",
                types=len(project.boards),
                physical=physical,
            ),
            self._tr(
                "inspector.pieces_summary",
                total=len(project.pieces),
                placed=placed,
                unplaced=len(project.pieces) - placed,
            ),
            self._tr(
                "inspector.solutions_summary",
                n=len(self.services.layout.solutions),
            ),
            self._tr(
                "inspector.materials",
                items=self._material_list_label((*project.boards, *project.pieces)),
            ),
            self._tr(
                "inspector.stock_area",
                area=self._format_summary_area(self._board_stock_area_mm2(project)),
            ),
        ]
        if self.services.layout.solutions_outdated:
            lines.append(self._tr("inspector.solutions_outdated"))
        self.inspector.setText("\n".join(lines))

    def _material_list_label(self, items) -> str:
        seen: list[str] = []
        for item in items:
            name = str(item.material).strip()
            if name and name not in seen:
                seen.append(name)
        if not seen:
            return self._tr("inspector.empty_value")
        return ", ".join(seen)

    def _board_stock_area_mm2(self, project) -> float:
        return sum(
            board.length_mm * board.width_mm * board.quantity
            for board in project.boards
        )

    def _piece_area_mm2(self, project) -> float:
        return sum(piece.length_mm * piece.width_mm for piece in project.pieces)

    def _show_category_inspector(self, category_id: str) -> None:
        if category_id == "boards":
            self._show_boards_category_inspector()
            return
        if category_id == "pieces":
            self._show_pieces_category_inspector()
            return
        if category_id == "solutions":
            self._show_solutions_category_inspector()
            return
        self.clear_inspector()

    def _show_boards_category_inspector(self) -> None:
        project = self.services.projects.current_project
        if project is None:
            return
        remnants = sum(1 for board in project.boards if board.remnant)
        physical = sum(board.quantity for board in project.boards)
        self.inspector.setText(
            "\n".join(
                [
                    self._tr("inspector.title"),
                    "",
                    self._tr("inspector.category_boards"),
                    self._tr("inspector.board_types", n=len(project.boards)),
                    self._tr("inspector.board_physical", n=physical),
                    self._tr("inspector.board_remnants", n=remnants),
                    self._tr(
                        "inspector.materials",
                        items=self._material_list_label(project.boards),
                    ),
                    self._tr(
                        "inspector.stock_area",
                        area=self._format_summary_area(
                            self._board_stock_area_mm2(project)
                        ),
                    ),
                ]
            )
        )

    def _show_pieces_category_inspector(self) -> None:
        project = self.services.projects.current_project
        if project is None:
            return
        placed = sum(
            1
            for piece in project.pieces
            if project.placement_by_piece_id(piece.piece_id) is not None
        )
        self.inspector.setText(
            "\n".join(
                [
                    self._tr("inspector.title"),
                    "",
                    self._tr("inspector.category_pieces"),
                    self._tr("inspector.pieces_total", n=len(project.pieces)),
                    self._tr("inspector.pieces_placed", n=placed),
                    self._tr(
                        "inspector.pieces_unplaced",
                        n=len(project.pieces) - placed,
                    ),
                    self._tr(
                        "inspector.materials",
                        items=self._material_list_label(project.pieces),
                    ),
                    self._tr(
                        "inspector.pieces_area",
                        area=self._format_summary_area(self._piece_area_mm2(project)),
                    ),
                ]
            )
        )

    def _show_solutions_category_inspector(self) -> None:
        project = self.services.projects.current_project
        if project is None:
            return
        layout = self.services.layout
        count = len(layout.solutions)
        lines = [
            self._tr("inspector.title"),
            "",
            self._tr("inspector.category_solutions"),
            self._tr("inspector.solutions_candidates", n=count),
        ]
        if count:
            lines.append(
                self._tr(
                    "inspector.solutions_selected",
                    current=layout.selected_solution_index + 1,
                    total=count,
                )
            )
            if layout.solutions_outdated:
                lines.append(self._tr("inspector.solutions_outdated"))
        else:
            lines.append(self._tr("inspector.solutions_none"))
        self.inspector.setText("\n".join(lines))

    def _new_project(self):
        if not self._confirm_discard_unsaved_changes():
            return

        prefs = self.services.preferences.current
        dialog = NewProjectDialog(
            self,
            name=self._tr("project.untitled"),
            units=prefs.units,
            language=self._ui_language(),
        )
        if dialog.exec() != NewProjectDialog.DialogCode.Accepted:
            return

        data = dialog.project_data()
        if not data["name"]:
            QMessageBox.warning(
                self,
                self._tr("form.new_project"),
                self._tr("dialog.project_name_required"),
            )
            return

        if data["units"] != prefs.units:
            self.services.preferences.update(
                dataclass_replace(prefs, units=data["units"])
            )
            self._apply_preferences()

        self._load_empty_project(name=data["name"])
        self._show_workspace()
        self._emit(
            events.PROJECT_CREATED,
            kind="empty",
            name=data["name"],
        )
        self._status("status.new_project_created", name=data["name"])

    def _new_demo_project(self):
        if not self._confirm_discard_unsaved_changes():
            return

        raised_limit = self._ensure_demo_multi_solution_prefs()
        self._load_demo_project()
        self.services.layout.clear_solutions()
        self._show_workspace()
        self._emit(events.PROJECT_CREATED, kind="demo")
        if raised_limit:
            self._status(
                "status.demo_created_max_solutions_raised",
                n=self.services.preferences.current.max_solutions,
            )
        else:
            self._status("status.demo_created")

    def _ensure_demo_multi_solution_prefs(self) -> bool:
        """Ensure demo can show the comparator (≥2 candidatas).

        UAT often stalls with ``max_solutions=1``: Calcular layout keeps only
        one candidate and PgUp/Comparador look broken. Demo raises the floor
        back to the default when the preference is too low.
        """
        from studio.preferences import DEFAULT_MAX_SOLUTIONS

        prefs = self.services.preferences.current
        if prefs.max_solutions >= 2:
            return False
        try:
            self.services.preferences.update(
                dataclass_replace(prefs, max_solutions=DEFAULT_MAX_SOLUTIONS)
            )
        except OSError:
            return False
        return True

    def _new_from_template(self):
        if not self._confirm_discard_unsaved_changes():
            return

        manager = self.services.project_templates
        manager.refresh()
        templates = manager.list()
        if not templates:
            self._status("status.template_empty")
            QMessageBox.information(
                self,
                self._tr("template.pick_title"),
                self._tr("status.template_empty"),
            )
            return

        dialog = ProjectTemplatePickerDialog(
            templates,
            manager=manager,
            language=self._ui_language(),
            parent=self,
        )
        result = dialog.exec()
        self._sync_template_actions()
        if result != dialog.DialogCode.Accepted:
            return
        name = dialog.selected_name()
        if not name:
            return

        include_placements = False
        if dialog.selected_placement_count() > 0:
            answer = QMessageBox.question(
                self,
                self._tr("template.pick_title"),
                self._tr("template.load_placements"),
            )
            include_placements = answer == QMessageBox.StandardButton.Yes

        project = manager.instantiate(name, include_placements=include_placements)
        self.services.projects.new_project(project)
        self.services.layout.clear_solutions()
        self._clear_command_history()
        self.workspace.reload_project()
        self._reload_explorer()
        self._reload_solution_table()
        self.update_window_title()
        self._show_workspace()
        self._emit(events.PROJECT_CREATED, kind="template", name=name)
        self._status("status.template_loaded", name=name)

    def _save_as_template(self):
        project = self.services.projects.current_project
        if project is None:
            self._status("status.template_missing_project")
            return

        name, accepted = QInputDialog.getText(
            self,
            self._tr("template.save_title"),
            self._tr("template.save_prompt"),
            text=project.name,
        )
        if not accepted:
            return
        name = name.strip()
        if not name:
            QMessageBox.warning(
                self,
                self._tr("template.save_title"),
                self._tr("template.empty_name"),
            )
            return

        include = False
        if project.placements:
            answer = QMessageBox.question(
                self,
                self._tr("template.save_title"),
                self._tr("template.save_placements"),
            )
            include = answer == QMessageBox.StandardButton.Yes

        self.services.project_templates.save_from_project(
            name,
            project,
            include_placements=include,
        )
        self._sync_template_actions()
        self._status("status.template_saved", name=name)

    def _show_whats_new(self) -> None:
        dialog = WhatsNewDialog(language=self._ui_language(), parent=self)
        dialog.exec()

    def _show_explain_solution(self) -> None:
        solution = self.services.layout.selected_solution
        if solution is None:
            self._status("status.calculate_layout_first")
            return
        from boardcomposer.domain.explain_text import format_solution_explanation

        language = self._ui_language()
        text = format_solution_explanation(
            solution,
            strengths_label=self._tr("help.explain_strengths"),
            weaknesses_label=self._tr("help.explain_weaknesses"),
            notes_label=self._tr("help.explain_notes"),
            empty_message=self._tr("help.explain_empty"),
        )
        heading = None
        if self.services.layout.solutions_outdated:
            heading = self._tr("help.explain_solution_outdated_heading")
        dialog = ExplainSolutionDialog(
            text,
            language=language,
            heading=heading,
            parent=self,
        )
        dialog.exec()

    def _show_about(self) -> None:
        dialog = AboutDialog(language=self._ui_language(), parent=self)
        dialog.exec()

    def _show_shortcuts(self) -> None:
        dialog = ShortcutsDialog(language=self._ui_language(), parent=self)
        dialog.exec()

    def _open_documentation(self) -> None:
        from PySide6.QtCore import QUrl
        from PySide6.QtGui import QDesktopServices

        from studio.whats_new import documentation_paths

        paths = documentation_paths()
        path = next(
            (
                candidate
                for key in ("user_guide", "docs_index", "masterplan", "readme")
                if (candidate := paths[key]).is_file()
            ),
            paths["readme"],
        )
        if not path.is_file():
            QMessageBox.warning(
                self,
                self._tr("action.open_docs"),
                self._tr("help.docs_missing", path=str(path)),
            )
            return
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(path.resolve())))
        self._status("status.docs_opened")

    def _add_board(self):
        project = self.services.projects.current_project

        if project is None:
            self._load_empty_project()
            project = self.services.projects.current_project

        if project is None:
            return

        dialog = NewBoardDialog(
            self,
            material=self._default_material(),
            units=self._display_units(),
            language=self._ui_language(),
            catalog=self.services.material_catalog.catalog,
            suggest_catalog_size=True,
        )

        if dialog.exec() != dialog.DialogCode.Accepted:
            return

        data = dialog.board_data()

        if any(board.board_id == data["board_id"] for board in project.boards):
            self._status("status.board_id_exists", id=data["board_id"])
            return

        board = StudioBoard(
            board_id=data["board_id"],
            length_mm=data["length_mm"],
            width_mm=data["width_mm"],
            material=data["material"],
            thickness_mm=data["thickness_mm"],
            quantity=data["quantity"],
        )
        self.services.commands.execute(AddBoardCommand(self.services, board))
        self._remember_catalog_entry(
            data["material"],
            data["thickness_mm"],
            length_mm=data["length_mm"],
            width_mm=data["width_mm"],
        )

        self._mark_project_modified()
        self.workspace.reload_project()
        self._reload_explorer()
        self.update_window_title()
        self.update_undo_redo()

        self._status("status.board_added")

    def _ensure_project_for_import(self) -> StudioProject | None:
        """Return current project, creating an empty one when needed."""
        project = self.services.projects.current_project
        if project is None:
            self._load_empty_project()
            project = self.services.projects.current_project
        return project

    def _open_tabular_import(
        self,
        *,
        dialog_key: str,
        short_key: str,
    ) -> TabularLoadResult | None:
        """Pick CSV/Excel, optional sheet, and load rows; None if cancelled/failed."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            self._tr(dialog_key),
            self._suggested_import_directory(),
            self._tr("dialog.filter_csv_excel"),
        )
        if not file_path:
            return None

        sheet = self._prompt_xlsx_sheet(file_path)
        if sheet is False:
            return None

        loaded = load_tabular_file(file_path, sheet=sheet)
        if not loaded.ok:
            QMessageBox.warning(
                self,
                self._tr(short_key),
                "\n".join(loaded.errors),
            )
            return None
        self._remember_import_directory(file_path)
        return loaded

    def _suggested_import_directory(self) -> str:
        """Prefer last successful import folder when it still exists."""
        directory = self.services.preferences.current.last_import_directory
        if directory:
            folder = Path(directory).expanduser()
            if folder.is_dir():
                return str(folder)
        return ""

    def _remember_import_directory(self, path: str | Path) -> None:
        """Persist the folder of a successful file load for the next import dialog."""
        folder = str(Path(path).expanduser().resolve().parent)
        prefs = self.services.preferences.current
        if prefs.last_import_directory == folder:
            return
        self.services.preferences.update(
            dataclass_replace(prefs, last_import_directory=folder)
        )

    def _suggested_project_directory(self) -> str:
        """Prefer last successful project folder when it still exists."""
        directory = self.services.preferences.current.last_project_directory
        if directory:
            folder = Path(directory).expanduser()
            if folder.is_dir():
                return str(folder)
        return ""

    def _suggested_project_path(self, default_filename: str) -> str:
        """Prefer last project folder for Save As when it still exists."""
        directory = self._suggested_project_directory()
        if directory:
            return str(Path(directory) / default_filename)
        return default_filename

    def _remember_project_directory(self, path: str | Path) -> None:
        """Persist the folder of a successful open/save for the next dialog."""
        folder = str(Path(path).expanduser().resolve().parent)
        prefs = self.services.preferences.current
        if prefs.last_project_directory == folder:
            return
        self.services.preferences.update(
            dataclass_replace(prefs, last_project_directory=folder)
        )

    def _suggested_diff_directory(self) -> str:
        """Prefer last browsed diff folder when it still exists."""
        directory = self.services.preferences.current.last_diff_directory
        if directory:
            folder = Path(directory).expanduser()
            if folder.is_dir():
                return str(folder)
        return ""

    def _remember_diff_directory(self, path: str | Path) -> None:
        """Persist the folder of a browsed .bcproj for the next diff dialog."""
        folder = str(Path(path).expanduser().resolve().parent)
        prefs = self.services.preferences.current
        if prefs.last_diff_directory == folder:
            return
        self.services.preferences.update(
            dataclass_replace(prefs, last_diff_directory=folder)
        )

    def _suggested_export_templates_directory(self) -> str:
        """Prefer last successful export-templates pack folder when it exists."""
        directory = self.services.preferences.current.last_export_templates_directory
        if directory:
            folder = Path(directory).expanduser()
            if folder.is_dir():
                return str(folder)
        return ""

    def _remember_export_templates_directory(self, path: str | Path) -> None:
        """Persist the folder of a successful templates pack for the next dialog."""
        folder = str(Path(path).expanduser().resolve().parent)
        prefs = self.services.preferences.current
        if prefs.last_export_templates_directory == folder:
            return
        self.services.preferences.update(
            dataclass_replace(prefs, last_export_templates_directory=folder)
        )

    def _suggested_material_catalog_directory(self) -> str:
        """Prefer last successful catalog pack folder when it exists."""
        directory = self.services.preferences.current.last_material_catalog_directory
        if directory:
            folder = Path(directory).expanduser()
            if folder.is_dir():
                return str(folder)
        return ""

    def _remember_material_catalog_directory(self, path: str | Path) -> None:
        """Persist the folder of a successful catalog pack for the next dialog."""
        folder = str(Path(path).expanduser().resolve().parent)
        prefs = self.services.preferences.current
        if prefs.last_material_catalog_directory == folder:
            return
        self.services.preferences.update(
            dataclass_replace(prefs, last_material_catalog_directory=folder)
        )

    def _suggested_preferences_directory(self) -> str:
        """Prefer last successful prefs pack folder when it exists."""
        directory = self.services.preferences.current.last_preferences_directory
        if directory:
            folder = Path(directory).expanduser()
            if folder.is_dir():
                return str(folder)
        return ""

    def _remember_preferences_directory(self, path: str | Path) -> None:
        """Persist the folder of a successful prefs pack for the next dialog."""
        folder = str(Path(path).expanduser().resolve().parent)
        prefs = self.services.preferences.current
        if prefs.last_preferences_directory == folder:
            return
        self.services.preferences.update(
            dataclass_replace(prefs, last_preferences_directory=folder)
        )

    def _resolve_import_headers_interactive(
        self,
        *,
        kind: str,
        fieldnames: list[str] | tuple[str, ...],
        aliases: dict[str, tuple[str, ...]],
        required_fields: tuple[str, ...],
        field_order: tuple[str, ...],
    ) -> dict[str, str] | None:
        """Resolve headers via aliases, templates, then manual mapping if needed."""
        header_map = resolve_header_map(fieldnames, aliases)
        missing = missing_required_fields(header_map, required_fields)
        if missing:
            header_map, missing = self._apply_import_template(
                kind=kind,
                fieldnames=fieldnames,
                header_map=header_map,
                required_fields=required_fields,
            )
        if missing:
            mapped = self._prompt_column_mapping(
                kind=kind,
                fieldnames=fieldnames,
                field_order=field_order,
                required_fields=required_fields,
                initial_map=header_map,
                missing_fields=missing,
            )
            if mapped is None:
                return None
            header_map = mapped
        return header_map

    def _finish_csv_import(
        self,
        *,
        kind: str,
        count: int,
        reason: str,
        status_key: str,
    ) -> None:
        """Reload UI and announce a completed CSV/Excel import."""
        self._mark_project_modified(reason=reason)
        self.workspace.reload_project()
        self._reload_explorer()
        self.update_window_title()
        self.update_undo_redo()
        self._emit(events.CSV_IMPORTED, kind=kind, count=count)
        self._status(status_key, 5000, n=count)

    def _import_boards_from_csv(self) -> None:
        project = self._ensure_project_for_import()
        if project is None:
            return

        loaded = self._open_tabular_import(
            dialog_key="dialog.import_boards",
            short_key="dialog.import_boards_short",
        )
        if loaded is None:
            return

        header_map = self._resolve_import_headers_interactive(
            kind="boards",
            fieldnames=loaded.fieldnames,
            aliases=BOARD_HEADER_ALIASES,
            required_fields=BOARD_REQUIRED_FIELDS,
            field_order=BOARD_FIELD_ORDER,
        )
        if header_map is None:
            return

        existing_ids = casefolded_board_ids(project)
        result = import_boards_from_rows(
            loaded.fieldnames,
            loaded.rows,
            existing_ids=existing_ids,
            header_map=header_map,
        )
        if result.file_errors:
            QMessageBox.warning(
                self,
                self._tr("dialog.import_boards_short"),
                "\n".join(result.file_errors),
            )
            return

        dialog = ImportBoardsPreviewDialog(result, self, language=self._ui_language())
        if dialog.exec() != dialog.DialogCode.Accepted:
            return

        boards = list(result.valid_boards)
        if not boards:
            self._status("status.boards_imported", 5000, n=0)
            return

        self.services.commands.execute(ImportBoardsCommand(self.services, boards))
        self._finish_csv_import(
            kind="boards",
            count=len(boards),
            reason="boards_imported",
            status_key="status.boards_imported",
        )

    def _import_pieces_from_csv(self) -> None:
        project = self._ensure_project_for_import()
        if project is None:
            return

        self._show_workspace()

        loaded = self._open_tabular_import(
            dialog_key="dialog.import_pieces",
            short_key="dialog.import_pieces_short",
        )
        if loaded is None:
            return

        header_map = self._resolve_import_headers_interactive(
            kind="pieces",
            fieldnames=loaded.fieldnames,
            aliases=PIECE_HEADER_ALIASES,
            required_fields=PIECE_REQUIRED_FIELDS,
            field_order=PIECE_FIELD_ORDER,
        )
        if header_map is None:
            return

        existing_ids = casefolded_piece_ids(project)
        result = import_pieces_from_rows(
            loaded.fieldnames,
            loaded.rows,
            existing_ids=existing_ids,
            header_map=header_map,
        )
        if result.file_errors:
            QMessageBox.warning(
                self,
                self._tr("dialog.import_pieces_short"),
                "\n".join(result.file_errors),
            )
            return

        dialog = ImportPiecesPreviewDialog(result, self, language=self._ui_language())
        if dialog.exec() != dialog.DialogCode.Accepted:
            return

        pieces = list(result.valid_pieces)
        if not pieces:
            self._status("status.pieces_imported", 5000, n=0)
            return

        placements: list[StudioPlacement] = []
        piece_lookup = {piece.piece_id: piece for piece in project.pieces}
        piece_lookup.update({piece.piece_id: piece for piece in pieces})
        for piece in pieces:
            x_mm, y_mm = self._find_free_piece_position(
                piece.length_mm,
                piece.width_mm,
                extra_placements=placements,
                piece_lookup=piece_lookup,
            )
            placements.append(
                StudioPlacement(
                    piece_id=piece.piece_id,
                    x_mm=x_mm,
                    y_mm=y_mm,
                    rotated=False,
                    rotation=0,
                    board_id=project.boards[0].board_id if project.boards else None,
                    board_instance=0,
                    stock_panel_index=0 if project.boards else None,
                )
            )

        self.services.commands.execute(
            ImportPiecesCommand(self.services, pieces, placements)
        )
        self._finish_csv_import(
            kind="pieces",
            count=len(pieces),
            reason="pieces_imported",
            status_key="status.pieces_imported",
        )

    def _prompt_xlsx_sheet(self, file_path: str) -> str | None | bool:
        """Return sheet name, None for default/first, or False if cancelled."""
        suffix = Path(file_path).suffix.casefold()
        if suffix not in {".xlsx", ".xlsm"}:
            return None
        sheets = list_xlsx_sheets(file_path)
        if len(sheets) <= 1:
            return None
        names = [sheet.name for sheet in sheets]
        choice, ok = QInputDialog.getItem(
            self,
            self._tr("import.sheet_title"),
            self._tr("import.sheet_label"),
            names,
            0,
            False,
        )
        if not ok:
            return False
        return choice

    def _apply_import_template(
        self,
        *,
        kind: str,
        fieldnames: list[str] | tuple[str, ...],
        header_map: dict[str, str],
        required_fields: tuple[str, ...],
    ) -> tuple[dict[str, str], list[str]]:
        """Merge a saved mapping template when it covers required fields."""
        template = self.services.import_templates.find_applicable(
            kind,
            fieldnames,
            required_fields,
        )
        if template is None:
            missing = missing_required_fields(header_map, required_fields)
            return header_map, missing

        merged = {
            **header_map,
            **sanitize_header_map(template.header_map, fieldnames),
        }
        missing = missing_required_fields(merged, required_fields)
        if not missing:
            self._status(
                "status.import_template_applied",
                5000,
                name=template.name,
            )
        return merged, missing

    def _prompt_column_mapping(
        self,
        *,
        kind: str,
        fieldnames: list[str] | tuple[str, ...],
        field_order: tuple[str, ...],
        required_fields: tuple[str, ...],
        initial_map: dict[str, str],
        missing_fields: list[str],
    ) -> dict[str, str] | None:
        """Ask the user to map file headers; return None if cancelled."""
        dialog = ImportColumnMappingDialog(
            fieldnames=fieldnames,
            field_order=field_order,
            required_fields=required_fields,
            initial_map=initial_map,
            missing_fields=missing_fields,
            templates_manager=self.services.import_templates,
            kind=kind,
            language=self._ui_language(),
            parent=self,
        )
        if dialog.exec() != dialog.DialogCode.Accepted:
            return None
        mapped = dialog.header_map()
        still_missing = missing_required_fields(mapped, required_fields)
        if still_missing:
            QMessageBox.warning(
                self,
                self._tr("import.mapping_title"),
                self._tr(
                    "import.mapping_incomplete",
                    fields=", ".join(still_missing),
                ),
            )
            return None
        self._maybe_save_import_template(kind, mapped)
        return mapped

    def _maybe_save_import_template(
        self, kind: str, header_map: dict[str, str]
    ) -> None:
        """Offer to persist the confirmed mapping as a reusable template."""
        answer = QMessageBox.question(
            self,
            self._tr("import.mapping_save_title"),
            self._tr("import.mapping_save_prompt"),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
        name, ok = QInputDialog.getText(
            self,
            self._tr("import.mapping_save_title"),
            self._tr("import.mapping_save_name"),
        )
        if not ok or not name.strip():
            return
        try:
            template = self.services.import_templates.save_template(
                kind,
                name,
                header_map,
            )
        except ValueError as exc:
            QMessageBox.warning(
                self,
                self._tr("import.mapping_save_title"),
                str(exc),
            )
            return
        self._status("status.import_template_saved", 5000, name=template.name)

    def _add_piece(self):
        project = self.services.projects.current_project

        if project is None:
            self._load_empty_project()
            project = self.services.projects.current_project

        if project is None:
            return

        dialog = NewPieceDialog(
            self,
            material=self._default_material(),
            units=self._display_units(),
            language=self._ui_language(),
            catalog=self.services.material_catalog.catalog,
        )

        if dialog.exec() != dialog.DialogCode.Accepted:
            return

        data = dialog.piece_data()

        new_piece_id = data["piece_id"].strip()

        if not new_piece_id:
            self._status("status.piece_id_empty")
            return

        existing_ids = casefolded_piece_ids(project, strip=True)

        quantity = data.get("quantity", 1)
        piece_ids = expand_ids_for_quantity(new_piece_id, quantity, existing_ids)

        if piece_ids is None:
            self._status("status.piece_id_exists", id=new_piece_id)
            return

        pieces: list[StudioPiece] = []
        placements: list[StudioPlacement] = []
        piece_lookup = {piece.piece_id: piece for piece in project.pieces}
        for piece_id in piece_ids:
            piece = StudioPiece(
                piece_id=piece_id,
                length_mm=data["length_mm"],
                width_mm=data["width_mm"],
                material=data["material"],
                thickness_mm=data["thickness_mm"],
                grain=data.get("grain", "none"),
            )
            pieces.append(piece)
            piece_lookup[piece_id] = piece
            x_mm, y_mm = self._find_free_piece_position(
                data["length_mm"],
                data["width_mm"],
                extra_placements=placements,
                piece_lookup=piece_lookup,
            )
            placements.append(
                StudioPlacement(
                    piece_id=piece_id,
                    x_mm=x_mm,
                    y_mm=y_mm,
                    rotated=False,
                    rotation=0,
                    board_id=project.boards[0].board_id if project.boards else None,
                    board_instance=0,
                    stock_panel_index=0 if project.boards else None,
                )
            )

        self.services.commands.execute(
            AddPieceCommand(self.services, pieces, placements)
        )
        self._remember_catalog_entry(data["material"], data["thickness_mm"])

        self._mark_project_modified()
        self.workspace.reload_project()
        self._reload_explorer()
        self.update_window_title()
        self.update_undo_redo()

        if len(piece_ids) > 1:
            self._status("status.pieces_added", n=len(piece_ids))
        else:
            self._status("status.piece_added")

    def _grain_label(self, grain: str) -> str:
        if grain_allows_rotation(grain):
            return self._tr("inspector.grain_free")
        return self._tr("inspector.grain_locked")

    def _rotation_label(self, placement) -> str:
        if placement is None:
            return self._tr("inspector.empty_value")
        try:
            angle = int(placement.rotation) % 180
        except (TypeError, ValueError, AttributeError):
            angle = 0
        if bool(getattr(placement, "rotated", False)) and angle == 0:
            angle = 90
        return f"{angle}°"

    def _panel_info_text(self, project, placement) -> str:
        """Return a human-readable label for a placement's physical panel."""
        if placement is None or placement.board_id is None:
            return self._tr("inspector.no_panel")

        board = next(
            (board for board in project.boards if board.board_id == placement.board_id),
            None,
        )
        quantity = board.quantity if board is not None else 1

        if quantity > 1:
            return self._tr(
                "inspector.panel_instance",
                board=placement.board_id,
                instance=placement.board_instance + 1,
                quantity=quantity,
            )

        return placement.board_id

    def refresh_inspector_for_piece(self, piece_id: str):
        """Refresh inspector panel for the selected piece."""
        project = self.services.projects.current_project
        if project is None:
            return

        try:
            piece = project.piece_by_id(piece_id)
        except KeyError:
            # Stale explorer/canvas selection after undo without a tree reload.
            self.clear_inspector()
            return

        placement = next(
            (
                placement
                for placement in project.placements
                if placement.piece_id == piece_id
            ),
            None,
        )

        if placement is None:
            self.inspector.setText(
                f"{self._tr('inspector.title')}\n\n"
                f"{self._tr('inspector.piece')}: {piece.piece_id}\n"
                f"{self._tr('inspector.dimensions')}: "
                f"{self._format_size(piece.length_mm, piece.width_mm)}\n"
                f"{self._tr('inspector.piece_area')}: "
                f"{self._format_summary_area(piece.length_mm * piece.width_mm)}\n"
                f"{self._tr('inspector.thickness')}: "
                f"{self._format_length(piece.thickness_mm)}\n"
                f"{self._tr('inspector.rotation')}: "
                f"{self._rotation_label(None)}\n"
                f"{self._tr('inspector.material')}: {piece.material}\n"
                f"{self._tr('inspector.grain')}: {self._grain_label(piece.grain)}\n"
                f"{self._tr('inspector.unplaced')}\n"
                f"{self._tr('inspector.place_hint')}"
            )
            return

        self.inspector.setText(
            f"{self._tr('inspector.title')}\n\n"
            f"{self._tr('inspector.piece')}: {piece.piece_id}\n"
            f"{self._tr('inspector.dimensions')}: "
            f"{self._format_size(piece.length_mm, piece.width_mm)}\n"
            f"{self._tr('inspector.piece_area')}: "
            f"{self._format_summary_area(piece.length_mm * piece.width_mm)}\n"
            f"{self._tr('inspector.thickness')}: "
            f"{self._format_length(piece.thickness_mm)}\n"
            f"{self._tr('inspector.rotation')}: "
            f"{self._rotation_label(placement)}\n"
            f"{self._tr('inspector.position')}: "
            f"{self._format_length(placement.x_mm)}, "
            f"{self._format_length(placement.y_mm)}\n"
            f"{self._tr('inspector.board')}: "
            f"{self._panel_info_text(project, placement)}\n"
            f"{self._tr('inspector.material')}: {piece.material}\n"
            f"{self._tr('inspector.grain')}: {self._grain_label(piece.grain)}"
        )

    def update_window_title(self):
        """Update the window title from the current project state."""
        project = self.services.projects.current_project
        marker = "● " if self.services.projects.is_modified else ""

        if project is None:
            self.setWindowTitle("BoardComposer Studio")
        else:
            self.setWindowTitle(f"{marker}BoardComposer Studio — {project.name}")
        self._update_project_path_status()
        self._update_placed_status()
        self._update_omitted_status()
        self._update_boards_status()
        self._update_board_thickness_status()
        self._update_board_material_status()
        self._update_board_utilization_status()
        self._update_solution_status()
        self._update_offcuts_status()
        self._update_kerf_status()
        self._sync_project_file_actions()
        self._sync_generate_actions()
        self._sync_view_actions()
        self._sync_edit_selection_actions()
        self._sync_template_actions()

    def _sync_project_file_actions(self) -> None:
        """Enable save/rename/template only when a project is open."""
        has_project = self.services.projects.current_project is not None
        need_project = self._tr("status.nothing_to_save")
        need_rename = self._tr("status.nothing_to_rename")
        need_template = self._tr("status.template_missing_project")

        pairs = (
            ("save", "tip.save", need_project),
            ("save_as", "tip.save_as", need_project),
            ("save_as_template", "tip.save_as_template", need_template),
            ("rename_project", "tip.rename_project", need_rename),
            (
                "edit_project_metadata",
                "tip.edit_project_metadata",
                self._tr("status.nothing_to_edit_metadata"),
            ),
            (
                "edit_project_kerf",
                "tip.edit_project_kerf",
                self._tr("status.nothing_to_edit_kerf"),
            ),
            (
                "copy_project_kerf",
                "tip.copy_project_kerf",
                self._tr("status.nothing_to_copy_kerf"),
            ),
        )
        for key, tip_key, disabled_tip in pairs:
            action = self._actions.get(key)
            if action is None:
                continue
            action.setEnabled(has_project)
            tip = (
                with_native_shortcuts(self._tr(tip_key))
                if has_project
                else disabled_tip
            )
            action.setStatusTip(tip)

    def _sync_template_actions(self) -> None:
        """Enable «Nuevo desde plantilla» only when templates exist."""
        manager = self.services.project_templates
        manager.refresh()
        has_templates = bool(manager.list())
        action = self._actions.get("new_from_template")
        if action is not None:
            action.setEnabled(has_templates)
            action.setStatusTip(
                with_native_shortcuts(self._tr("tip.new_from_template"))
                if has_templates
                else self._tr("status.template_empty")
            )
        if hasattr(self, "welcome"):
            self.welcome.set_has_templates(has_templates)

    def _sync_generate_actions(self) -> None:
        """Enable layout calculation when project has boards and pieces."""
        project = self.services.projects.current_project
        solve = self._actions.get("solve_layout")
        if solve is None:
            return
        if project is None:
            solve.setEnabled(False)
            solve.setStatusTip(self._tr("status.nothing_to_solve"))
            return
        has_boards = bool(project.boards)
        has_pieces = bool(project.pieces)
        can_solve = has_boards and has_pieces
        solve.setEnabled(can_solve)
        if can_solve and self.services.layout.solutions_outdated:
            tip = with_native_shortcuts(self._tr("tip.solve_layout_outdated"))
        elif can_solve:
            tip = with_native_shortcuts(self._tr("tip.solve_layout"))
        elif not has_boards and not has_pieces:
            tip = self._tr("status.solve_needs_inventory")
        elif not has_boards:
            tip = self._tr("status.solve_needs_boards")
        else:
            tip = self._tr("status.solve_needs_pieces")
        solve.setStatusTip(tip)

    def _update_project_path_status(self) -> None:
        """Refresh the permanent project-path widget and reveal action."""
        label = getattr(self, "_project_path_label", None)
        filename = self.services.projects.filename
        if label is not None:
            dirty = self.services.projects.is_modified
            prefix = "● " if dirty else ""
            if filename:
                label.setText(f"{prefix}{Path(filename).name}")
                tip_key = (
                    "tip.status_project_path_dirty"
                    if dirty
                    else "tip.status_project_path"
                )
                label.setToolTip(
                    with_native_shortcuts(self._tr(tip_key, path=filename))
                )
                label.setCursor(Qt.CursorShape.PointingHandCursor)
            else:
                label.setText(f"{prefix}{self._tr('status.project_unsaved')}")
                label.setToolTip(
                    with_native_shortcuts(self._tr("tip.status_project_unsaved"))
                )
                label.setCursor(Qt.CursorShape.ArrowCursor)
        reveal = self._actions.get("reveal_project_folder")
        if reveal is not None:
            has_file = bool(filename)
            reveal.setEnabled(has_file)
            tip = (
                with_native_shortcuts(self._tr("tip.reveal_project_folder"))
                if has_file
                else self._tr("status.project_folder_unavailable")
            )
            reveal.setStatusTip(tip)
        copy_path = self._actions.get("copy_project_path")
        if copy_path is not None:
            has_file = bool(filename)
            copy_path.setEnabled(has_file)
            tip = (
                with_native_shortcuts(self._tr("tip.copy_project_path"))
                if has_file
                else self._tr("status.project_path_unavailable")
            )
            copy_path.setStatusTip(tip)
        restore = self._actions.get("restore_local_revision")
        if restore is not None:
            has_revs = bool(filename and list_revisions(filename))
            restore.setEnabled(has_revs)
            if has_revs:
                tip = with_native_shortcuts(self._tr("tip.restore_local_revision"))
            elif filename:
                tip = self._tr("status.revision_restore_empty")
            else:
                tip = self._tr("status.revision_restore_no_file")
            restore.setStatusTip(tip)
        backup = self._actions.get("export_revision_backup")
        if backup is not None:
            has_file = bool(filename)
            backup.setEnabled(has_file)
            tip = (
                with_native_shortcuts(self._tr("tip.export_revision_backup"))
                if has_file
                else self._tr("status.revision_backup_no_file")
            )
            backup.setStatusTip(tip)

    def _placed_piece_counts(self) -> tuple[int, int]:
        """Return pieces that have a placement, and the inventory total."""
        project = self.services.projects.current_project
        if project is None:
            return 0, 0
        placed = sum(
            1
            for piece in project.pieces
            if project.placement_by_piece_id(piece.piece_id) is not None
        )
        return placed, len(project.pieces)

    def _physical_board_count(self) -> int:
        """Sum of board quantities. Types do not count as extra sheets."""
        project = self.services.projects.current_project
        if project is None:
            return 0
        return sum(board.quantity for board in project.boards)

    def _update_placed_status(self) -> None:
        """Refresh placed/total on the status bar (IDE-0060)."""
        self._sync_copy_placed_pieces_action()
        label = getattr(self, "_placed_label", None)
        if label is None:
            return
        placed, total = self._placed_piece_counts()
        label.setText(self._tr("status.placed_pieces", placed=placed, total=total))
        tip_key = (
            "tip.status_placed_pieces_click"
            if placed > 0
            else "tip.status_placed_pieces"
        )
        label.setToolTip(
            with_native_shortcuts(self._tr(tip_key, placed=placed, total=total))
        )
        label.setCursor(
            Qt.CursorShape.PointingHandCursor
            if placed > 0
            else Qt.CursorShape.ArrowCursor
        )

    def _omitted_piece_ids(self) -> list[str]:
        """Inventory piece ids without a placement. Stray placements do not count."""
        project = self.services.projects.current_project
        if project is None:
            return []
        return [
            piece.piece_id
            for piece in project.pieces
            if project.placement_by_piece_id(piece.piece_id) is None
        ]

    def _omitted_piece_count(self) -> int:
        """Inventory pieces without a placement. Stray placements do not count."""
        return len(self._omitted_piece_ids())

    def _update_omitted_status(self) -> None:
        """Show unplaced inventory pieces on the status bar (IDE-0079)."""
        self._sync_copy_omitted_pieces_action()
        label = getattr(self, "_omitted_label", None)
        if label is None:
            return
        count = self._omitted_piece_count()
        if count <= 0:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.omitted_pieces", n=count))
        label.setToolTip(self._tr("tip.status_omitted_pieces", n=count))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_offcut_count(self) -> int:
        """Offcuts reported by the selected solution. None means zero."""
        solution = self.services.layout.selected_solution
        if solution is None:
            return 0
        return len(solution.offcuts)

    def _offcut_owner_board_ids(self) -> list[str] | None:
        """Stock boards that own the selected solution's offcuts.

        ``None`` means an offcut index does not map to a project board.
        """
        solution = self.services.layout.selected_solution
        project = self.services.projects.current_project
        if solution is None or project is None or not solution.offcuts:
            return []
        ids: list[str] = []
        for offcut in solution.offcuts:
            index = offcut.panel_reference.stock_panel_index
            if index < 0 or index >= len(project.boards):
                return None
            board_id = project.boards[index].board_id
            if board_id not in ids:
                ids.append(board_id)
        return ids

    def _select_offcut_boards(self, board_ids: list[str]) -> None:
        """Select the boards that own the offcuts. Does not fit or promote."""
        if len(board_ids) == 1:
            self.select_explorer_board(board_ids[0])
            return
        self.workspace.clear_piece_selection()
        self.workspace.focus_board(board_ids[0])
        self._show_board_inspector(board_ids[0])
        blocked = self.explorer.blockSignals(True)
        self.explorer.setSelectionMode(
            QAbstractItemView.SelectionMode.ExtendedSelection
        )
        try:
            self.explorer.clearSelection()
            items = []
            for board_id in board_ids:
                item = self._find_explorer_item_by_role(f"board:{board_id}")
                if item is not None:
                    items.append(item)
            if not items:
                return
            self.explorer.setCurrentItem(items[0])
            for item in items:
                item.setSelected(True)
            self.explorer.scrollToItem(items[0])
        finally:
            self.explorer.blockSignals(blocked)

    def _selected_solution_index_label(self) -> tuple[int, int] | None:
        """Return the 1-based index and total, or None when none apply."""
        layout = self.services.layout
        total = len(layout.solutions)
        if total <= 0:
            return None
        index = layout.selected_solution_index
        if index < 0 or index >= total:
            return None
        return index + 1, total

    def _selected_solution_waste_text(self) -> str | None:
        """Format internal gaps of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return f"{solution.waste_ratio:.1%}"

    def _update_solution_waste_status(self) -> None:
        """Show internal gaps of the selected solution (IDE-0098)."""
        self._sync_copy_solution_waste_action()
        label = getattr(self, "_solution_waste_label", None)
        if label is None:
            return
        value = self._selected_solution_waste_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_waste", value=value))
        label.setToolTip(self._tr("tip.status_solution_waste", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_strategy_text(self) -> str | None:
        """Strategy name of the current layout, or None without a solution."""
        if self._selected_solution_index_label() is None:
            return None
        if self.services.layout.selected_solution is None:
            return None
        name = self.services.layout.strategy_name
        if not name:
            return self._tr("inspector.strategy_unknown")
        return name

    def _update_solution_strategy_status(self) -> None:
        """Show the strategy of the selected solution (IDE-0103)."""
        self._sync_copy_solution_strategy_action()
        label = getattr(self, "_solution_strategy_label", None)
        if label is None:
            return
        name = self._selected_solution_strategy_text()
        if name is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_strategy", name=name))
        label.setToolTip(self._tr("tip.status_solution_strategy", name=name))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_piece_count(self) -> int | None:
        """Placements in the selected solution, or None without one."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return len(solution.placements)

    def _update_solution_pieces_status(self) -> None:
        """Show pieces of the selected solution (IDE-0106)."""
        self._sync_copy_solution_pieces_action()
        label = getattr(self, "_solution_pieces_label", None)
        if label is None:
            return
        count = self._selected_solution_piece_count()
        if count is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_pieces", n=count))
        label.setToolTip(self._tr("tip.status_solution_pieces", n=count))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_omitted_count(self) -> int | None:
        """Omitted pieces of the selected solution, or None without one."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return len(solution.omitted_piece_ids)

    def _update_solution_omitted_status(self) -> None:
        """Show omitted pieces of the selected solution (IDE-0109)."""
        self._sync_copy_solution_omitted_action()
        label = getattr(self, "_solution_omitted_label", None)
        if label is None:
            return
        count = self._selected_solution_omitted_count()
        if count is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_omitted", n=count))
        label.setToolTip(self._tr("tip.status_solution_omitted", n=count))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_panel_count(self) -> int | None:
        """Panels consumed by the selected solution, or None without one."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return len(solution.panel_references)

    def _update_solution_panels_status(self) -> None:
        """Show panels consumed by the selected solution (IDE-0112)."""
        self._sync_copy_solution_panels_action()
        label = getattr(self, "_solution_panels_label", None)
        if label is None:
            return
        count = self._selected_solution_panel_count()
        if count is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_panels", n=count))
        label.setToolTip(self._tr("tip.status_solution_panels", n=count))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_score_text(self) -> str | None:
        """Formatted score of the selected solution, or None without one."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return f"{solution.score.total:.2f}"

    def _update_solution_score_status(self) -> None:
        """Show score of the selected solution (IDE-0115)."""
        self._sync_copy_solution_score_action()
        label = getattr(self, "_solution_score_label", None)
        if label is None:
            return
        value = self._selected_solution_score_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_score", value=value))
        label.setToolTip(self._tr("tip.status_solution_score", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_board_waste_text(self) -> str | None:
        """Formatted unused board ratio of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return f"{self.services.layout.board_waste_ratio(solution):.1%}"

    def _update_solution_board_waste_status(self) -> None:
        """Show unused board ratio of the selected solution (IDE-0118)."""
        self._sync_copy_solution_board_waste_action()
        label = getattr(self, "_solution_board_waste_label", None)
        if label is None:
            return
        value = self._selected_solution_board_waste_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_board_waste", value=value))
        label.setToolTip(self._tr("tip.status_solution_board_waste", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_length_text(self) -> str | None:
        """Formatted total length of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return self._format_length(solution.total_length_mm)

    def _update_solution_length_status(self) -> None:
        """Show total length of the selected solution (IDE-0121)."""
        self._sync_copy_solution_length_action()
        label = getattr(self, "_solution_length_label", None)
        if label is None:
            return
        length = self._selected_solution_length_text()
        if length is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_length", length=length))
        label.setToolTip(self._tr("tip.status_solution_length", length=length))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_width_text(self) -> str | None:
        """Formatted total width of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return self._format_length(solution.total_width_mm)

    def _update_solution_width_status(self) -> None:
        """Show total width of the selected solution (IDE-0124)."""
        self._sync_copy_solution_width_action()
        label = getattr(self, "_solution_width_label", None)
        if label is None:
            return
        length = self._selected_solution_width_text()
        if length is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_width", length=length))
        label.setToolTip(self._tr("tip.status_solution_width", length=length))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_used_area_text(self) -> str | None:
        """Formatted used area of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return self._format_area(solution.used_area_mm2)

    def _update_solution_used_area_status(self) -> None:
        """Show used area of the selected solution (IDE-0127)."""
        self._sync_copy_solution_used_area_action()
        label = getattr(self, "_solution_used_area_label", None)
        if label is None:
            return
        area = self._selected_solution_used_area_text()
        if area is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_used_area", area=area))
        label.setToolTip(self._tr("tip.status_solution_used_area", area=area))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_offcut_area_text(self) -> str | None:
        """Formatted offcut area of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return self._format_area(solution.total_offcut_area_mm2)

    def _update_solution_offcut_area_status(self) -> None:
        """Show offcut area of the selected solution (IDE-0130)."""
        self._sync_copy_solution_offcut_area_action()
        label = getattr(self, "_solution_offcut_area_label", None)
        if label is None:
            return
        area = self._selected_solution_offcut_area_text()
        if area is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_offcut_area", area=area))
        label.setToolTip(self._tr("tip.status_solution_offcut_area", area=area))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_bounding_area_text(self) -> str | None:
        """Formatted bounding area of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return self._format_area(solution.bounding_area_mm2)

    def _update_solution_bounding_area_status(self) -> None:
        """Show bounding area of the selected solution (IDE-0133)."""
        self._sync_copy_solution_bounding_area_action()
        label = getattr(self, "_solution_bounding_area_label", None)
        if label is None:
            return
        area = self._selected_solution_bounding_area_text()
        if area is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_bounding_area", area=area))
        label.setToolTip(self._tr("tip.status_solution_bounding_area", area=area))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_waste_area_text(self) -> str | None:
        """Formatted internal-gap area of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return self._format_area(solution.waste_area_mm2)

    def _update_solution_waste_area_status(self) -> None:
        """Show internal-gap area of the selected solution (IDE-0136)."""
        self._sync_copy_solution_waste_area_action()
        label = getattr(self, "_solution_waste_area_label", None)
        if label is None:
            return
        area = self._selected_solution_waste_area_text()
        if area is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_waste_area", area=area))
        label.setToolTip(self._tr("tip.status_solution_waste_area", area=area))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_board_waste_area_text(self) -> str | None:
        """Formatted unused board area of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return self._format_area(self.services.layout.board_waste_area_mm2(solution))

    def _update_solution_board_waste_area_status(self) -> None:
        """Show unused board area of the selected solution (IDE-0139)."""
        self._sync_copy_solution_board_waste_area_action()
        label = getattr(self, "_solution_board_waste_area_label", None)
        if label is None:
            return
        area = self._selected_solution_board_waste_area_text()
        if area is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_board_waste_area", area=area))
        label.setToolTip(self._tr("tip.status_solution_board_waste_area", area=area))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_panel_area_text(self) -> str | None:
        """Formatted consumed panel area of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return self._format_area(self.services.layout.board_total_area_mm2(solution))

    def _update_solution_panel_area_status(self) -> None:
        """Show consumed panel area of the selected solution (IDE-0142)."""
        self._sync_copy_solution_panel_area_action()
        label = getattr(self, "_solution_panel_area_label", None)
        if label is None:
            return
        area = self._selected_solution_panel_area_text()
        if area is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_panel_area", area=area))
        label.setToolTip(self._tr("tip.status_solution_panel_area", area=area))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_board_utilization_text(self) -> str | None:
        """Formatted board utilization ratio of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return f"{self.services.layout.board_utilization_ratio(solution):.1%}"

    def _update_solution_board_utilization_status(self) -> None:
        """Show board utilization ratio of the selected solution (IDE-0145)."""
        self._sync_copy_solution_board_utilization_action()
        label = getattr(self, "_solution_board_utilization_label", None)
        if label is None:
            return
        value = self._selected_solution_board_utilization_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_board_utilization", value=value))
        label.setToolTip(self._tr("tip.status_solution_board_utilization", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_rotated_count(self) -> int | None:
        """Number of rotated pieces in the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return sum(1 for placement in solution.placements if placement.rotated)

    def _update_solution_rotated_status(self) -> None:
        """Show rotated piece count of the selected solution (IDE-0148)."""
        self._sync_copy_solution_rotated_action()
        label = getattr(self, "_solution_rotated_label", None)
        if label is None:
            return
        count = self._selected_solution_rotated_count()
        if count is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_rotated", n=count))
        label.setToolTip(self._tr("tip.status_solution_rotated", n=count))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_unrotated_count(self) -> int | None:
        """Number of unrotated pieces in the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return sum(1 for placement in solution.placements if not placement.rotated)

    def _update_solution_unrotated_status(self) -> None:
        """Show unrotated piece count of the selected solution (IDE-0151)."""
        self._sync_copy_solution_unrotated_action()
        label = getattr(self, "_solution_unrotated_label", None)
        if label is None:
            return
        count = self._selected_solution_unrotated_count()
        if count is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_unrotated", n=count))
        label.setToolTip(self._tr("tip.status_solution_unrotated", n=count))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_rotated_ratio_text(self) -> str | None:
        """Formatted rotated piece ratio of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        total = len(solution.placements)
        if total <= 0:
            return f"{0.0:.1%}"
        rotated = sum(1 for placement in solution.placements if placement.rotated)
        return f"{rotated / total:.1%}"

    def _update_solution_rotated_ratio_status(self) -> None:
        """Show rotated piece ratio of the selected solution (IDE-0154)."""
        self._sync_copy_solution_rotated_ratio_action()
        label = getattr(self, "_solution_rotated_ratio_label", None)
        if label is None:
            return
        value = self._selected_solution_rotated_ratio_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_rotated_ratio", value=value))
        label.setToolTip(self._tr("tip.status_solution_rotated_ratio", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_unrotated_ratio_text(self) -> str | None:
        """Formatted unrotated piece ratio of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        total = len(solution.placements)
        if total <= 0:
            return f"{0.0:.1%}"
        unrotated = sum(1 for placement in solution.placements if not placement.rotated)
        return f"{unrotated / total:.1%}"

    def _update_solution_unrotated_ratio_status(self) -> None:
        """Show unrotated piece ratio of the selected solution (IDE-0157)."""
        self._sync_copy_solution_unrotated_ratio_action()
        label = getattr(self, "_solution_unrotated_ratio_label", None)
        if label is None:
            return
        value = self._selected_solution_unrotated_ratio_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_unrotated_ratio", value=value))
        label.setToolTip(self._tr("tip.status_solution_unrotated_ratio", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_bounding_utilization_text(self) -> str | None:
        """Formatted bounding utilization ratio of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        if solution.bounding_area_mm2 <= 0:
            return f"{0.0:.1%}"
        ratio = max(0.0, min(1.0, 1.0 - solution.waste_ratio))
        return f"{ratio:.1%}"

    def _update_solution_bounding_utilization_status(self) -> None:
        """Show bounding utilization ratio of the selected solution (IDE-0160)."""
        self._sync_copy_solution_bounding_utilization_action()
        label = getattr(self, "_solution_bounding_utilization_label", None)
        if label is None:
            return
        value = self._selected_solution_bounding_utilization_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_bounding_utilization", value=value))
        label.setToolTip(
            self._tr("tip.status_solution_bounding_utilization", value=value)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_offcut_ratio_text(self) -> str | None:
        """Formatted offcut ratio of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return f"{self.services.layout.board_offcut_ratio(solution):.1%}"

    def _update_solution_offcut_ratio_status(self) -> None:
        """Show offcut ratio of the selected solution (IDE-0163)."""
        self._sync_copy_solution_offcut_ratio_action()
        label = getattr(self, "_solution_offcut_ratio_label", None)
        if label is None:
            return
        value = self._selected_solution_offcut_ratio_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_offcut_ratio", value=value))
        label.setToolTip(self._tr("tip.status_solution_offcut_ratio", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_waste_score_text(self) -> str | None:
        """Formatted waste score of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return f"{solution.score.waste_score:.2f}"

    def _update_solution_waste_score_status(self) -> None:
        """Show waste score of the selected solution (IDE-0166)."""
        self._sync_copy_solution_waste_score_action()
        label = getattr(self, "_solution_waste_score_label", None)
        if label is None:
            return
        value = self._selected_solution_waste_score_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_waste_score", value=value))
        label.setToolTip(self._tr("tip.status_solution_waste_score", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_material_usage_score_text(self) -> str | None:
        """Formatted material usage score of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return f"{solution.score.material_usage_score:.2f}"

    def _update_solution_material_usage_score_status(self) -> None:
        """Show material usage score of the selected solution (IDE-0169)."""
        self._sync_copy_solution_material_usage_score_action()
        label = getattr(self, "_solution_material_usage_score_label", None)
        if label is None:
            return
        value = self._selected_solution_material_usage_score_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_material_usage_score", value=value))
        label.setToolTip(
            self._tr("tip.status_solution_material_usage_score", value=value)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_cuts_score_text(self) -> str | None:
        """Formatted cuts score of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return f"{solution.score.cuts_score:.2f}"

    def _update_solution_cuts_score_status(self) -> None:
        """Show cuts score of the selected solution (IDE-0172)."""
        self._sync_copy_solution_cuts_score_action()
        label = getattr(self, "_solution_cuts_score_label", None)
        if label is None:
            return
        value = self._selected_solution_cuts_score_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_cuts_score", value=value))
        label.setToolTip(self._tr("tip.status_solution_cuts_score", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_regularity_score_text(self) -> str | None:
        """Formatted regularity score of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return f"{solution.score.regularity_score:.2f}"

    def _update_solution_regularity_score_status(self) -> None:
        """Show regularity score of the selected solution (IDE-0175)."""
        self._sync_copy_solution_regularity_score_action()
        label = getattr(self, "_solution_regularity_score_label", None)
        if label is None:
            return
        value = self._selected_solution_regularity_score_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_regularity_score", value=value))
        label.setToolTip(self._tr("tip.status_solution_regularity_score", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_grain_score_text(self) -> str | None:
        """Formatted grain score of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        return f"{solution.score.grain_score:.2f}"

    def _update_solution_grain_score_status(self) -> None:
        """Show grain score of the selected solution (IDE-0178)."""
        self._sync_copy_solution_grain_score_action()
        label = getattr(self, "_solution_grain_score_label", None)
        if label is None:
            return
        value = self._selected_solution_grain_score_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_grain_score", value=value))
        label.setToolTip(self._tr("tip.status_solution_grain_score", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_complete_text(self) -> str | None:
        """Formatted completeness of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None:
            return None
        key = (
            "status.solution_complete_yes"
            if solution.is_complete
            else "status.solution_complete_no"
        )
        return self._tr(key)

    def _update_solution_complete_status(self) -> None:
        """Show completeness of the selected solution (IDE-0181)."""
        self._sync_copy_solution_complete_action()
        label = getattr(self, "_solution_complete_label", None)
        if label is None:
            return
        value = self._selected_solution_complete_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_complete", value=value))
        label.setToolTip(self._tr("tip.status_solution_complete", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_largest_offcut_area_text(self) -> str | None:
        """Formatted largest offcut area of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        largest = max(offcut.area_mm2 for offcut in solution.offcuts)
        return self._format_area(largest)

    def _update_solution_largest_offcut_status(self) -> None:
        """Show largest offcut area of the selected solution (IDE-0184)."""
        self._sync_copy_solution_largest_offcut_action()
        label = getattr(self, "_solution_largest_offcut_label", None)
        if label is None:
            return
        area = self._selected_solution_largest_offcut_area_text()
        if area is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_largest_offcut", area=area))
        label.setToolTip(self._tr("tip.status_solution_largest_offcut", area=area))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_smallest_offcut_area_text(self) -> str | None:
        """Formatted smallest offcut area of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        smallest = min(offcut.area_mm2 for offcut in solution.offcuts)
        return self._format_area(smallest)

    def _update_solution_smallest_offcut_status(self) -> None:
        """Show smallest offcut area of the selected solution (IDE-0187)."""
        self._sync_copy_solution_smallest_offcut_action()
        label = getattr(self, "_solution_smallest_offcut_label", None)
        if label is None:
            return
        area = self._selected_solution_smallest_offcut_area_text()
        if area is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_smallest_offcut", area=area))
        label.setToolTip(self._tr("tip.status_solution_smallest_offcut", area=area))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_largest_offcut_size_text(self) -> str | None:
        """Formatted L×W of the largest offcut, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        largest = max(
            solution.offcuts,
            key=lambda offcut: (
                offcut.area_mm2,
                offcut.length_mm,
                offcut.width_mm,
            ),
        )
        return self._format_size(largest.length_mm, largest.width_mm)

    def _update_solution_largest_offcut_size_status(self) -> None:
        """Show largest offcut size of the selected solution (IDE-0190)."""
        self._sync_copy_solution_largest_offcut_size_action()
        label = getattr(self, "_solution_largest_offcut_size_label", None)
        if label is None:
            return
        size = self._selected_solution_largest_offcut_size_text()
        if size is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_largest_offcut_size", size=size))
        label.setToolTip(self._tr("tip.status_solution_largest_offcut_size", size=size))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_smallest_offcut_size_text(self) -> str | None:
        """Formatted L×W of the smallest offcut, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        smallest = min(
            solution.offcuts,
            key=lambda offcut: (
                offcut.area_mm2,
                offcut.length_mm,
                offcut.width_mm,
            ),
        )
        return self._format_size(smallest.length_mm, smallest.width_mm)

    def _update_solution_smallest_offcut_size_status(self) -> None:
        """Show smallest offcut size of the selected solution (IDE-0193)."""
        self._sync_copy_solution_smallest_offcut_size_action()
        label = getattr(self, "_solution_smallest_offcut_size_label", None)
        if label is None:
            return
        size = self._selected_solution_smallest_offcut_size_text()
        if size is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_smallest_offcut_size", size=size))
        label.setToolTip(
            self._tr("tip.status_solution_smallest_offcut_size", size=size)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_mean_offcut_area_text(self) -> str | None:
        """Formatted mean offcut area of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        mean = solution.total_offcut_area_mm2 / len(solution.offcuts)
        return self._format_area(mean)

    def _update_solution_mean_offcut_status(self) -> None:
        """Show mean offcut area of the selected solution (IDE-0196)."""
        self._sync_copy_solution_mean_offcut_action()
        label = getattr(self, "_solution_mean_offcut_label", None)
        if label is None:
            return
        area = self._selected_solution_mean_offcut_area_text()
        if area is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_mean_offcut", area=area))
        label.setToolTip(self._tr("tip.status_solution_mean_offcut", area=area))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_median_offcut_area_text(self) -> str | None:
        """Formatted median offcut area of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        return self._format_area(
            float(median(offcut.area_mm2 for offcut in solution.offcuts))
        )

    def _update_solution_median_offcut_status(self) -> None:
        """Show median offcut area of the selected solution (IDE-0199)."""
        self._sync_copy_solution_median_offcut_action()
        label = getattr(self, "_solution_median_offcut_label", None)
        if label is None:
            return
        area = self._selected_solution_median_offcut_area_text()
        if area is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_median_offcut", area=area))
        label.setToolTip(self._tr("tip.status_solution_median_offcut", area=area))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_median_offcut_size_text(self) -> str | None:
        """Formatted L×W of the median-area offcut, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        ordered = sorted(
            solution.offcuts,
            key=lambda offcut: (
                offcut.area_mm2,
                offcut.length_mm,
                offcut.width_mm,
            ),
        )
        chosen = ordered[(len(ordered) - 1) // 2]
        return self._format_size(chosen.length_mm, chosen.width_mm)

    def _update_solution_median_offcut_size_status(self) -> None:
        """Show median-area offcut size of the selected solution (IDE-0202)."""
        self._sync_copy_solution_median_offcut_size_action()
        label = getattr(self, "_solution_median_offcut_size_label", None)
        if label is None:
            return
        size = self._selected_solution_median_offcut_size_text()
        if size is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_median_offcut_size", size=size))
        label.setToolTip(self._tr("tip.status_solution_median_offcut_size", size=size))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_mean_offcut_size_text(self) -> str | None:
        """Formatted L×W of the offcut closest to the mean area, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        mean = solution.total_offcut_area_mm2 / len(solution.offcuts)
        chosen = min(
            solution.offcuts,
            key=lambda offcut: (
                abs(offcut.area_mm2 - mean),
                offcut.length_mm,
                offcut.width_mm,
            ),
        )
        return self._format_size(chosen.length_mm, chosen.width_mm)

    def _update_solution_mean_offcut_size_status(self) -> None:
        """Show mean-area offcut size of the selected solution (IDE-0205)."""
        self._sync_copy_solution_mean_offcut_size_action()
        label = getattr(self, "_solution_mean_offcut_size_label", None)
        if label is None:
            return
        size = self._selected_solution_mean_offcut_size_text()
        if size is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_mean_offcut_size", size=size))
        label.setToolTip(self._tr("tip.status_solution_mean_offcut_size", size=size))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_offcut_area_span_text(self) -> str | None:
        """Formatted max−min offcut area of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        areas = [offcut.area_mm2 for offcut in solution.offcuts]
        return self._format_area(max(areas) - min(areas))

    def _update_solution_offcut_area_span_status(self) -> None:
        """Show offcut area span of the selected solution (IDE-0208)."""
        self._sync_copy_solution_offcut_area_span_action()
        label = getattr(self, "_solution_offcut_area_span_label", None)
        if label is None:
            return
        area = self._selected_solution_offcut_area_span_text()
        if area is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_offcut_area_span", area=area))
        label.setToolTip(self._tr("tip.status_solution_offcut_area_span", area=area))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_largest_offcut_share_text(self) -> str | None:
        """Formatted largest-offcut share of total offcut area, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        areas = [offcut.area_mm2 for offcut in solution.offcuts]
        total = sum(areas)
        if total <= 0:
            return None
        return f"{max(areas) / total:.1%}"

    def _update_solution_largest_offcut_share_status(self) -> None:
        """Show largest-offcut share of the selected solution (IDE-0211)."""
        self._sync_copy_solution_largest_offcut_share_action()
        label = getattr(self, "_solution_largest_offcut_share_label", None)
        if label is None:
            return
        value = self._selected_solution_largest_offcut_share_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_largest_offcut_share", value=value))
        label.setToolTip(
            self._tr("tip.status_solution_largest_offcut_share", value=value)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_smallest_offcut_share_text(self) -> str | None:
        """Formatted smallest-offcut share of total offcut area, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        areas = [offcut.area_mm2 for offcut in solution.offcuts]
        total = sum(areas)
        if total <= 0:
            return None
        return f"{min(areas) / total:.1%}"

    def _update_solution_smallest_offcut_share_status(self) -> None:
        """Show smallest-offcut share of the selected solution (IDE-0214)."""
        self._sync_copy_solution_smallest_offcut_share_action()
        label = getattr(self, "_solution_smallest_offcut_share_label", None)
        if label is None:
            return
        value = self._selected_solution_smallest_offcut_share_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_smallest_offcut_share", value=value))
        label.setToolTip(
            self._tr("tip.status_solution_smallest_offcut_share", value=value)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_largest_offcut_aspect_text(self) -> str | None:
        """Formatted aspect ratio of the largest offcut, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        largest = max(
            solution.offcuts,
            key=lambda offcut: (
                offcut.area_mm2,
                offcut.length_mm,
                offcut.width_mm,
            ),
        )
        long_side = max(largest.length_mm, largest.width_mm)
        short_side = min(largest.length_mm, largest.width_mm)
        if short_side <= 0:
            return None
        return f"{long_side / short_side:.2f}"

    def _update_solution_largest_offcut_aspect_status(self) -> None:
        """Show largest-offcut aspect ratio of the selected solution (IDE-0217)."""
        self._sync_copy_solution_largest_offcut_aspect_action()
        label = getattr(self, "_solution_largest_offcut_aspect_label", None)
        if label is None:
            return
        value = self._selected_solution_largest_offcut_aspect_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_largest_offcut_aspect", value=value))
        label.setToolTip(
            self._tr("tip.status_solution_largest_offcut_aspect", value=value)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_smallest_offcut_aspect_text(self) -> str | None:
        """Formatted aspect ratio of the smallest offcut, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        smallest = min(
            solution.offcuts,
            key=lambda offcut: (
                offcut.area_mm2,
                offcut.length_mm,
                offcut.width_mm,
            ),
        )
        long_side = max(smallest.length_mm, smallest.width_mm)
        short_side = min(smallest.length_mm, smallest.width_mm)
        if short_side <= 0:
            return None
        return f"{long_side / short_side:.2f}"

    def _update_solution_smallest_offcut_aspect_status(self) -> None:
        """Show smallest-offcut aspect ratio of the selected solution (IDE-0220)."""
        self._sync_copy_solution_smallest_offcut_aspect_action()
        label = getattr(self, "_solution_smallest_offcut_aspect_label", None)
        if label is None:
            return
        value = self._selected_solution_smallest_offcut_aspect_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_smallest_offcut_aspect", value=value))
        label.setToolTip(
            self._tr("tip.status_solution_smallest_offcut_aspect", value=value)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_median_offcut_aspect_text(self) -> str | None:
        """Formatted aspect ratio of the median-area offcut, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        ordered = sorted(
            solution.offcuts,
            key=lambda offcut: (
                offcut.area_mm2,
                offcut.length_mm,
                offcut.width_mm,
            ),
        )
        chosen = ordered[(len(ordered) - 1) // 2]
        long_side = max(chosen.length_mm, chosen.width_mm)
        short_side = min(chosen.length_mm, chosen.width_mm)
        if short_side <= 0:
            return None
        return f"{long_side / short_side:.2f}"

    def _update_solution_median_offcut_aspect_status(self) -> None:
        """Show median-area offcut aspect ratio of the selected solution (IDE-0223)."""
        self._sync_copy_solution_median_offcut_aspect_action()
        label = getattr(self, "_solution_median_offcut_aspect_label", None)
        if label is None:
            return
        value = self._selected_solution_median_offcut_aspect_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_median_offcut_aspect", value=value))
        label.setToolTip(
            self._tr("tip.status_solution_median_offcut_aspect", value=value)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_mean_offcut_aspect_text(self) -> str | None:
        """Formatted aspect ratio of the offcut closest to the mean area, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        mean = solution.total_offcut_area_mm2 / len(solution.offcuts)
        chosen = min(
            solution.offcuts,
            key=lambda offcut: (
                abs(offcut.area_mm2 - mean),
                offcut.length_mm,
                offcut.width_mm,
            ),
        )
        long_side = max(chosen.length_mm, chosen.width_mm)
        short_side = min(chosen.length_mm, chosen.width_mm)
        if short_side <= 0:
            return None
        return f"{long_side / short_side:.2f}"

    def _update_solution_mean_offcut_aspect_status(self) -> None:
        """Show mean-area offcut aspect ratio of the selected solution (IDE-0226)."""
        self._sync_copy_solution_mean_offcut_aspect_action()
        label = getattr(self, "_solution_mean_offcut_aspect_label", None)
        if label is None:
            return
        value = self._selected_solution_mean_offcut_aspect_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_mean_offcut_aspect", value=value))
        label.setToolTip(
            self._tr("tip.status_solution_mean_offcut_aspect", value=value)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_offcut_aspect_span_text(self) -> str | None:
        """Formatted max−min offcut aspect ratio of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        aspects: list[float] = []
        for offcut in solution.offcuts:
            long_side = max(offcut.length_mm, offcut.width_mm)
            short_side = min(offcut.length_mm, offcut.width_mm)
            if short_side <= 0:
                continue
            aspects.append(long_side / short_side)
        if not aspects:
            return None
        return f"{max(aspects) - min(aspects):.2f}"

    def _update_solution_offcut_aspect_span_status(self) -> None:
        """Show offcut aspect-ratio span of the selected solution (IDE-0229)."""
        self._sync_copy_solution_offcut_aspect_span_action()
        label = getattr(self, "_solution_offcut_aspect_span_label", None)
        if label is None:
            return
        value = self._selected_solution_offcut_aspect_span_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_offcut_aspect_span", value=value))
        label.setToolTip(
            self._tr("tip.status_solution_offcut_aspect_span", value=value)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_offcut_aspect_average_text(self) -> str | None:
        """Formatted mean offcut aspect ratio of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        aspects: list[float] = []
        for offcut in solution.offcuts:
            long_side = max(offcut.length_mm, offcut.width_mm)
            short_side = min(offcut.length_mm, offcut.width_mm)
            if short_side <= 0:
                continue
            aspects.append(long_side / short_side)
        if not aspects:
            return None
        return f"{sum(aspects) / len(aspects):.2f}"

    def _update_solution_offcut_aspect_average_status(self) -> None:
        """Show mean offcut aspect ratio of the selected solution (IDE-0232)."""
        self._sync_copy_solution_offcut_aspect_average_action()
        label = getattr(self, "_solution_offcut_aspect_average_label", None)
        if label is None:
            return
        value = self._selected_solution_offcut_aspect_average_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_offcut_aspect_average", value=value))
        label.setToolTip(
            self._tr("tip.status_solution_offcut_aspect_average", value=value)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_offcut_aspect_median_text(self) -> str | None:
        """Formatted median offcut aspect ratio of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        aspects: list[float] = []
        for offcut in solution.offcuts:
            long_side = max(offcut.length_mm, offcut.width_mm)
            short_side = min(offcut.length_mm, offcut.width_mm)
            if short_side <= 0:
                continue
            aspects.append(long_side / short_side)
        if not aspects:
            return None
        aspects.sort()
        # Even n → lower of the two central values (same convention as mdnr.).
        return f"{aspects[(len(aspects) - 1) // 2]:.2f}"

    def _update_solution_offcut_aspect_median_status(self) -> None:
        """Show median offcut aspect ratio of the selected solution (IDE-0235)."""
        self._sync_copy_solution_offcut_aspect_median_action()
        label = getattr(self, "_solution_offcut_aspect_median_label", None)
        if label is None:
            return
        value = self._selected_solution_offcut_aspect_median_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_offcut_aspect_median", value=value))
        label.setToolTip(
            self._tr("tip.status_solution_offcut_aspect_median", value=value)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_offcut_aspect_stddev_text(self) -> str | None:
        """Formatted stddev of offcut aspect ratios of the selected solution, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        aspects: list[float] = []
        for offcut in solution.offcuts:
            long_side = max(offcut.length_mm, offcut.width_mm)
            short_side = min(offcut.length_mm, offcut.width_mm)
            if short_side <= 0:
                continue
            aspects.append(long_side / short_side)
        if not aspects:
            return None
        return f"{pstdev(aspects):.2f}"

    def _update_solution_offcut_aspect_stddev_status(self) -> None:
        """Show stddev of offcut aspect ratios of the selected solution (IDE-0238)."""
        self._sync_copy_solution_offcut_aspect_stddev_action()
        label = getattr(self, "_solution_offcut_aspect_stddev_label", None)
        if label is None:
            return
        value = self._selected_solution_offcut_aspect_stddev_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_offcut_aspect_stddev", value=value))
        label.setToolTip(
            self._tr("tip.status_solution_offcut_aspect_stddev", value=value)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_offcut_aspect_geomean_text(self) -> str | None:
        """Formatted geometric mean of offcut aspect ratios, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        aspects: list[float] = []
        for offcut in solution.offcuts:
            long_side = max(offcut.length_mm, offcut.width_mm)
            short_side = min(offcut.length_mm, offcut.width_mm)
            if short_side <= 0:
                continue
            aspects.append(long_side / short_side)
        if not aspects:
            return None
        return f"{geometric_mean(aspects):.2f}"

    def _update_solution_offcut_aspect_geomean_status(self) -> None:
        """Show geometric mean of offcut aspect ratios (IDE-0241)."""
        self._sync_copy_solution_offcut_aspect_geomean_action()
        label = getattr(self, "_solution_offcut_aspect_geomean_label", None)
        if label is None:
            return
        value = self._selected_solution_offcut_aspect_geomean_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_offcut_aspect_geomean", value=value))
        label.setToolTip(
            self._tr("tip.status_solution_offcut_aspect_geomean", value=value)
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _selected_solution_offcut_aspect_max_text(self) -> str | None:
        """Formatted maximum offcut aspect ratio, or None."""
        if self._selected_solution_index_label() is None:
            return None
        solution = self.services.layout.selected_solution
        if solution is None or not solution.offcuts:
            return None
        value = max(
            max(offcut.length_mm, offcut.width_mm)
            / min(offcut.length_mm, offcut.width_mm)
            for offcut in solution.offcuts
        )
        return f"{value:.2f}"

    def _update_solution_offcut_aspect_max_status(self) -> None:
        """Show the maximum offcut aspect ratio (IDE-0244)."""
        self._sync_copy_solution_offcut_aspect_max_action()
        label = getattr(self, "_solution_offcut_aspect_max_label", None)
        if label is None:
            return
        value = self._selected_solution_offcut_aspect_max_text()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.solution_offcut_aspect_max", value=value))
        label.setToolTip(self._tr("tip.status_solution_offcut_aspect_max", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _update_solution_status(self) -> None:
        """Show the selected solution index (IDE-0095)."""
        self._sync_copy_solution_action()
        self._update_solution_waste_status()
        self._update_solution_strategy_status()
        self._update_solution_pieces_status()
        self._update_solution_omitted_status()
        self._update_solution_panels_status()
        self._update_solution_score_status()
        self._update_solution_board_waste_status()
        self._update_solution_length_status()
        self._update_solution_width_status()
        self._update_solution_used_area_status()
        self._update_solution_offcut_area_status()
        self._update_solution_bounding_area_status()
        self._update_solution_waste_area_status()
        self._update_solution_board_waste_area_status()
        self._update_solution_panel_area_status()
        self._update_solution_board_utilization_status()
        self._update_solution_rotated_status()
        self._update_solution_unrotated_status()
        self._update_solution_rotated_ratio_status()
        self._update_solution_unrotated_ratio_status()
        self._update_solution_bounding_utilization_status()
        self._update_solution_offcut_ratio_status()
        self._update_solution_waste_score_status()
        self._update_solution_material_usage_score_status()
        self._update_solution_cuts_score_status()
        self._update_solution_regularity_score_status()
        self._update_solution_grain_score_status()
        self._update_solution_complete_status()
        self._update_solution_largest_offcut_status()
        self._update_solution_smallest_offcut_status()
        self._update_solution_largest_offcut_size_status()
        self._update_solution_smallest_offcut_size_status()
        self._update_solution_mean_offcut_status()
        self._update_solution_median_offcut_status()
        self._update_solution_median_offcut_size_status()
        self._update_solution_mean_offcut_size_status()
        self._update_solution_offcut_area_span_status()
        self._update_solution_largest_offcut_share_status()
        self._update_solution_smallest_offcut_share_status()
        self._update_solution_largest_offcut_aspect_status()
        self._update_solution_smallest_offcut_aspect_status()
        self._update_solution_median_offcut_aspect_status()
        self._update_solution_mean_offcut_aspect_status()
        self._update_solution_offcut_aspect_span_status()
        self._update_solution_offcut_aspect_average_status()
        self._update_solution_offcut_aspect_median_status()
        self._update_solution_offcut_aspect_stddev_status()
        self._update_solution_offcut_aspect_geomean_status()
        self._update_solution_offcut_aspect_max_status()
        label = getattr(self, "_solution_label", None)
        if label is None:
            return
        resolved = self._selected_solution_index_label()
        if resolved is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        current, total = resolved
        label.setText(self._tr("status.solution", current=current, total=total))
        label.setToolTip(self._tr("tip.status_solution", current=current, total=total))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _update_offcuts_status(self) -> None:
        """Show offcuts of the selected solution (IDE-0092)."""
        self._sync_copy_offcuts_action()
        label = getattr(self, "_offcuts_label", None)
        if label is None:
            return
        count = self._selected_solution_offcut_count()
        if count <= 0:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.offcuts", n=count))
        label.setToolTip(self._tr("tip.status_offcuts", n=count))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _update_boards_status(self) -> None:
        """Show physical board sheets on the status bar (IDE-0069)."""
        self._sync_copy_physical_boards_action()
        label = getattr(self, "_boards_label", None)
        if label is None:
            return
        count = self._physical_board_count()
        if count <= 0:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.physical_boards", n=count))
        label.setToolTip(
            with_native_shortcuts(self._tr("tip.status_physical_boards", n=count))
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _board_for_thickness_status(self) -> StudioBoard | None:
        """Focused board, or the only board type when nothing is focused."""
        project = self.services.projects.current_project
        if project is None or not project.boards:
            return None
        focused_id = self.workspace.focused_board_id()
        if focused_id:
            try:
                return project.board_by_id(focused_id)
            except KeyError:
                pass
        if len(project.boards) == 1:
            return project.boards[0]
        return None

    def _update_board_thickness_status(self) -> None:
        """Show the focused board thickness on the status bar (IDE-0073)."""
        self._sync_copy_board_thickness_action()
        label = getattr(self, "_board_thickness_label", None)
        if label is None:
            return
        board = self._board_for_thickness_status()
        if board is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        length = self._format_length(board.thickness_mm)
        label.setText(self._tr("status.board_thickness", length=length))
        label.setToolTip(self._tr("tip.status_board_thickness", length=length))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _status_board_material(self) -> str | None:
        """Stripped material of the status-bar board, if the label would show."""
        board = self._board_for_thickness_status()
        if board is None:
            return None
        material = board.material.strip()
        return material or None

    def _update_board_material_status(self) -> None:
        """Show the status-bar board material (IDE-0076)."""
        self._sync_copy_board_material_action()
        label = getattr(self, "_board_material_label", None)
        if label is None:
            return
        material = self._status_board_material()
        if not material:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.board_material", material=material))
        label.setToolTip(self._tr("tip.status_board_material", material=material))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _focused_board_utilization(self) -> tuple[StudioBoard, float] | None:
        """Focused board and its Inspector utilization, when the label shows."""
        project = self.services.projects.current_project
        if project is None:
            return None
        focused_id = self.workspace.focused_board_id()
        if not focused_id:
            return None
        try:
            board = project.board_by_id(focused_id)
        except KeyError:
            return None
        usage = self._board_usage_metrics(project, board)
        if usage is None:
            return None
        used, _quantity, _pieces, used_area, _offcut_n, _offcut_area = usage
        if used <= 0:
            return None
        stock_area = board.length_mm * board.width_mm * used
        if stock_area <= 0:
            return None
        return board, used_area / stock_area

    def _focused_board_free_material(self) -> str | None:
        """Free-material percentage when the status label shows (IDE-0084)."""
        resolved = self._focused_board_utilization()
        if resolved is None:
            return None
        _board, ratio = resolved
        return f"{max(0.0, 1.0 - ratio):.1%}"

    def _update_board_utilization_status(self) -> None:
        """Show focused-board utilization on the status bar (IDE-0081)."""
        self._sync_copy_board_utilization_action()
        self._update_board_free_material_status()
        label = getattr(self, "_board_utilization_label", None)
        if label is None:
            return
        resolved = self._focused_board_utilization()
        if resolved is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        _board, ratio = resolved
        value = f"{ratio:.1%}"
        label.setText(self._tr("status.board_utilization", value=value))
        label.setToolTip(self._tr("tip.status_board_utilization", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _update_board_free_material_status(self) -> None:
        """Show free material of the focused board (IDE-0084)."""
        self._sync_copy_board_free_material_action()
        label = getattr(self, "_board_free_material_label", None)
        if label is None:
            return
        value = self._focused_board_free_material()
        if value is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.board_free_material", value=value))
        label.setToolTip(self._tr("tip.status_board_free_material", value=value))
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _update_selection_status(self) -> None:
        """Show how many Workspace pieces are selected (IDE-0063)."""
        self._sync_copy_selection_count_action()
        label = getattr(self, "_selection_label", None)
        if label is None:
            return
        count = len(self.workspace.selection.selected())
        if count <= 0:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        label.setText(self._tr("status.selection_count", n=count))
        label.setToolTip(
            with_native_shortcuts(self._tr("tip.status_selection", n=count))
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _update_kerf_status(self) -> None:
        """Show the project saw kerf in Preferences units (IDE-0065)."""
        label = getattr(self, "_kerf_label", None)
        if label is None:
            return
        project = self.services.projects.current_project
        if project is None:
            label.clear()
            label.setToolTip("")
            label.setCursor(Qt.CursorShape.ArrowCursor)
            label.hide()
            return
        length = self._format_length(project.kerf_mm)
        label.setText(self._tr("status.project_kerf", length=length))
        label.setToolTip(
            with_native_shortcuts(self._tr("tip.status_project_kerf", length=length))
        )
        label.setCursor(Qt.CursorShape.PointingHandCursor)
        label.show()

    def _update_zoom_status(self, zoom: float | None = None) -> None:
        """Refresh the permanent Workspace zoom widget."""
        self._sync_copy_zoom_action()
        label = getattr(self, "_zoom_label", None)
        if label is not None:
            label.setText(self._zoom_status_text(zoom))
            tip = with_native_shortcuts(self._tr("tip.zoom_status"))
            label.setToolTip(tip if tip != "tip.zoom_status" else "")
            label.setCursor(
                Qt.CursorShape.PointingHandCursor
                if self.workspace.can_zoom_100
                else Qt.CursorShape.ArrowCursor
            )
        self._sync_zoom_actions()

    def _sync_zoom_actions(self) -> None:
        """Enable zoom actions only while the camera can still move."""
        zoom_in = self._actions.get("zoom_in")
        zoom_out = self._actions.get("zoom_out")
        zoom_100 = self._actions.get("zoom_100")
        if zoom_in is None or zoom_out is None or zoom_100 is None:
            return
        can_in = self.workspace.can_zoom_in
        can_out = self.workspace.can_zoom_out
        can_100 = self.workspace.can_zoom_100
        zoom_in.setEnabled(can_in)
        zoom_out.setEnabled(can_out)
        zoom_100.setEnabled(can_100)
        zoom_100.setStatusTip(
            with_native_shortcuts(self._tr("tip.zoom_100"))
            if can_100
            else self._tr("status.zoom_already_100")
        )
        zoom_in.setStatusTip(
            with_native_shortcuts(self._tr("tip.zoom_in"))
            if can_in
            else self._tr("status.zoom_at_maximum")
        )
        zoom_out.setStatusTip(
            with_native_shortcuts(self._tr("tip.zoom_out"))
            if can_out
            else self._tr("status.zoom_at_minimum")
        )

    def update_undo_redo(self):
        """Refresh enabled state and honest status tips for undo/redo."""
        can_undo = self.services.commands.can_undo()
        can_redo = self.services.commands.can_redo()
        undo = self._actions["undo"]
        redo = self._actions["redo"]
        undo.setEnabled(can_undo)
        redo.setEnabled(can_redo)
        undo.setStatusTip(
            with_native_shortcuts(self._tr("tip.undo"))
            if can_undo
            else self._tr("status.nothing_to_undo")
        )
        redo.setStatusTip(
            with_native_shortcuts(self._tr("tip.redo"))
            if can_redo
            else self._tr("status.nothing_to_redo")
        )
        apply_shortcuts(self._actions)

    def _clear_command_history(self) -> None:
        """Drop undo/redo stacks after replacing the open project."""
        self.services.commands.clear()
        self.update_undo_redo()

    def _refresh_inspector_from_context(self) -> None:
        if self.workspace.selection.selected():
            self.workspace.selection.sync_inspector(self)
            return
        current = self.explorer.currentItem()
        if current is None:
            self.clear_inspector()
            return
        parsed = parse_explorer_role(current.data(0, Qt.ItemDataRole.UserRole))
        if parsed is None:
            self.clear_inspector()
            return
        kind, object_id = parsed
        if kind == "project":
            self._show_project_inspector()
            return
        if kind == "category":
            self._show_category_inspector(object_id)
            return
        if kind == "board":
            self._show_board_inspector(object_id)
            return
        self.clear_inspector()

    def _refresh_project_views(self, *, fit: bool = True) -> None:
        self.workspace.reload_project(fit=fit)
        self._reload_explorer()
        self._refresh_inspector_from_context()
        self._sync_view_actions()
        self._sync_edit_selection_actions()
        self.update_window_title()

    def _undo(self):
        if not self.services.commands.can_undo():
            self._status("status.nothing_to_undo")
            return
        self.services.commands.undo()
        self._refresh_project_views()
        self.update_undo_redo()
        self._status("status.undone")

    def _redo(self):
        if not self.services.commands.can_redo():
            self._status("status.nothing_to_redo")
            return
        self.services.commands.redo()
        self._refresh_project_views()
        self.update_undo_redo()
        self._status("status.redone")

    def _rotate_selected_piece(self):
        piece_id = self.workspace.selection.current()
        if piece_id is None:
            self._status("status.select_piece_first")
            return

        item = self.workspace.piece_item_by_id(piece_id)
        if item is None:
            self._status("status.place_piece_before_rotate")
            return

        project = self.services.projects.current_project
        if project is None:
            self._status("status.select_piece_first")
            return

        placement = project.placement_by_piece_id(piece_id)
        if placement is None:
            self._status("status.place_piece_before_rotate")
            return

        old_rotation = placement.rotation
        new_rotation = 90 if old_rotation % 180 == 0 else 0

        try:
            piece = project.piece_by_id(piece_id)
        except KeyError:
            piece = None
        if piece is not None and not grain_allows_rotation(piece.grain):
            self._status("status.cannot_rotate_grain")
            return

        if not self.workspace.can_rotate_item(item, new_rotation):
            self._status("status.cannot_rotate")
            return

        command = RotatePieceCommand(
            self.services,
            piece_id,
            old_rotation,
            new_rotation,
        )

        self.services.commands.execute(command)

        self.workspace.reload_project()
        self.workspace.select_piece(piece_id)
        self.refresh_inspector_for_piece(piece_id)
        self._mark_project_modified()
        self.update_window_title()
        self.update_undo_redo()
        self._status("status.piece_rotated")

    def _swap_selected_pieces(self) -> None:
        """Swap seats of exactly two placed pieces (IDE-0019)."""
        selected = self.workspace.selection.selected()
        if len(selected) != 2:
            self._status("status.swap_need_two")
            return

        first_id, second_id = selected[0], selected[1]
        project = self.services.projects.current_project
        if project is None:
            self._status("status.swap_need_two")
            return

        blocked = swap_block_reason(project, first_id, second_id)
        if blocked is not None:
            self._status(blocked)
            return

        command = SwapPiecesCommand(self.services, first_id, second_id)
        self.services.commands.execute(command)
        self.workspace.reload_project()
        self.workspace.select_pieces([first_id, second_id])
        self._sync_view_actions()
        self._sync_edit_selection_actions()
        self._mark_project_modified()
        self.update_window_title()
        self.update_undo_redo()
        self._status("status.swap_done")

    def _suggest_gap_piece_id(self) -> str | None:
        """Piece targeted by Sugerir hueco: canvas current or Explorador."""
        piece_id = self.workspace.selection.current()
        if piece_id is not None:
            return piece_id
        item = self.explorer.currentItem()
        if item is None:
            return None
        parsed = parse_explorer_role(item.data(0, Qt.ItemDataRole.UserRole))
        if parsed is None or parsed[0] != "piece":
            return None
        return parsed[1]

    def _suggest_gap_for_selected(self) -> None:
        """Snap the selected piece to a MaxRects gap (IDE-0036)."""
        piece_id = self._suggest_gap_piece_id()
        if piece_id is None:
            self._status("status.select_piece_first")
            return

        project = self.services.projects.current_project
        if project is None:
            self._status("status.select_piece_first")
            return

        try:
            piece = project.piece_by_id(piece_id)
        except KeyError:
            self._status("status.place_piece_missing", id=piece_id)
            return

        old = project.placement_by_piece_id(piece_id)
        if old is None:
            board_id = self.workspace.placement_target_board_id()
            if board_id is None:
                self._status("status.place_needs_board_focus")
                return
            board_instance = 0
            stock_panel_index = next(
                (
                    index
                    for index, candidate in enumerate(project.boards)
                    if candidate.board_id == board_id
                ),
                None,
            )
            if stock_panel_index is None:
                self._status("status.place_board_missing", id=board_id)
                return
            prefer_near = None
            keep_rotation = False
        else:
            board_id = old.board_id or ""
            board_instance = old.board_instance
            stock_panel_index = old.stock_panel_index
            prefer_near = None
            keep_rotation = False

        board = next(
            (item for item in project.boards if item.board_id == board_id),
            None,
        )
        if board is None:
            self._status("status.place_board_missing", id=board_id)
            return

        reason = incompatibility_reason(piece, board)
        if reason is not None:
            self._status(
                f"status.place_incompatible_{reason}",
                piece=piece_id,
                board=board_id,
                piece_thickness=self._format_length(piece.thickness_mm),
                board_thickness=self._format_length(board.thickness_mm),
                piece_material=piece.material,
                board_material=board.material,
            )
            return

        suggestion = suggest_gap_for_piece(
            project,
            piece_id,
            board_id=board_id,
            board_instance=board_instance,
            stock_panel_index=stock_panel_index,
            prefer_near=prefer_near,
            keep_rotation=keep_rotation,
        )
        if suggestion is None:
            self._status(
                "status.suggest_gap_no_space",
                piece=piece_id,
                board=board_id,
            )
            return

        already = (
            old is not None
            and abs(old.x_mm - suggestion.x_mm) < 1e-6
            and abs(old.y_mm - suggestion.y_mm) < 1e-6
            and bool(old.rotated) == bool(suggestion.rotated)
        )
        if already:
            self._status("status.suggest_gap_already", piece=piece_id)
            return

        new_placement = StudioPlacement(
            piece_id=piece_id,
            x_mm=suggestion.x_mm,
            y_mm=suggestion.y_mm,
            rotated=suggestion.rotated,
            rotation=90 if suggestion.rotated else 0,
            board_id=board_id,
            board_instance=board_instance,
            stock_panel_index=stock_panel_index,
        )
        self.services.commands.execute(
            SuggestGapCommand(self.services, piece_id, old, new_placement)
        )
        self.workspace.reload_project()
        self._reload_explorer()
        self.workspace.focus_board(board_id)
        self.workspace.select_piece(piece_id)
        self.refresh_inspector_for_piece(piece_id)
        self._sync_view_actions()
        self._sync_edit_selection_actions()
        self._mark_project_modified(reason="piece_moved")
        self.update_window_title()
        self.update_undo_redo()
        self._status("status.suggest_gap_done", piece=piece_id)

    def _delete_selected_piece(self):
        """Delete the selected piece, or the focused/explorer board (Delete)."""
        piece_id = self.workspace.selection.current()
        if piece_id is not None:
            self._delete_piece_by_id(piece_id)
            return

        item = self.explorer.currentItem()
        if item is not None:
            parsed = parse_explorer_role(item.data(0, Qt.ItemDataRole.UserRole))
            if parsed is not None:
                kind, object_id = parsed
                if kind == "piece":
                    self._delete_piece_by_id(object_id)
                    return
                if kind == "board":
                    self._delete_board(object_id)
                    return

        focused = self.workspace.focused_board_id()
        if focused is not None:
            self._delete_board(focused)
            return

        self._status("status.nothing_to_delete")

    def _delete_piece_by_id(self, piece_id: str) -> None:
        project = self.services.projects.current_project
        if project is None:
            return

        placed = project.placement_by_piece_id(piece_id) is not None
        if placed:
            message = self._tr("dialog.delete_piece_confirm_placed", id=piece_id)
        else:
            message = self._tr("dialog.delete_piece_confirm", id=piece_id)
        answer = QMessageBox.question(
            self,
            self._tr("dialog.delete_piece_title"),
            message,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return

        command = DeletePieceCommand(self.services, piece_id)

        self.services.commands.execute(command)

        self.workspace.selection.clear()
        self.services.selection.clear()

        self.services.layout.clear_solutions()
        self.workspace.reload_project()
        self._reload_explorer()
        self._reload_solution_table()

        self.workspace.selection.sync_inspector(self)

        self._mark_project_modified(reason="piece_deleted")
        self._refresh_solutions_outdated_banner()
        self.update_window_title()
        self.update_undo_redo()
        self._status("status.piece_deleted", id=piece_id)

    def _duplicate_selected_piece(self) -> None:
        """Duplicate the selected piece, or the focused/explorer board (Ctrl+D)."""
        piece_id = self.workspace.selection.current()
        if piece_id is not None:
            self._duplicate_piece_by_id(piece_id)
            return

        item = self.explorer.currentItem()
        if item is not None:
            parsed = parse_explorer_role(item.data(0, Qt.ItemDataRole.UserRole))
            if parsed is not None:
                kind, object_id = parsed
                if kind == "piece":
                    self._duplicate_piece_by_id(object_id)
                    return
                if kind == "board":
                    self._duplicate_board(object_id)
                    return

        focused = self.workspace.focused_board_id()
        if focused is not None:
            self._duplicate_board(focused)
            return

        self._status("status.nothing_to_duplicate")

    def _duplicate_piece_by_id(self, piece_id: str) -> None:
        project = self.services.projects.current_project
        if project is None:
            return

        try:
            source = project.piece_by_id(piece_id)
        except KeyError:
            return

        existing_ids = casefolded_piece_ids(project)
        new_id = allocate_unique_piece_id(f"{source.piece_id}-copy", existing_ids)
        clone = StudioPiece(
            piece_id=new_id,
            length_mm=source.length_mm,
            width_mm=source.width_mm,
            material=source.material,
            thickness_mm=source.thickness_mm,
            grain=source.grain,
        )

        source_placement = project.placement_by_piece_id(piece_id)
        if source_placement is not None:
            placement = StudioPlacement(
                piece_id=new_id,
                x_mm=source_placement.x_mm + 20.0,
                y_mm=source_placement.y_mm + 20.0,
                rotated=source_placement.rotated,
                rotation=source_placement.rotation,
                board_id=source_placement.board_id,
                board_instance=source_placement.board_instance,
                stock_panel_index=source_placement.stock_panel_index,
            )
        else:
            x_mm, y_mm = self._find_free_piece_position(
                clone.length_mm,
                clone.width_mm,
            )
            placement = StudioPlacement(
                piece_id=new_id,
                x_mm=x_mm,
                y_mm=y_mm,
                rotated=False,
                rotation=0,
                board_id=project.boards[0].board_id if project.boards else None,
                board_instance=0,
                stock_panel_index=0 if project.boards else None,
            )

        command = DuplicatePieceCommand(self.services, clone, placement)
        self.services.commands.execute(command)

        self.workspace.reload_project()
        self._reload_explorer()
        self.workspace.select_piece(new_id)
        self.refresh_inspector_for_piece(new_id)
        self._mark_project_modified(reason="piece_duplicated")
        self.update_window_title()
        self.update_undo_redo()
        self._status("status.piece_duplicated", id=new_id)

    def _select_all_pieces(self) -> None:
        self.workspace.select_all_pieces()
        count = len(self.workspace.selection.selected())
        if count:
            self._status("status.pieces_selected", n=count)
        else:
            self._status("status.no_pieces_to_select")

    def _deselect_pieces(self) -> None:
        had_selection = bool(self.workspace.selection.selected())
        self.workspace.clear_piece_selection()
        if had_selection:
            self._status("status.selection_cleared")
        else:
            self._status("status.nothing_to_deselect")

    def _invert_selection(self) -> None:
        self.workspace.invert_piece_selection()
        count = len(self.workspace.selection.selected())
        if count:
            self._status("status.pieces_selected", n=count)
        else:
            self._status("status.selection_cleared")

    def _fit_board(self) -> None:
        if not self.workspace.fit_board():
            self._status("status.nothing_to_fit_board")

    def _fit_selection(self) -> None:
        if not self.workspace.fit_selection():
            self._status("status.nothing_to_fit_selection")

    def _fit_placed(self) -> None:
        if not self.workspace.fit_placed():
            self._status("status.nothing_to_fit_placed")

    def _select_and_fit_omitted(self) -> None:
        """Select unplaced inventory pieces and fit them if they are on canvas."""
        ids = self._omitted_piece_ids()
        if not ids:
            self._status("status.nothing_to_select_omitted")
            return
        if len(ids) == 1:
            self.workspace.select_piece(ids[0])
        else:
            self.workspace.select_pieces(ids)
        if not self.workspace.fit_piece_ids(ids):
            self._status("status.omitted_selected", n=len(ids))

    def _zoom_in(self) -> None:
        if not self.workspace.can_zoom_in:
            self._status("status.zoom_at_maximum")
            return
        self.workspace.zoom_in()

    def _zoom_out(self) -> None:
        if not self.workspace.can_zoom_out:
            self._status("status.zoom_at_minimum")
            return
        self.workspace.zoom_out()

    def _zoom_100(self) -> None:
        if not self.workspace.zoom_100():
            self._status("status.zoom_already_100")

    def _toggle_grid(self, checked: bool) -> None:
        prefs = self.services.preferences.current
        if prefs.show_grid == checked:
            return
        self.services.preferences.update(dataclass_replace(prefs, show_grid=checked))
        self.workspace.reload_project(fit=False)
        self._sync_view_actions()
        self._status("status.grid_shown" if checked else "status.grid_hidden")

    def _sync_view_actions(self) -> None:
        action = self._actions.get("toggle_grid")
        fit_board = self._actions.get("fit_board")
        fit_selection = self._actions.get("fit_selection")
        rotate_piece = self._actions.get("rotate_piece")
        if (
            action is None
            or fit_board is None
            or fit_selection is None
            or rotate_piece is None
        ):
            return
        action.blockSignals(True)
        action.setChecked(self.services.preferences.current.show_grid)
        action.blockSignals(False)
        grid_on = self.services.preferences.current.show_grid
        action.setStatusTip(
            with_native_shortcuts(
                self._tr("tip.toggle_grid_hide" if grid_on else "tip.toggle_grid_show")
            )
        )

        project = self.services.projects.current_project
        has_boards = bool(project and project.boards)
        fit_board.setEnabled(has_boards)
        fit_board.setStatusTip(
            with_native_shortcuts(self._tr("tip.fit_board"))
            if has_boards
            else self._tr("status.nothing_to_fit_board")
        )
        can_fit_selection = bool(self.workspace.selection.selected()) or (
            self.workspace.focused_board_id() is not None
        )
        fit_selection.setEnabled(can_fit_selection)
        fit_selection.setStatusTip(
            with_native_shortcuts(self._tr("tip.fit_selection"))
            if can_fit_selection
            else self._tr("status.nothing_to_fit_selection")
        )
        piece_id = self.workspace.selection.current()
        project = self.services.projects.current_project
        placed = bool(
            piece_id is not None
            and project is not None
            and project.placement_by_piece_id(piece_id) is not None
        )
        grain_free = True
        if placed and project is not None and piece_id is not None:
            try:
                grain_free = grain_allows_rotation(project.piece_by_id(piece_id).grain)
            except KeyError:
                grain_free = True
        can_rotate = placed and grain_free
        rotate_piece.setEnabled(can_rotate)
        if can_rotate:
            rotate_tip = with_native_shortcuts(self._tr("tip.rotate_piece"))
        elif placed and not grain_free:
            rotate_tip = self._tr("status.cannot_rotate_grain")
        elif piece_id is not None:
            rotate_tip = self._tr("status.place_piece_before_rotate")
        else:
            rotate_tip = self._tr("status.select_piece_first")
        rotate_piece.setStatusTip(rotate_tip)

    def _explorer_selection_kind(self) -> str | None:
        item = self.explorer.currentItem()
        if item is None:
            return None
        parsed = parse_explorer_role(item.data(0, Qt.ItemDataRole.UserRole))
        if parsed is None:
            return None
        return parsed[0]

    def _sync_edit_selection_actions(self) -> None:
        """Enable Edit selection actions only when they have a usable target."""
        explorer_kind = self._explorer_selection_kind()
        has_piece = self.workspace.selection.current() is not None
        selected = self.workspace.selection.selected()
        single_piece = len(selected) == 1
        has_selection = bool(selected)
        has_focus_board = self.workspace.focused_board_id() is not None
        explorer_piece_or_board = explorer_kind in {"piece", "board"}
        project = self.services.projects.current_project
        has_canvas_pieces = bool(project and project.placements)

        can_delete_or_duplicate = (
            has_piece or explorer_piece_or_board or has_focus_board
        )
        can_edit = explorer_piece_or_board or single_piece or has_focus_board
        can_rename = explorer_kind in {"piece", "board", "project"} or single_piece
        can_copy = explorer_piece_or_board or single_piece or has_focus_board

        pairs = (
            (
                "delete_piece",
                can_delete_or_duplicate,
                "tip.delete_piece",
                "status.nothing_to_delete",
            ),
            (
                "duplicate_piece",
                can_delete_or_duplicate,
                "tip.duplicate_piece",
                "status.nothing_to_duplicate",
            ),
            (
                "edit_selection",
                can_edit,
                "tip.edit_selection",
                "status.nothing_to_edit_selection",
            ),
            (
                "rename_selection",
                can_rename,
                "tip.rename_selection",
                "status.nothing_to_rename_selection",
            ),
            (
                "copy_selection_id",
                can_copy,
                "tip.copy_selection_id",
                "status.nothing_to_copy_id",
            ),
            (
                "select_all_pieces",
                has_canvas_pieces,
                "tip.select_all_pieces",
                "status.no_pieces_to_select",
            ),
            (
                "deselect_pieces",
                has_selection,
                "tip.deselect_pieces",
                "status.nothing_to_deselect",
            ),
            (
                "invert_selection",
                has_canvas_pieces,
                "tip.invert_selection",
                "status.no_pieces_to_select",
            ),
        )
        for key, enabled, tip_key, disabled_tip in pairs:
            action = self._actions.get(key)
            if action is None:
                continue
            action.setEnabled(enabled)
            action.setStatusTip(
                with_native_shortcuts(self._tr(tip_key))
                if enabled
                else self._tr(disabled_tip)
            )

        swap = self._actions.get("swap_pieces")
        if swap is not None:
            blocked = "status.swap_need_two"
            if project is not None and len(selected) == 2:
                blocked = swap_block_reason(project, selected[0], selected[1])
            can_swap = blocked is None
            swap.setEnabled(can_swap)
            swap.setStatusTip(
                with_native_shortcuts(self._tr("tip.swap_pieces"))
                if can_swap
                else self._tr(blocked or "status.swap_need_two")
            )

        suggest = self._actions.get("suggest_gap")
        if suggest is not None:
            piece_id = self._suggest_gap_piece_id()
            can_suggest = False
            disabled_tip = "status.select_piece_first"
            if project is not None and piece_id is not None:
                placed = project.placement_by_piece_id(piece_id) is not None
                if placed:
                    can_suggest = True
                elif self.workspace.placement_target_board_id() is not None:
                    can_suggest = True
                else:
                    disabled_tip = "status.place_needs_board_focus"
            suggest.setEnabled(can_suggest)
            suggest.setStatusTip(
                with_native_shortcuts(self._tr("tip.suggest_gap"))
                if can_suggest
                else self._tr(disabled_tip)
            )
        self._update_selection_status()
        self._sync_copy_piece_size_action()
        self._sync_copy_board_size_action()

    def _sync_solution_actions(self) -> None:
        """Enable solution actions only when they can do useful work."""
        total = len(self.services.layout.solutions)
        display = self._ensure_solution_display_indexes()
        visible = len(display)
        has_any = total > 0
        has_visible = visible > 0
        has_multiple_visible = visible > 1
        self._actions["apply_layout"].setEnabled(has_any)
        self._actions["export_selected"].setEnabled(has_any)
        self._actions["export_cut_list"].setEnabled(has_any)
        self._actions["export_quote"].setEnabled(has_any)
        self._actions["previous_solution"].setEnabled(has_multiple_visible)
        self._actions["next_solution"].setEnabled(has_multiple_visible)

        selected = self.services.layout.selected_solution if has_any else None
        has_omitted = selected is not None and bool(selected.omitted_piece_ids)
        outdated = self.services.layout.solutions_outdated
        can_repack = has_omitted and not outdated
        repack = self._actions.get("repack_omitted")
        if repack is not None:
            repack.setEnabled(can_repack)
            if not has_any:
                repack_tip = with_native_shortcuts(
                    self._tr("status.repack_need_partial")
                )
            elif outdated:
                repack_tip = with_native_shortcuts(
                    self._tr("tip.repack_omitted_outdated")
                )
            elif not has_omitted:
                repack_tip = with_native_shortcuts(self._tr("tip.repack_omitted_none"))
            else:
                repack_tip = with_native_shortcuts(self._tr("tip.repack_omitted"))
            repack.setStatusTip(repack_tip)

        has_offcuts = selected is not None and bool(selected.offcuts)
        can_promote = has_offcuts and not outdated
        promote = self._actions.get("promote_offcuts")
        if promote is not None:
            promote.setEnabled(can_promote)
            if not has_any:
                promote_tip = with_native_shortcuts(
                    self._tr("status.promote_need_offcuts")
                )
            elif outdated:
                promote_tip = with_native_shortcuts(
                    self._tr("tip.promote_offcuts_outdated")
                )
            elif not has_offcuts:
                promote_tip = with_native_shortcuts(
                    self._tr("tip.promote_offcuts_none")
                )
            else:
                promote_tip = with_native_shortcuts(self._tr("tip.promote_offcuts"))
            promote.setStatusTip(promote_tip)

        pin = getattr(self, "pin_reference_button", None)
        if pin is not None:
            pin.setEnabled(has_multiple_visible)

        sort = getattr(self, "comparator_sort", None)
        sort_label = getattr(self, "comparator_sort_label", None)
        complete_only = getattr(self, "comparator_complete_only", None)
        if sort is not None:
            sort.setEnabled(has_any)
        if sort_label is not None:
            sort_label.setEnabled(has_any)
        if complete_only is not None:
            complete_only.setEnabled(has_any)

        need_layout = with_native_shortcuts(self._tr("status.calculate_layout_first"))
        only_one = with_native_shortcuts(self._tr("status.only_one_visible_solution"))
        no_match = with_native_shortcuts(self._tr("status.no_solutions_match_filter"))
        apply = self._actions["apply_layout"]
        export = self._actions["export_selected"]
        cut_list = self._actions["export_cut_list"]
        quote = self._actions["export_quote"]
        previous = self._actions["previous_solution"]
        next_action = self._actions["next_solution"]
        if not has_any:
            apply_tip = need_layout
            export_tip = need_layout
            cut_list_tip = need_layout
            quote_tip = need_layout
        elif self.services.layout.solutions_outdated:
            apply_tip = with_native_shortcuts(self._tr("tip.apply_layout_outdated"))
            export_tip = with_native_shortcuts(self._tr("tip.export_selected_outdated"))
            cut_list_tip = with_native_shortcuts(
                self._tr("tip.export_cut_list_outdated")
            )
            quote_tip = with_native_shortcuts(self._tr("tip.export_quote_outdated"))
        else:
            apply_tip = with_native_shortcuts(self._tr("tip.apply_layout"))
            export_tip = with_native_shortcuts(self._tr("tip.export_selected"))
            cut_list_tip = with_native_shortcuts(self._tr("tip.export_cut_list"))
            quote_tip = with_native_shortcuts(self._tr("tip.export_quote"))
        apply.setStatusTip(apply_tip)
        export.setStatusTip(export_tip)
        cut_list.setStatusTip(cut_list_tip)
        quote.setStatusTip(quote_tip)
        explain = self._actions.get("explain_solution")
        if explain is not None:
            explain.setEnabled(has_any)
            if not has_any:
                explain_tip = need_layout
            elif self.services.layout.solutions_outdated:
                explain_tip = with_native_shortcuts(
                    self._tr("tip.explain_solution_outdated")
                )
            else:
                explain_tip = with_native_shortcuts(self._tr("tip.explain_solution"))
            explain.setStatusTip(explain_tip)
        if not has_any:
            nav_disabled_tip = need_layout
        elif not has_visible:
            nav_disabled_tip = no_match
        else:
            nav_disabled_tip = only_one
        outdated = self.services.layout.solutions_outdated
        if has_multiple_visible and outdated:
            previous_tip = with_native_shortcuts(
                self._tr("tip.previous_solution_outdated")
            )
            next_tip = with_native_shortcuts(self._tr("tip.next_solution_outdated"))
            pin_tip = with_native_shortcuts(self._tr("tip.pin_reference_outdated"))
        elif has_multiple_visible:
            previous_tip = with_native_shortcuts(self._tr("tip.previous_solution"))
            next_tip = with_native_shortcuts(self._tr("tip.next_solution"))
            pin_tip = self._tr("tip.pin_reference")
        else:
            previous_tip = nav_disabled_tip
            next_tip = nav_disabled_tip
            pin_tip = nav_disabled_tip
        previous.setStatusTip(previous_tip)
        next_action.setStatusTip(next_tip)
        if pin is not None:
            pin.setToolTip(pin_tip)
            pin.setStatusTip(pin_tip)
        if sort is not None:
            sort_tip = self._tr("tip.comparator_sort") if has_any else need_layout
            sort.setToolTip(sort_tip)
            sort.setStatusTip(sort_tip)
        if complete_only is not None:
            filter_tip = (
                self._tr("tip.comparator_complete_only") if has_any else need_layout
            )
            complete_only.setToolTip(filter_tip)
            complete_only.setStatusTip(filter_tip)

    def _sync_timeline_actions(self) -> None:
        """Enable Timeline export only when there are events to export."""
        action = self._actions.get("export_timeline")
        if action is None:
            return
        entries = self.services.timeline.filtered(
            self.console.current_filter_event(),
            algorithm=self.console.current_filter_algorithm(),
            since=self.console.current_filter_since(),
        )
        has_events = bool(entries)
        action.setEnabled(has_events)
        tip_key = (
            "tip.export_timeline" if has_events else "status.timeline_export_empty"
        )
        tip = self._tr(tip_key)
        action.setStatusTip(with_native_shortcuts(tip) if tip != tip_key else tip)

    def _on_timeline_filters_changed(self) -> None:
        """Sync UI state and persist Timeline filters/mode in user preferences."""
        self._sync_timeline_actions()
        prefs = self.services.preferences.current
        updated = dataclass_replace(
            prefs,
            timeline_event_filter=self.console.current_filter_event(),
            timeline_algorithm_filter=self.console.current_filter_algorithm(),
            timeline_period_seconds=self.console.current_filter_period_seconds(),
            timeline_replay_mode=self.console.current_replay_mode(),
            timeline_replay_interval_ms=self.console.current_replay_interval_ms(),
            timeline_follow_latest=self.console.follows_latest(),
        )
        if updated != prefs:
            self.services.preferences.update(updated)

    def _on_timeline_status_requested(self, message: str) -> None:
        """Show a Timeline panel status string in the main status bar."""
        if message:
            self.statusBar().showMessage(message, 3000)

    def _open_preferences(self) -> None:
        dialog = PreferencesDialog(
            self.services.preferences.current,
            self,
            catalog=self.services.material_catalog,
            pack_directory=self._suggested_preferences_directory(),
            on_pack_directory=self._remember_preferences_directory,
        )
        if dialog.exec() != PreferencesDialog.DialogCode.Accepted:
            return
        self.services.preferences.update(dialog.preferences())
        self._apply_preferences()
        self._status("status.prefs_saved")

    def _open_material_catalog(self) -> None:
        dialog = MaterialCatalogDialog(
            self.services.material_catalog,
            self,
            language=self._ui_language(),
            pack_directory=self._suggested_material_catalog_directory(),
            on_pack_directory=self._remember_material_catalog_directory,
        )
        dialog.exec()

    def _remember_catalog_entry(
        self,
        name: str,
        thickness_mm: float,
        *,
        length_mm: float | None = None,
        width_mm: float | None = None,
    ) -> None:
        self.services.material_catalog.remember(
            name,
            thickness_mm,
            length_mm=length_mm,
            width_mm=width_mm,
        )

    def _display_units(self) -> str:
        return self.services.preferences.current.units

    def _format_size(
        self,
        length_mm: float,
        width_mm: float,
        *,
        thickness_mm: float | None = None,
    ) -> str:
        return format_size(
            length_mm,
            width_mm,
            self._display_units(),
            thickness_mm=thickness_mm,
        )

    def _default_material(self) -> str:
        """Shop default for new boards and pieces (IDE-0053)."""
        from studio.preferences import normalize_default_material

        return normalize_default_material(
            self.services.preferences.current.default_material
        )

    def _format_length(self, value_mm: float) -> str:
        return format_length(value_mm, self._display_units())

    def _comparator_length(self, value_mm: float) -> str:
        """Compact Comparador cell. mm keeps the integer; cm/in add suffix."""
        units = self._display_units()
        if normalize_units(units) == "mm":
            return f"{value_mm:.0f}"
        return plan_length_label(value_mm, units)

    def _format_area(self, value_mm2: float) -> str:
        return format_area(value_mm2, self._display_units())

    def _format_summary_area(self, value_mm2: float) -> str:
        """Stock/piece area. Avoid scientific notation on large mm² totals."""
        units = normalize_units(self._display_units())
        if units == "mm":
            return f"{value_mm2:.0f} mm²"
        return format_area(value_mm2, units)

    def _format_material_cost(self, estimate) -> str:
        if not estimate.has_price:
            return self._tr("cost.none")
        text = self._tr("cost.amount", value=f"{estimate.total:.2f}")
        if estimate.missing_materials:
            return f"{text}{self._tr('cost.partial_mark')}"
        return text

    def _ui_language(self) -> str:
        return self.services.preferences.current.language

    def _tr(self, key: str, **kwargs: object) -> str:
        return tr(key, self._ui_language(), **kwargs)

    def _emit(self, event_name: str, **payload: object) -> None:
        self.services.events.publish(event_name, dict(payload))

    def _mark_project_modified(self, **payload: object) -> None:
        marked = self.services.mark_project_modified(**payload)
        self._refresh_solutions_outdated_banner()
        self._sync_solution_actions()
        self._sync_generate_actions()
        if marked:
            self._status("status.solutions_outdated", 5000)

    def _refresh_solutions_outdated_banner(self) -> None:
        outdated = self.services.layout.solutions_outdated
        banner = self.solutions_outdated_banner
        row = self.solutions_outdated_row
        if outdated:
            banner.setText(self._tr("comparator.solutions_outdated"))
            recalc = self.solutions_outdated_recalculate
            recalc.setText(self._tr("comparator.recalculate_layout"))
            tip = with_native_shortcuts(self._tr("tip.solve_layout_outdated"))
            recalc.setToolTip(tip)
            recalc.setStatusTip(tip)
            row.show()
        else:
            row.hide()
            banner.clear()

    def _status(self, key: str, timeout: int = 3000, **kwargs: object) -> None:
        self.statusBar().showMessage(
            with_native_shortcuts(self._tr(key, **kwargs)), timeout
        )

    def clear_inspector(self) -> None:
        """Show the empty Inspector state in the active language."""
        self.inspector.setText(
            f"{self._tr('inspector.title')}\n\n{self._tr('inspector.none')}"
        )

    def _retranslate_ui(self) -> None:
        """Refresh menus, docks, comparator chrome and explorer labels."""
        for key, menu in self._menus.items():
            menu.setTitle(self._tr(f"menu.{key}"))
        for key, action in self._actions.items():
            action.setText(self._tr(f"action.{key}"))
            tip_key = f"tip.{key}"
            tip = self._tr(tip_key)
            action.setStatusTip(with_native_shortcuts(tip) if tip != tip_key else "")
        self._recent_menu.setTitle(self._tr("menu.recent"))
        if hasattr(self, "_toolbar"):
            self._toolbar.setWindowTitle(self._tr("toolbar.main"))
        if hasattr(self, "_toolbar_toggle"):
            self._toolbar_toggle.setText(self._tr("action.toggle_toolbar"))
            self._sync_toolbar_toggle_tip()
        if hasattr(self, "_dock_toggles"):
            for key, action in self._dock_toggles.items():
                action.setText(self._tr(f"dock.{key}"))
            self._sync_dock_toggle_tips()

        self.explorer_dock.setWindowTitle(self._tr("dock.explorer"))
        self.inspector_dock.setWindowTitle(self._tr("dock.inspector"))
        self.console_dock.setWindowTitle(self._tr("dock.timeline"))
        self.solutions_dock.setWindowTitle(self._tr("dock.comparator"))
        self.console.retranslate(self._ui_language())

        self.solutions_table.setHorizontalHeaderLabels(
            [
                "#",
                self._tr("comparator.pieces"),
                self._tr("comparator.waste"),
                self._tr("comparator.board_free"),
                self._tr("comparator.cost"),
                self._tr("comparator.length"),
                self._tr("comparator.width"),
                self._tr("comparator.score"),
            ]
        )

        current_sort = self.comparator_sort.currentData() or self._comparator_sort_by
        self.comparator_sort.blockSignals(True)
        self.comparator_sort.clear()
        for key, _label in SORT_LABELS:
            self.comparator_sort.addItem(self._tr(f"sort.{key}"), key)
        index = self.comparator_sort.findData(current_sort)
        self.comparator_sort.setCurrentIndex(index if index >= 0 else 0)
        self.comparator_sort.blockSignals(False)

        self.comparator_sort_label.setText(self._tr("comparator.sort_by"))
        self.comparator_complete_only.setText(self._tr("comparator.complete_only"))
        self.pin_reference_button.setText(self._tr("comparator.pin_reference"))
        self.pin_reference_button.setToolTip(self._tr("tip.pin_reference"))
        self.pin_reference_button.setStatusTip(self._tr("tip.pin_reference"))
        self.comparator_diff_label.setText(self._tr("comparator.diff_title"))
        self._refresh_solutions_outdated_banner()
        self.solution_differences.setPlaceholderText(
            self._tr("comparator.diff_placeholder")
        )

        self._reload_recent_files_menu()
        self._update_project_path_status()
        self._update_placed_status()
        self._update_omitted_status()
        self._update_boards_status()
        self._update_board_thickness_status()
        self._update_board_material_status()
        self._update_board_utilization_status()
        self._update_solution_status()
        self._update_offcuts_status()
        self._update_kerf_status()
        self._update_zoom_status()
        self.workspace.retranslate(self._ui_language())
        self.update_undo_redo()
        self._sync_project_file_actions()
        self._sync_generate_actions()
        self._sync_solution_actions()
        self._sync_timeline_actions()
        self._sync_edit_selection_actions()
        self._sync_copy_inspector_action()
        self._sync_zoom_actions()
        self._sync_template_actions()
        self._sync_welcome_action()
        self._sync_view_actions()
        self._sync_dock_toggle_tips()
        self._sync_toolbar_toggle_tip()

    def _apply_preferences(self) -> None:
        from PySide6.QtWidgets import QApplication

        from studio.theme import apply_theme

        app = QApplication.instance()
        if isinstance(app, QApplication):
            apply_theme(app, self.services.preferences.current.theme)
        # Theme switch (esp. light/dark → system) can wipe QWidget min-heights.
        repolish_secondary_buttons(self)
        self._retranslate_ui()
        self._sync_view_actions()
        self._sync_edit_selection_actions()
        self.welcome.apply_language(self.services.preferences.current.language)
        self.workspace.reload_project()
        self._reload_explorer()
        self.welcome.set_recent_files(
            self.services.recent_files.existing_ordered_files(),
            pinned=list(self.services.recent_files.pinned),
        )
        if self.services.layout.selected_solution is not None:
            self._show_layout_solution(self.services.layout.selected_solution)
        else:
            self._refresh_inspector_from_context()
        self._reload_solution_table()

    def _solve_layout(self):
        from studio.solve_worker import run_solve_with_progress

        project = self.services.projects.current_project
        if project is None:
            self._status("status.nothing_to_solve")
            return
        if not project.boards and not project.pieces:
            self._status("status.solve_needs_inventory")
            return
        if not project.boards:
            self._status("status.solve_needs_boards")
            return
        if not project.pieces:
            self._status("status.solve_needs_pieces")
            return

        self._status("status.layout_computing", 0)
        self._emit(
            events.SOLUTION_GENERATION_STARTED,
            strategy=self.services.layout.strategy_name
            or self.services.preferences.current.strategy_name,
        )
        try:
            solution = run_solve_with_progress(
                parent=self,
                layout_service=self.services.layout,
                label=self._tr("progress.layout_label"),
                title=self._tr("progress.layout_title"),
                cancel_text=self._tr("progress.layout_cancel"),
            )
        except RuntimeError as exc:
            self._publish_solve_trace()
            self._emit(events.SOLUTION_GENERATED, status="error", detail=str(exc))
            self._status("status.layout_error", error=str(exc))
            return

        self._comparator_reference_index = None
        self._comparator_reference_pinned = False
        self._publish_solve_trace()

        if self.services.layout.stats.cancelled:
            self._reload_solution_table()
            self.inspector.setText(self._tr("inspector.layout_cancelled"))
            self._emit(events.SOLUTION_GENERATED, status="cancelled")
            self._refresh_solutions_outdated_banner()
            self._status("status.layout_cancelled")
            return

        if solution is None:
            self._show_no_solution_diagnosis()
            self._emit(events.SOLUTION_GENERATED, status="none", count=0)
            self._refresh_solutions_outdated_banner()
            self._status("status.layout_failed")
            return

        self._present_solved_layout(solution)

        solution_count = len(self.services.layout.solutions)
        self._emit(
            events.SOLUTION_GENERATED,
            status="ok" if solution.is_complete else "partial",
            count=solution_count,
        )

        if not solution.is_complete:
            self._status(
                "status.layout_partial",
                5000,
                omitted=len(solution.omitted_piece_ids),
                total=solution_count,
            )
            self._maybe_warn_solution_truncated_by_limit(solution_count)
            return

        self._announce_layout_ok(solution_count)

    def _present_solved_layout(self, solution) -> None:
        """Show the best/selected candidate on canvas, Inspector and Comparador."""
        self._reload_solution_table()
        self.workspace.preview_solution(solution)
        self._show_layout_solution(solution)
        self._reload_explorer()
        self._refresh_explorer_solution_markers()
        self._refresh_solutions_outdated_banner()
        self._reveal_comparator_after_solve()

    def _repack_omitted(self) -> None:
        frozen = self.services.layout.selected_solution
        if frozen is None:
            self._status("status.repack_need_partial")
            return
        if self.services.layout.solutions_outdated:
            self._status("status.repack_need_partial")
            return
        if not frozen.omitted_piece_ids:
            self._status("status.repack_no_omitted")
            return

        placed_before = len(frozen.placements)
        packed = self.services.layout.repack_omitted()
        if packed is None:
            self._status("status.repack_need_partial")
            return

        self._present_solved_layout(packed)
        added = len(packed.placements) - placed_before
        if added <= 0:
            self._status("status.repack_no_gain")
            return
        self._status(
            "status.repack_ok",
            added=added,
            omitted=len(packed.omitted_piece_ids),
        )

    def _promote_offcuts(self) -> None:
        project = self.services.projects.current_project
        solution = self.services.layout.selected_solution
        if project is None or solution is None:
            self._status("status.promote_need_offcuts")
            return
        if self.services.layout.solutions_outdated:
            self._status("status.promote_need_offcuts")
            return
        if not solution.offcuts:
            self._status("status.promote_none")
            return

        core = self.services.layout._solved_project
        if core is None:
            core = self.services.layout.to_core_project()
        if core is None:
            self._status("status.promote_need_offcuts")
            return

        boards = remnant_studio_boards(
            core,
            solution,
            casefolded_board_ids(project),
        )
        if not boards:
            self._status("status.promote_already")
            return

        self.services.commands.execute(PromoteOffcutsCommand(self.services, boards))
        self.workspace.reload_project()
        self._reload_explorer()
        self.update_window_title()
        self.update_undo_redo()
        self._mark_project_modified(reason="offcuts_promoted")
        self._status("status.promote_ok", n=len(boards))

    def _reveal_comparator_after_solve(self) -> None:
        """Bring Comparador forward so multi-candidate UAT is not buried under Timeline."""
        dock = getattr(self, "solutions_dock", None)
        if dock is None:
            return
        dock.show()
        self._raise_dock(dock)

    def _announce_layout_ok(self, shown: int) -> None:
        """Status after a complete solve: count + why there aren't more."""
        if shown <= 1 and int(self.services.layout.stats.accepted) <= 1:
            stats = self.services.layout.stats
            self._status(
                "status.layout_ok_single",
                8000,
                generated=int(stats.generated),
                unique=int(stats.unique),
            )
            return
        self._status("status.layout_ok", 8000, n=shown)
        self._maybe_warn_solution_truncated_by_limit(shown)

    def _maybe_warn_solution_truncated_by_limit(self, shown: int) -> None:
        """Hint when more accepted candidates exist than currently shown."""
        accepted = int(self.services.layout.stats.accepted)
        if accepted <= shown:
            return
        limit = int(self.services.preferences.current.max_solutions)
        self._status(
            "status.layout_truncated_by_limit",
            7000,
            shown=shown,
            accepted=accepted,
            limit=limit,
        )

    def _publish_solve_trace(self) -> None:
        from studio.solve_trace_publisher import publish_solve_trace

        publish_solve_trace(self.services.events, self.services.layout.trace)
        self.console.set_phase_trace(self.services.layout.trace)

    def _show_no_solution_diagnosis(self) -> None:
        lines = [self._tr("inspector.no_solution"), ""]
        lines.extend(self.services.layout.stats_summary_lines(self._ui_language()))
        self.inspector.setText("\n".join(lines))

    def _on_comparator_sort_changed(self, index: int) -> None:
        del index
        self._comparator_sort_by = self.comparator_sort.currentData() or "ranking"
        self._reload_solution_table()

    def _on_comparator_filter_toggled(self, checked: bool) -> None:
        self._comparator_complete_only = checked
        self._reload_solution_table()

    def _reload_solution_table(self):
        self.solutions_table.setRowCount(0)
        self.solution_thumbnails.clear()
        solutions = self.services.layout.solutions
        if not solutions:
            self.console.set_replay_solution(None)
            self.console.set_phase_trace(None)
        highlights = self.services.layout.solution_highlights
        self._solution_display_indexes = ordered_solution_indexes(
            solutions,
            sort_by=self._comparator_sort_by,
            complete_only=self._comparator_complete_only,
            board_waste=self.services.layout.board_waste_ratio,
            material_cost=self.services.layout.material_cost_total,
        )

        project = self.services.layout.solved_project
        svgs = [
            solution_to_svg(solutions[index], project)
            for index in self._solution_display_indexes
        ]
        pixmaps = solution_thumbnails(svgs, box=DEFAULT_THUMBNAIL_SIZE)

        for row, solution_index in enumerate(self._solution_display_indexes):
            solution = solutions[solution_index]
            self.solutions_table.insertRow(row)

            placed_label = str(len(solution.placements))
            if not solution.is_complete:
                placed_label += self._tr(
                    "comparator.unplaced_suffix",
                    n=len(solution.omitted_piece_ids),
                )

            values = [
                str(solution_index + 1),
                placed_label,
                f"{solution.waste_ratio:.1%}",
                f"{self.services.layout.board_waste_ratio(solution):.1%}",
                self._format_material_cost(
                    self.services.layout.material_cost_estimate(solution)
                ),
                self._comparator_length(solution.total_length_mm),
                self._comparator_length(solution.total_width_mm),
                f"{solution.score.total:.2f}",
            ]

            row_highlights = highlights.get(solution_index, [])
            highlight_text = self._tr(
                "comparator.best_in",
                items=", ".join(self._tr(key) for key in row_highlights),
            )

            for column, value in enumerate(values):
                item = QTableWidgetItem(value)
                if row_highlights:
                    item.setToolTip(highlight_text)
                    font = item.font()
                    font.setBold(True)
                    item.setFont(font)
                self.solutions_table.setItem(row, column, item)

            thumb = QListWidgetItem(f"#{solution_index + 1}")
            thumb.setData(Qt.ItemDataRole.UserRole, solution_index)
            thumb.setIcon(QIcon(pixmaps[row]))
            thumb.setSizeHint(
                QSize(
                    DEFAULT_THUMBNAIL_SIZE.width() + 16,
                    DEFAULT_THUMBNAIL_SIZE.height() + 28,
                )
            )
            if row_highlights:
                thumb.setToolTip(highlight_text)
            self.solution_thumbnails.addItem(thumb)
        self.solutions_table.resizeColumnsToContents()

        selected = self.services.layout.selected_solution_index
        if selected in self._solution_display_indexes:
            display_row = self._solution_display_indexes.index(selected)
            self.solutions_table.selectRow(display_row)
            self.solution_thumbnails.setCurrentRow(display_row)

        self._decorate_comparator_reference()
        self._reload_solution_differences()
        self._sync_solution_actions()

    def _reference_row_brush(self) -> QBrush:
        from studio.theme_tokens import tokens_for

        theme = self.services.preferences.current.theme
        name = "light" if theme == "system" else theme
        tokens = tokens_for(name)
        color = QColor(tokens.alternate if tokens is not None else "#ebe1d4")
        return QBrush(color)

    def _decorate_comparator_reference(self) -> None:
        """Mark the pinned reference row/thumbnail (SCR-003)."""
        ref = self._comparator_reference_index
        pinned = self._comparator_reference_pinned and ref is not None
        brush = self._reference_row_brush() if pinned else QBrush()
        clear = QBrush()
        highlights = self.services.layout.solution_highlights

        for row, solution_index in enumerate(self._solution_display_indexes):
            is_ref = pinned and solution_index == ref
            number = str(solution_index + 1)
            label = (
                self._tr("comparator.reference_mark", n=number) if is_ref else number
            )
            row_highlights = highlights.get(solution_index, [])
            highlight_tip = (
                self._tr(
                    "comparator.best_in",
                    items=", ".join(self._tr(key) for key in row_highlights),
                )
                if row_highlights
                else ""
            )
            for column in range(self.solutions_table.columnCount()):
                item = self.solutions_table.item(row, column)
                if item is None:
                    continue
                if column == 0:
                    item.setText(label)
                item.setBackground(brush if is_ref else clear)
                if is_ref:
                    tip = self._tr("comparator.reference_tooltip", n=number)
                    item.setToolTip(f"{tip}\n{highlight_tip}" if highlight_tip else tip)
                else:
                    item.setToolTip(highlight_tip)

            thumb = self.solution_thumbnails.item(row)
            if thumb is not None:
                thumb.setText(
                    self._tr("comparator.reference_thumb", n=solution_index + 1)
                    if is_ref
                    else f"#{solution_index + 1}"
                )
                thumb.setToolTip(
                    (
                        self._tr("comparator.reference_tooltip", n=number)
                        + (f"\n{highlight_tip}" if highlight_tip else "")
                    )
                    if is_ref
                    else highlight_tip
                )

    def _pin_selected_as_reference(self) -> None:
        solutions = self.services.layout.solutions
        selected = self.services.layout.selected_solution_index
        if not solutions or selected < 0 or selected >= len(solutions):
            self._status("status.select_solution_first")
            return
        self._comparator_reference_index = selected
        self._comparator_reference_pinned = True
        self._decorate_comparator_reference()
        self._reload_solution_differences()
        self._status("status.reference_pinned", n=selected + 1)

    def _reload_solution_differences(self) -> None:
        solutions = self.services.layout.solutions
        language = self._ui_language()
        if len(solutions) < 2:
            self.solution_differences.setPlainText(
                "\n".join(format_diff_unavailable("diff.need_two", language))
            )
            return

        candidate_index = self.services.layout.selected_solution_index
        if candidate_index < 0 or candidate_index >= len(solutions):
            self.solution_differences.setPlainText(
                "\n".join(format_diff_unavailable("diff.select_solution", language))
            )
            return

        reference_index = self._comparator_reference_index
        if reference_index is None or reference_index >= len(solutions):
            reference_index = 0 if candidate_index != 0 else min(1, len(solutions) - 1)
            self._comparator_reference_index = reference_index

        reference = solutions[reference_index]
        candidate = solutions[candidate_index]
        layout = self.services.layout
        diff = compare_solutions(
            reference,
            candidate,
            reference_index=reference_index,
            candidate_index=candidate_index,
            board_waste_reference=layout.board_waste_ratio(reference),
            board_waste_candidate=layout.board_waste_ratio(candidate),
            cost_reference=layout.material_cost_total(reference),
            cost_candidate=layout.material_cost_total(candidate),
            language=language,
            units=self._display_units(),
        )
        self.solution_differences.setPlainText("\n".join(diff.summary_lines()))

    def _show_layout_solution(self, solution):
        """Show the selected solution in the Inspector, grouped (IDE-0247)."""
        sections = [
            self._solution_summary_lines(solution),
            self._solution_area_lines(),
            self._solution_rotation_lines(),
            self._solution_score_lines(),
            self._solution_offcut_lines(solution),
            [
                *(f"+ {item}" for item in solution.explanation.strengths),
                *(f"- {item}" for item in solution.explanation.weaknesses),
            ],
            self.services.layout.stats_summary_lines(self._ui_language()),
        ]

        lines = [self._tr("inspector.layout_title")]
        for section in sections:
            if section:
                lines.extend(["", *section])

        self.inspector.setText("\n".join(lines))
        self.console.set_replay_solution(solution)
        self._update_solution_status()
        self._update_offcuts_status()

    def _inspector_metric(self, key: str, **values: object) -> str:
        """Inspector line. A metric without value reads as an em dash."""
        empty = self._tr("inspector.empty_value")
        return self._tr(
            key,
            **{
                name: empty if value is None else value
                for name, value in values.items()
            },
        )

    def _solution_summary_lines(self, solution) -> list[str]:
        layout = self.services.layout
        metric = self._inspector_metric
        omitted = str(len(solution.omitted_piece_ids))
        if solution.omitted_piece_ids:
            omitted = f"{omitted} ({', '.join(solution.omitted_piece_ids)})"

        lines = [
            self._tr("inspector.section_summary"),
            metric(
                "inspector.solution",
                current=layout.selected_solution_index + 1,
                total=len(layout.solutions),
            ),
            metric(
                "inspector.strategy",
                name=layout.strategy_name or self._tr("inspector.strategy_unknown"),
            ),
            metric("inspector.complete", value=self._selected_solution_complete_text()),
            metric("inspector.placed", n=len(solution.placements)),
            metric("inspector.omitted", value=omitted),
            metric("inspector.panels_used", n=self._selected_solution_panel_count()),
            metric("inspector.total_score", value=self._selected_solution_score_text()),
            metric(
                "inspector.total_length",
                value=self._format_length(solution.total_length_mm),
            ),
            metric(
                "inspector.total_width",
                value=self._format_length(solution.total_width_mm),
            ),
            metric(
                "inspector.material_cost",
                value=self._format_material_cost(
                    layout.material_cost_estimate(solution)
                ),
            ),
        ]

        highlights = layout.solution_highlights.get(layout.selected_solution_index)
        if highlights:
            lines.append(
                metric(
                    "inspector.highlights",
                    items=", ".join(self._tr(key) for key in highlights),
                )
            )
        if layout.solutions_outdated:
            lines.append(self._tr("inspector.solutions_outdated"))
        return lines

    def _solution_area_lines(self) -> list[str]:
        metric = self._inspector_metric
        return [
            self._tr("inspector.section_areas"),
            metric(
                "inspector.area_panels",
                area=self._selected_solution_panel_area_text(),
            ),
            metric(
                "inspector.area_used",
                area=self._selected_solution_used_area_text(),
                value=self._selected_solution_board_utilization_text(),
            ),
            metric(
                "inspector.area_free",
                area=self._selected_solution_board_waste_area_text(),
                value=self._selected_solution_board_waste_text(),
            ),
            metric(
                "inspector.area_offcuts",
                area=self._selected_solution_offcut_area_text(),
                value=self._selected_solution_offcut_ratio_text(),
            ),
            metric(
                "inspector.area_bounding",
                area=self._selected_solution_bounding_area_text(),
                value=self._selected_solution_bounding_utilization_text(),
            ),
            metric(
                "inspector.area_gaps",
                area=self._selected_solution_waste_area_text(),
                value=self._selected_solution_waste_text(),
            ),
        ]

    def _solution_rotation_lines(self) -> list[str]:
        return [
            self._tr("inspector.section_rotation"),
            self._inspector_metric(
                "inspector.rotation_counts",
                rotated=self._selected_solution_rotated_count(),
                rotated_ratio=self._selected_solution_rotated_ratio_text(),
                unrotated=self._selected_solution_unrotated_count(),
                unrotated_ratio=self._selected_solution_unrotated_ratio_text(),
            ),
        ]

    def _solution_score_lines(self) -> list[str]:
        return [
            self._tr("inspector.section_scores"),
            self._inspector_metric(
                "inspector.partial_scores",
                waste=self._selected_solution_waste_score_text(),
                usage=self._selected_solution_material_usage_score_text(),
                cuts=self._selected_solution_cuts_score_text(),
                regularity=self._selected_solution_regularity_score_text(),
                grain=self._selected_solution_grain_score_text(),
            ),
        ]

    def _solution_offcut_lines(self, solution) -> list[str]:
        """Offcut statistics. Empty without offcuts: the section is hidden.

        Median and mean areas are computed values; the sizes belong to a real
        offcut, so they go on their own labelled line.
        """
        if not solution.offcuts:
            return []
        metric = self._inspector_metric
        return [
            self._tr("inspector.section_offcuts"),
            metric(
                "inspector.offcuts",
                n=len(solution.offcuts),
                area=self._format_area(solution.total_offcut_area_mm2),
            ),
            metric(
                "inspector.offcut_largest",
                area=self._selected_solution_largest_offcut_area_text(),
                size=self._selected_solution_largest_offcut_size_text(),
                share=self._selected_solution_largest_offcut_share_text(),
                aspect=self._selected_solution_largest_offcut_aspect_text(),
            ),
            metric(
                "inspector.offcut_smallest",
                area=self._selected_solution_smallest_offcut_area_text(),
                size=self._selected_solution_smallest_offcut_size_text(),
                share=self._selected_solution_smallest_offcut_share_text(),
                aspect=self._selected_solution_smallest_offcut_aspect_text(),
            ),
            metric(
                "inspector.offcut_median_area",
                area=self._selected_solution_median_offcut_area_text(),
            ),
            metric(
                "inspector.offcut_median_piece",
                size=self._selected_solution_median_offcut_size_text(),
                aspect=self._selected_solution_median_offcut_aspect_text(),
            ),
            metric(
                "inspector.offcut_mean_area",
                area=self._selected_solution_mean_offcut_area_text(),
            ),
            metric(
                "inspector.offcut_mean_piece",
                size=self._selected_solution_mean_offcut_size_text(),
                aspect=self._selected_solution_mean_offcut_aspect_text(),
            ),
            metric(
                "inspector.offcut_area_span",
                area=self._selected_solution_offcut_area_span_text(),
            ),
            metric(
                "inspector.offcut_aspects",
                average=self._selected_solution_offcut_aspect_average_text(),
                median=self._selected_solution_offcut_aspect_median_text(),
                geomean=self._selected_solution_offcut_aspect_geomean_text(),
                stddev=self._selected_solution_offcut_aspect_stddev_text(),
                span=self._selected_solution_offcut_aspect_span_text(),
                maximum=self._selected_solution_offcut_aspect_max_text(),
            ),
        ]

    def _on_timeline_replay_step(self, solution, reveal_count: int) -> None:
        if solution is None:
            return
        self.workspace.preview_solution(solution, reveal_count=reveal_count)
        total = len(solution.placements)
        if reveal_count <= 0:
            self._reload_solution_differences_at_step(0)
        elif reveal_count >= total:
            self._reload_solution_differences()
            if total > 0:
                last_id = solution.placements[total - 1].board_id
                self.workspace.select_piece(last_id)
        else:
            self._reload_solution_differences_at_step(reveal_count)
            last_id = solution.placements[reveal_count - 1].board_id
            self.workspace.select_piece(last_id)

        self._status(
            "status.timeline_replay",
            2000,
            current=reveal_count,
            total=total,
        )

    def _on_timeline_phase_step(self, event, step: int) -> None:
        """React to algorithm-phase replay without mutating the project."""
        total = self.console.phase_replay_total
        if event is None:
            self._status(
                "status.timeline_phase",
                2000,
                current=step,
                total=total,
                detail=self._tr("timeline.phase_idle_detail"),
            )
            return

        self._apply_timeline_context(event.payload)
        detail = tr(
            f"timeline.phase.{event.kind}",
            self._ui_language(),
        )
        algorithm = event.payload.get("algorithm")
        piece = event.payload.get("piece")
        if isinstance(algorithm, str) and algorithm:
            detail = f"{detail} · {algorithm}"
        if isinstance(piece, str) and piece:
            detail = f"{detail} · {piece}"
        duration = event.payload.get("duration_ms")
        if isinstance(duration, int):
            detail = f"{detail} · {duration} ms"

        self._status(
            "status.timeline_phase",
            2500,
            current=step,
            total=total,
            detail=detail,
        )

    def _on_timeline_entry_selected(self, entry) -> None:
        """Seek Workspace/Comparator context from a clicked Timeline fact."""
        self._apply_timeline_context(entry.payload)
        if entry.event_name == events.SOLUTION_SELECTED:
            index = entry.payload.get("index")
            if isinstance(index, int) and index >= 1:
                self._select_layout_solution(index - 1)

        label = tr(
            f"timeline.event.{entry.event_name}",
            self._ui_language(),
        )
        detail_parts: list[str] = [label]
        note = entry.payload.get("note")
        if isinstance(note, str) and note:
            detail_parts.append(note)
        algorithm = entry.payload.get("algorithm")
        if isinstance(algorithm, str) and algorithm:
            detail_parts.append(algorithm)
        piece = entry.payload.get("piece")
        if isinstance(piece, str) and piece:
            detail_parts.append(piece)
        self._status(
            "status.timeline_seek",
            3000,
            detail=" · ".join(detail_parts),
        )

    def _apply_timeline_context(self, payload: dict) -> None:
        """Select solution/piece hinted by a Timeline or SolveTrace payload."""
        algorithm = payload.get("algorithm")
        if isinstance(algorithm, str) and algorithm:
            self._select_solution_for_algorithm(algorithm)

        piece = payload.get("piece")
        if isinstance(piece, str) and piece:
            self.workspace.select_piece(piece)

    def _select_solution_for_algorithm(self, algorithm: str) -> None:
        """Select the first cached solution produced by ``algorithm``."""
        for index, solution in enumerate(self.services.layout.solutions):
            notes = solution.explanation.notes
            if notes and notes[0] == algorithm:
                if index != self.services.layout.selected_solution_index:
                    self._select_layout_solution(index)
                return

    def _reload_solution_differences_at_step(self, step: int) -> None:
        """Update the diff panel for Timeline-synced placement replay."""
        solutions = self.services.layout.solutions
        language = self._ui_language()
        if len(solutions) < 1:
            return

        candidate_index = self.services.layout.selected_solution_index
        if candidate_index < 0 or candidate_index >= len(solutions):
            return

        reference_index = self._comparator_reference_index
        if reference_index is None or reference_index >= len(solutions):
            reference_index = 0 if candidate_index != 0 else min(1, len(solutions) - 1)
            if reference_index >= len(solutions):
                reference_index = candidate_index
            self._comparator_reference_index = reference_index

        lines = compare_solutions_at_step(
            solutions[reference_index],
            solutions[candidate_index],
            step,
            reference_index=reference_index,
            candidate_index=candidate_index,
            language=language,
            units=self._display_units(),
        )
        self.solution_differences.setPlainText("\n".join(lines))
        self._raise_dock(self.solutions_dock)

    def _confirm_while_outdated(
        self,
        *,
        body_key: str,
        proceed_key: str,
    ) -> str:
        """Ask how to proceed when acting on stale solutions.

        Returns ``\"recalculate\"``, ``\"proceed\"``, or ``\"cancel\"``.
        """
        box = QMessageBox(self)
        box.setIcon(QMessageBox.Icon.Warning)
        box.setWindowTitle(self._tr("dialog.outdated_solutions_title"))
        box.setText(self._tr(body_key))
        recalc = box.addButton(
            self._tr("comparator.recalculate_layout"),
            QMessageBox.ButtonRole.AcceptRole,
        )
        proceed = box.addButton(
            self._tr(proceed_key),
            QMessageBox.ButtonRole.DestructiveRole,
        )
        box.addButton(QMessageBox.StandardButton.Cancel)
        box.setDefaultButton(recalc)
        box.exec()
        clicked = box.clickedButton()
        if clicked is recalc:
            return "recalculate"
        if clicked is proceed:
            return "proceed"
        return "cancel"

    def _confirm_apply_while_outdated(self) -> str:
        """Compatibility wrapper used by apply flow / tests."""
        choice = self._confirm_while_outdated(
            body_key="dialog.outdated_solutions_apply",
            proceed_key="dialog.outdated_solutions_apply_anyway",
        )
        return "apply" if choice == "proceed" else choice

    def _apply_layout(self):
        if self.services.layout.solutions_outdated:
            choice = self._confirm_apply_while_outdated()
            if choice == "recalculate":
                self._solve_layout()
                return
            if choice != "apply":
                return

        if not self.services.layout.apply_last_solution_to_current_project():
            self._status("status.calculate_layout_first")
            return

        self.workspace.reload_project()
        self.services.selection.clear()
        self._reload_explorer()
        self.update_undo_redo()
        self.update_window_title()

        selected_index = self.services.layout.selected_solution_index + 1
        solution_count = len(self.services.layout.solutions)

        self._status(
            "status.solution_applied",
            current=selected_index,
            total=solution_count,
        )
        self._emit(
            events.WORKSPACE_UPDATED,
            reason="apply_layout",
            index=selected_index,
        )

    def _previous_layout_solution(self):
        self._step_layout_solution(-1)

    def _next_layout_solution(self):
        self._step_layout_solution(1)

    def _ensure_solution_display_indexes(self) -> list[int]:
        """Refresh visible comparator order when the cache is empty."""
        if self._solution_display_indexes:
            return self._solution_display_indexes
        self._solution_display_indexes = ordered_solution_indexes(
            self.services.layout.solutions,
            sort_by=self._comparator_sort_by,
            complete_only=self._comparator_complete_only,
            board_waste=self.services.layout.board_waste_ratio,
            material_cost=self.services.layout.material_cost_total,
        )
        return self._solution_display_indexes

    def _step_layout_solution(self, delta: int) -> None:
        """Move selection along the comparator display order (SCR-003)."""
        display = self._ensure_solution_display_indexes()
        if not display:
            if self.services.layout.solutions:
                self._status("status.no_solutions_match_filter")
            else:
                self._status("status.no_solutions")
            return

        if len(display) == 1:
            only = display[0]
            if self.services.layout.selected_solution_index != only:
                solution = self.services.layout.select_solution(only)
                if solution is not None:
                    self.workspace.preview_solution(solution)
                    self._show_layout_solution(solution)
                    self._refresh_explorer_solution_markers()
                    self._reload_solution_table()
            accepted = int(self.services.layout.stats.accepted)
            cached = len(self.services.layout.solutions)
            if accepted > cached:
                limit = int(self.services.preferences.current.max_solutions)
                self._status(
                    "status.only_one_visible_truncated",
                    5000,
                    accepted=accepted,
                    limit=limit,
                )
            else:
                self._status("status.only_one_visible_solution", 5000)
            return

        next_index = step_display_index(
            display,
            self.services.layout.selected_solution_index,
            delta=delta,
        )
        if next_index is None:
            self._status("status.no_solutions")
            return

        solution = self.services.layout.select_solution(next_index)
        if solution is None:
            self._status("status.no_solutions")
            return

        self.workspace.preview_solution(solution)
        self._show_layout_solution(solution)
        self._refresh_explorer_solution_markers()
        self._reload_solution_table()

        index = self.services.layout.selected_solution_index + 1
        total = len(self.services.layout.solutions)

        self._status(
            "status.previewing_solution",
            5000,
            current=index,
            total=total,
        )
        self._emit(events.SOLUTION_SELECTED, index=index, total=total)

    def _on_solution_table_double_clicked(self, row: int, column: int):
        del column
        self._select_solution_from_table(row)

    def _select_solution_from_table(self, row: int):
        if row < 0 or row >= len(self._solution_display_indexes):
            return
        self._select_layout_solution(self._solution_display_indexes[row])

    def _on_solution_thumbnail_clicked(self, item: QListWidgetItem) -> None:
        solution_index = item.data(Qt.ItemDataRole.UserRole)
        if solution_index is None:
            return
        self._select_layout_solution(int(solution_index))

    def _export_cut_list(self) -> None:
        solution = self.services.layout.selected_solution
        if solution is None:
            self._status("status.calculate_layout_first")
            return

        if self.services.layout.solutions_outdated:
            choice = self._confirm_while_outdated(
                body_key="dialog.outdated_solutions_export",
                proceed_key="dialog.outdated_solutions_export_anyway",
            )
            if choice == "recalculate":
                self._solve_layout()
                return
            if choice != "proceed":
                return

        studio_project = self.services.projects.current_project
        prefs = self.services.preferences.current
        trace = {
            "include_traceability": prefs.export_include_plan_traceability,
            "strategy_name": self.services.layout.strategy_name or "",
            "units": prefs.units,
        }
        meta = CutListMeta(**trace)
        if studio_project is not None:
            meta = CutListMeta(
                project_name=studio_project.name,
                client=studio_project.client,
                reference=studio_project.reference,
                notes=studio_project.notes,
                kerf_mm=studio_project.kerf_mm,
                **trace,
            )
        cut_list = build_cut_list(solution, self.services.layout.solved_project, meta)

        preferred = self.services.preferences.current.cut_list_export_format
        if preferred not in {"csv", "pdf"}:
            preferred = "csv"
        selected_index = self.services.layout.selected_solution_index + 1
        default_name = f"boardcomposer-cut-list-{selected_index}.{preferred}"
        path, selected_filter = QFileDialog.getSaveFileName(
            self,
            self._tr("dialog.export_cut_list"),
            self._suggested_export_path(default_name),
            self._cut_list_export_file_filter(preferred),
        )
        if not path:
            return

        use_pdf = path.lower().endswith(".pdf") or "PDF" in (selected_filter or "")
        if use_pdf and not path.lower().endswith(".pdf"):
            path = f"{path}.pdf"
        elif not use_pdf and not path.lower().endswith(".csv"):
            path = f"{path}.csv"
        fmt = "pdf" if use_pdf else "csv"
        label = "PDF" if use_pdf else "CSV"

        self._emit(events.EXPORT_STARTED, format=label, path=path)
        try:
            payload = render_cut_list(cut_list, fmt)
            if isinstance(payload, bytes):
                Path(path).write_bytes(payload)
            else:
                Path(path).write_text(payload, encoding="utf-8")
        except OSError as exc:
            self._emit(events.EXPORT_FAILED, format=label, path=path, error=str(exc))
            self._status("status.export_failed", 5000, format=label, error=exc)
            return

        self._remember_export_directory(path)
        self._remember_cut_list_export_format(fmt)
        self._emit(events.EXPORT_COMPLETED, format=label, path=path)
        self._status("status.exported", 5000, format=label, path=path)
        self._offer_open_exported_path(path)

    def _export_quote(self) -> None:
        solution = self.services.layout.selected_solution
        if solution is None:
            self._status("status.calculate_layout_first")
            return

        if self.services.layout.solutions_outdated:
            choice = self._confirm_while_outdated(
                body_key="dialog.outdated_solutions_export",
                proceed_key="dialog.outdated_solutions_export_anyway",
            )
            if choice == "recalculate":
                self._solve_layout()
                return
            if choice != "proceed":
                return

        studio_project = self.services.projects.current_project
        prefs = self.services.preferences.current
        trace = {
            "include_traceability": prefs.export_include_plan_traceability,
            "strategy_name": self.services.layout.strategy_name or "",
            "labor_rate_eur_per_hour": prefs.quote_labor_eur_per_hour,
            "labor_minutes_per_piece": prefs.quote_labor_minutes_per_piece,
            "units": prefs.units,
        }
        meta = QuoteMeta(**trace)
        if studio_project is not None:
            meta = QuoteMeta(
                project_name=studio_project.name,
                client=studio_project.client,
                reference=studio_project.reference,
                notes=studio_project.notes,
                **trace,
            )
        report = build_quote(
            solution,
            self.services.layout.solved_project,
            self.services.material_catalog.price_map(),
            meta,
        )

        selected_index = self.services.layout.selected_solution_index + 1
        default_name = f"boardcomposer-quote-{selected_index}.pdf"
        path, _selected_filter = QFileDialog.getSaveFileName(
            self,
            self._tr("dialog.export_quote"),
            self._suggested_export_path(default_name),
            "PDF (*.pdf)",
        )
        if not path:
            return
        if not path.lower().endswith(".pdf"):
            path = f"{path}.pdf"
        label = "PDF"

        self._emit(events.EXPORT_STARTED, format=label, path=path)
        try:
            Path(path).write_bytes(quote_to_pdf(report))
        except OSError as exc:
            self._emit(events.EXPORT_FAILED, format=label, path=path, error=str(exc))
            self._status("status.export_failed", 5000, format=label, error=exc)
            return

        self._remember_export_directory(path)
        self._emit(events.EXPORT_COMPLETED, format=label, path=path)
        self._status("status.exported", 5000, format=label, path=path)
        self._offer_open_exported_path(path)

    def _cut_list_export_file_filter(self, preferred_format: str) -> str:
        csv_filter = "CSV (*.csv)"
        pdf_filter = "PDF (*.pdf)"
        if preferred_format == "pdf":
            return f"{pdf_filter};;{csv_filter}"
        return f"{csv_filter};;{pdf_filter}"

    def _remember_cut_list_export_format(self, fmt: str) -> None:
        prefs = self.services.preferences.current
        if prefs.cut_list_export_format == fmt:
            return
        self.services.preferences.update(
            dataclass_replace(prefs, cut_list_export_format=fmt)
        )

    def _export_timeline_history(self) -> None:
        from studio.timeline.export import timeline_to_csv, timeline_to_json

        store = self.services.timeline
        event_filter = self.console.current_filter_event()
        algo_filter = self.console.current_filter_algorithm()
        since_filter = self.console.current_filter_since()
        period_seconds = self.console.current_filter_period_seconds()
        entries = store.filtered(
            event_filter,
            algorithm=algo_filter,
            since=since_filter,
        )
        if not entries:
            self._status("status.timeline_export_empty")
            return

        preferred_format = self.services.preferences.current.timeline_export_format
        if preferred_format not in {"json", "csv"}:
            preferred_format = "json"
        default_name = f"boardcomposer-timeline.{preferred_format}"
        path, selected_filter = QFileDialog.getSaveFileName(
            self,
            self._tr("dialog.export_timeline"),
            self._suggested_export_path(default_name),
            self._timeline_export_file_filter(preferred_format),
        )
        if not path:
            return

        use_csv = path.lower().endswith(".csv") or "CSV" in (selected_filter or "")
        if use_csv and not path.lower().endswith(".csv"):
            path = f"{path}.csv"
        elif not use_csv and not path.lower().endswith(".json"):
            path = f"{path}.json"

        try:
            if use_csv:
                payload = timeline_to_csv(
                    store,
                    event_name=event_filter,
                    algorithm=algo_filter,
                    since=since_filter,
                )
            else:
                payload = timeline_to_json(
                    store,
                    event_name=event_filter,
                    algorithm=algo_filter,
                    since=since_filter,
                    period_seconds=period_seconds,
                )
            Path(path).write_text(payload, encoding="utf-8")
        except OSError as exc:
            self._status("status.timeline_export_failed", 5000, error=exc)
            return

        self._remember_export_directory(path)
        self._remember_timeline_export_format("csv" if use_csv else "json")
        self._status("status.timeline_exported", 5000, path=path)
        self._offer_open_exported_path(path)

    def _timeline_export_file_filter(self, preferred_format: str) -> str:
        """Put the last-used Timeline export format first in the dialog filter."""
        json_filter = "JSON (*.json)"
        csv_filter = "CSV (*.csv)"
        if preferred_format == "csv":
            return f"{csv_filter};;{json_filter}"
        return f"{json_filter};;{csv_filter}"

    def _remember_timeline_export_format(self, fmt: str) -> None:
        """Persist the last successful Timeline export format."""
        prefs = self.services.preferences.current
        if prefs.timeline_export_format == fmt:
            return
        self.services.preferences.update(
            dataclass_replace(prefs, timeline_export_format=fmt)
        )

    def _export_selected_solution(self):
        solution = self.services.layout.selected_solution

        if solution is None:
            self._status("status.calculate_layout_first")
            return

        if self.services.layout.solutions_outdated:
            choice = self._confirm_while_outdated(
                body_key="dialog.outdated_solutions_export",
                proceed_key="dialog.outdated_solutions_export_anyway",
            )
            if choice == "recalculate":
                self._solve_layout()
                return
            if choice != "proceed":
                return

        prefs = self.services.preferences.current
        dialog = ExportDialog(
            solution,
            self.services.layout.solved_project,
            prefs.export_options(),
            templates=self.services.export_templates,
            strategy_name=self.services.layout.strategy_name,
            solution_index=self.services.layout.selected_solution_index,
            language=self._ui_language(),
            templates_directory=self._suggested_export_templates_directory(),
            on_templates_directory=self._remember_export_templates_directory,
            material_prices=self.services.material_catalog.price_map(),
            ranked_count=len(self.services.layout.solutions),
            parent=self,
        )
        if dialog.exec() != ExportDialog.DialogCode.Accepted:
            return

        options = dialog.options()
        solutions = list(self.services.layout.solutions)
        if options.export_batch and len(solutions) >= 2:
            self._export_ranked_solutions(options, solutions)
            return

        selected_index = self.services.layout.selected_solution_index + 1
        default_filename = (
            f"boardcomposer-solution-{selected_index}.{options.extension}"
        )

        path, _selected_filter = QFileDialog.getSaveFileName(
            # pyright: ignore[reportArgumentType]
            self,
            self._tr("dialog.export_selected"),
            self._suggested_export_path(default_filename),
            options.file_filter,
        )
        if not path:
            return

        self._emit(
            events.EXPORT_STARTED,
            format=options.label,
            path=path,
        )
        try:
            payload = render_export(
                solution,
                self.services.layout.solved_project,
                options,
                strategy_name=self.services.layout.strategy_name,
                solution_index=self.services.layout.selected_solution_index,
                material_prices=self.services.material_catalog.price_map(),
            )
            write_export_payload(Path(path), payload, options)
        except OSError as exc:
            self._emit(
                events.EXPORT_FAILED,
                format=options.label,
                path=path,
                error=str(exc),
            )
            self._status(
                "status.export_failed",
                5000,
                format=options.label,
                error=exc,
            )
            return

        updated = dataclass_replace(
            prefs,
            export_format=options.format,
            export_include_metrics=options.include_metrics,
            export_include_explanation=options.include_explanation,
            export_include_offcuts=options.include_offcuts,
            export_include_piece_labels=options.include_piece_labels,
            export_include_offcut_labels=options.include_offcut_labels,
            export_include_panel_dimensions=options.include_panel_dimensions,
            export_include_plan_traceability=options.include_plan_traceability,
            export_pdf_paper=options.pdf_paper,
            export_pdf_orientation=options.pdf_orientation,
            export_pdf_scale=options.pdf_scale,
            export_pdf_margin_mm=options.pdf_margin_mm,
            export_raster_dpi=options.raster_dpi,
            export_jpeg_quality=options.jpeg_quality,
            export_batch=options.export_batch,
            last_export_directory=str(Path(path).expanduser().resolve().parent),
        )
        self.services.preferences.update(updated)

        self._emit(
            events.EXPORT_COMPLETED,
            format=options.label,
            path=path,
        )
        self._status("status.exported", 5000, format=options.label, path=path)
        self._offer_open_exported_path(path)

    def _export_ranked_solutions(
        self,
        options: ExportOptions,
        solutions: list,
    ) -> None:
        """Write every ranked candidate into a user-chosen folder."""
        start_dir = self.services.preferences.current.last_export_directory or ""
        if start_dir and not Path(start_dir).expanduser().is_dir():
            start_dir = ""
        directory = QFileDialog.getExistingDirectory(
            self,
            self._tr("dialog.export_batch_folder"),
            start_dir,
        )
        if not directory:
            return

        self._emit(
            events.EXPORT_STARTED,
            format=options.label,
            path=directory,
            count=len(solutions),
        )
        try:
            written = export_ranked_solutions(
                solutions,
                self.services.layout.solved_project,
                options,
                directory,
                strategy_name=self.services.layout.strategy_name,
                material_prices=self.services.material_catalog.price_map(),
            )
        except OSError as exc:
            self._emit(
                events.EXPORT_FAILED,
                format=options.label,
                path=directory,
                error=str(exc),
            )
            self._status(
                "status.export_failed",
                5000,
                format=options.label,
                error=exc,
            )
            return

        folder = str(Path(directory).expanduser().resolve())
        prefs = self.services.preferences.current
        updated = dataclass_replace(
            prefs,
            export_format=options.format,
            export_include_metrics=options.include_metrics,
            export_include_explanation=options.include_explanation,
            export_include_offcuts=options.include_offcuts,
            export_include_piece_labels=options.include_piece_labels,
            export_include_offcut_labels=options.include_offcut_labels,
            export_include_panel_dimensions=options.include_panel_dimensions,
            export_include_plan_traceability=options.include_plan_traceability,
            export_pdf_paper=options.pdf_paper,
            export_pdf_orientation=options.pdf_orientation,
            export_pdf_scale=options.pdf_scale,
            export_pdf_margin_mm=options.pdf_margin_mm,
            export_raster_dpi=options.raster_dpi,
            export_jpeg_quality=options.jpeg_quality,
            export_batch=options.export_batch,
            last_export_directory=folder,
        )
        self.services.preferences.update(updated)
        self._emit(
            events.EXPORT_COMPLETED,
            format=options.label,
            path=folder,
            count=len(written),
        )
        self._status(
            "status.exported_batch",
            5000,
            format=options.label,
            count=len(written),
            path=folder,
        )
        self._offer_open_exported_path(folder)

    def _suggested_export_path(self, default_filename: str) -> str:
        """Prefer last successful export folder when it still exists."""
        directory = self.services.preferences.current.last_export_directory
        if directory:
            folder = Path(directory).expanduser()
            if folder.is_dir():
                return str(folder / default_filename)
        return default_filename

    def _remember_export_directory(self, path: str | Path) -> None:
        """Persist the folder of a successful export for the next dialog."""
        folder = str(Path(path).expanduser().resolve().parent)
        prefs = self.services.preferences.current
        if prefs.last_export_directory == folder:
            return
        self.services.preferences.update(
            dataclass_replace(prefs, last_export_directory=folder)
        )

    def _offer_open_exported_path(self, path: str | Path) -> None:
        """After a successful export, offer to open the file or its folder."""
        from studio.file_reveal import open_local_path, reveal_in_file_manager

        target = Path(path)
        is_folder = target.is_dir()
        box = QMessageBox(self)
        box.setIcon(QMessageBox.Icon.Information)
        box.setWindowTitle(self._tr("export.done_title"))
        box.setText(
            self._tr(
                "export.done_message_folder" if is_folder else "export.done_message",
                path=str(path),
            )
        )
        open_button = box.addButton(
            self._tr("export.open_folder" if is_folder else "export.open_file"),
            QMessageBox.ButtonRole.AcceptRole,
        )
        # Reveal duplicates Open for directories (both open the folder itself).
        reveal_button = None
        if not is_folder:
            reveal_button = box.addButton(
                self._tr("export.reveal_folder"),
                QMessageBox.ButtonRole.ActionRole,
            )
        box.addButton(QMessageBox.StandardButton.Close)
        box.exec()

        clicked = box.clickedButton()
        if clicked is open_button:
            if not open_local_path(path):
                self._status("status.export_open_failed", 5000, path=path)
            return
        if reveal_button is not None and clicked is reveal_button:
            if not reveal_in_file_manager(path):
                self._status("status.export_reveal_failed", 5000, path=path)

    def _save_project(self) -> None:
        project = self.services.projects.current_project

        if project is None:
            self._status("status.nothing_to_save")
            return

        self._try_save_project()

    def _save_project_as(self) -> None:
        project = self.services.projects.current_project

        if project is None:
            self._status("status.nothing_to_save")
            return

        self._try_save_project_as()

    def _try_save_project(self) -> bool:
        """Save the current project. Return True only on success."""
        project = self.services.projects.current_project
        if project is None:
            return False

        filename = self.services.projects.filename
        if filename is None:
            return self._try_save_project_as()

        try:
            revision = save_project(project, filename)
        except OSError as exc:
            self._report_save_failure(exc)
            return False

        self._after_successful_save(filename, revision=revision)
        return True

    def _try_save_project_as(self) -> bool:
        """Prompt for a path and save. Return True only on success."""
        project = self.services.projects.current_project
        if project is None:
            return False

        path, _selected_filter = QFileDialog.getSaveFileName(
            self,
            self._tr("dialog.save_project"),
            self._suggested_project_path("boardcomposer-project.bcproj"),
            self._tr("dialog.filter_bcproj"),
        )

        if not path:
            return False

        try:
            revision = save_project(project, path)
        except OSError as exc:
            self._report_save_failure(exc)
            return False

        self._after_successful_save(path, revision=revision)
        return True

    def _after_successful_save(
        self,
        path: str | Path,
        *,
        revision: Path | None = None,
    ) -> None:
        saved = str(path)
        self.services.projects.mark_saved(saved)
        self._remember_project_directory(saved)
        self._reload_recent_files_menu()
        self.services.recent_files.add(saved)
        self.update_window_title()
        self._emit(events.PROJECT_SAVED, path=saved)
        if revision is not None:
            self._status(
                "status.project_saved_with_revision",
                5000,
                path=saved,
                revision=revision.name,
            )
        else:
            self._status("status.project_saved", 5000, path=saved)

    def _report_save_failure(self, error: OSError) -> None:
        message = self._tr("status.save_failed", error=error)
        QMessageBox.warning(
            self,
            self._tr("dialog.save_failed_title"),
            message,
        )
        self._status("status.save_failed", 5000, error=error)

    def _open_project(self):
        if not self._confirm_discard_unsaved_changes():
            return

        path, _selected_filter = QFileDialog.getOpenFileName(
            self,
            self._tr("dialog.open_project"),
            self._suggested_project_directory(),
            self._tr("dialog.filter_bcproj"),
        )

        if not path:
            return

        try:
            project = load_project(path)
        except UnsupportedProjectVersionError as error:
            QMessageBox.warning(self, self._tr("dialog.open_project"), str(error))
            return

        self.services.projects.open_project(project, path)
        self._remember_project_directory(path)
        self.services.recent_files.add(path)
        self._reload_recent_files_menu()
        self.services.layout.clear_solutions()
        self._clear_command_history()

        self._show_workspace()
        self.workspace.reload_project()
        self._reload_explorer()
        self._reload_solution_table()
        self.update_window_title()

        self._emit(events.PROJECT_OPENED, path=str(path))
        self._status("status.project_opened", path=path)

    def _reload_recent_files_menu(self):
        self.services.recent_files.prune_missing()
        recent = self.services.recent_files
        recent_paths = recent.ordered_files()
        clear_recent = self._actions.get("clear_recent")
        if clear_recent is not None:
            has_recent = bool(recent_paths)
            clear_recent.setEnabled(has_recent)
            clear_recent.setStatusTip(
                with_native_shortcuts(self._tr("tip.clear_recent"))
                if has_recent
                else self._tr("status.no_recent_to_clear")
            )

        self._recent_menu.clear()
        if hasattr(self, "welcome"):
            self.welcome.set_recent_files(recent_paths, pinned=list(recent.pinned))

        if not recent_paths:
            empty_action = QAction(self._tr("action.no_recent"), self)
            empty_action.setEnabled(False)
            empty_action.setStatusTip(self._tr("welcome.empty_recent"))
            self._recent_menu.addAction(empty_action)
            self._recent_menu.addSeparator()
            self._recent_menu.addAction(self._actions["clear_recent"])
            return

        for filename in recent_paths:
            label = Path(filename).name
            if recent.is_pinned(filename):
                label = f"★ {label}"
            tip_key = (
                "tip.recent_menu_pinned"
                if recent.is_pinned(filename)
                else "tip.recent_menu"
            )
            tip = self._tr(tip_key, path=filename)
            submenu = QMenu(label, self._recent_menu)
            submenu.setToolTipsVisible(True)
            menu_action = self._recent_menu.addMenu(submenu)
            menu_action.setToolTip(tip)
            menu_action.setStatusTip(tip)

            open_action = submenu.addAction(self._tr("action.open_recent"))
            open_tip = self._tr("tip.recent_menu_open", path=filename)
            open_action.setToolTip(open_tip)
            open_action.setStatusTip(open_tip)
            open_action.triggered.connect(
                lambda checked=False, path=filename: self._open_recent_project(path)
            )

            pinned = recent.is_pinned(filename)
            pin_action = submenu.addAction(
                self._tr("welcome.unpin_recent" if pinned else "welcome.pin_recent")
            )
            pin_tip = self._tr(
                "tip.recent_menu_unpin" if pinned else "tip.recent_menu_pin",
                path=filename,
            )
            pin_action.setToolTip(pin_tip)
            pin_action.setStatusTip(pin_tip)
            pin_action.triggered.connect(
                lambda checked=False, path=filename: self._toggle_pin_recent_file(path)
            )

            reveal_action = submenu.addAction(self._tr("welcome.reveal_folder"))
            reveal_tip = self._tr("tip.recent_menu_reveal", path=filename)
            reveal_action.setToolTip(reveal_tip)
            reveal_action.setStatusTip(reveal_tip)
            reveal_action.triggered.connect(
                lambda checked=False, path=filename: self._reveal_recent_file(path)
            )

            remove_action = submenu.addAction(self._tr("welcome.remove_recent"))
            remove_tip = self._tr("tip.recent_menu_remove", path=filename)
            remove_action.setToolTip(remove_tip)
            remove_action.setStatusTip(remove_tip)
            remove_action.triggered.connect(
                lambda checked=False, path=filename: self._remove_recent_file(path)
            )

        self._recent_menu.addSeparator()
        self._recent_menu.addAction(self._actions["clear_recent"])

    def _clear_recent_files(self) -> None:
        if not self.services.recent_files.files:
            self._status("status.no_recent_to_clear")
            return
        answer = QMessageBox.question(
            self,
            self._tr("dialog.clear_recent_title"),
            self._tr("dialog.clear_recent_body"),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
        self.services.recent_files.clear()
        self._reload_recent_files_menu()
        self._status("status.recent_cleared")

    def _remove_recent_file(self, path: str) -> None:
        if not self.services.recent_files.remove(path):
            return
        self._reload_recent_files_menu()
        self._status("status.recent_removed", path=path)

    def _toggle_pin_recent_file(self, path: str) -> None:
        if path not in self.services.recent_files.files:
            return
        pinned = self.services.recent_files.toggle_pin(path)
        self._reload_recent_files_menu()
        key = "status.recent_pinned" if pinned else "status.recent_unpinned"
        self._status(key, path=path)

    def _reveal_recent_file(self, path: str) -> None:
        from studio.file_reveal import reveal_in_file_manager

        if not reveal_in_file_manager(path):
            self._status("status.project_folder_failed")
            return
        self._status("status.project_folder_opened")

    def _open_recent_project(self, path: str):
        if not self._confirm_discard_unsaved_changes():
            return

        try:
            project = load_project(path)
        except (UnsupportedProjectVersionError, OSError) as error:
            self.services.recent_files.remove(path)
            self._reload_recent_files_menu()
            QMessageBox.warning(self, self._tr("dialog.open_project"), str(error))
            return

        self.services.projects.open_project(project, path)
        self._remember_project_directory(path)
        self.services.recent_files.add(path)
        self._reload_recent_files_menu()
        self.services.layout.clear_solutions()
        self._clear_command_history()

        self._show_workspace()
        self.workspace.reload_project()
        self._reload_explorer()
        self._reload_solution_table()
        self.update_window_title()

        self._emit(events.PROJECT_OPENED, path=str(path))
        self._status("status.project_opened", path=path)

    def _confirm_discard_unsaved_changes(self) -> bool:
        if not self.services.projects.is_modified:
            return True

        from studio.unsaved_changes import unsaved_changes_message

        project = self.services.projects.current_project
        project_name = project.name if project is not None else ""
        body = unsaved_changes_message(
            project_name,
            self.services.projects.filename,
            language=self._ui_language(),
        )

        box = QMessageBox(self)
        box.setIcon(QMessageBox.Icon.Warning)
        box.setWindowTitle(self._tr("dialog.unsaved_title"))
        box.setText(body)
        save_button = box.addButton(
            self._tr("dialog.unsaved_save"),
            QMessageBox.ButtonRole.AcceptRole,
        )
        discard_button = box.addButton(
            self._tr("dialog.unsaved_discard"),
            QMessageBox.ButtonRole.DestructiveRole,
        )
        cancel_button = box.addButton(
            self._tr("dialog.unsaved_cancel"),
            QMessageBox.ButtonRole.RejectRole,
        )
        box.setDefaultButton(save_button)
        box.exec()

        clicked = box.clickedButton()
        if clicked is cancel_button:
            return False
        if clicked is discard_button:
            return True
        return self._try_save_project()

    def _restore_window_layout(self) -> None:
        """Restore geometry and dock/toolbar state from preferences."""
        prefs = self.services.preferences.current
        if prefs.window_geometry:
            geometry = QByteArray.fromBase64(
                prefs.window_geometry.encode("ascii", errors="ignore")
            )
            if not geometry.isEmpty():
                self.restoreGeometry(geometry)
        if prefs.window_state:
            state = QByteArray.fromBase64(
                prefs.window_state.encode("ascii", errors="ignore")
            )
            if not state.isEmpty():
                self.restoreState(state)
        self._ensure_bottom_docks_tabified()

    def _ensure_bottom_docks_tabified(self) -> None:
        """Re-tabify Timeline/Comparator if restoreState left them ungrouped."""
        console = getattr(self, "console_dock", None)
        solutions = getattr(self, "solutions_dock", None)
        if console is None or solutions is None:
            return
        if not _qt_is_valid(console) or not _qt_is_valid(solutions):
            return
        if solutions in self.tabifiedDockWidgets(console):
            return
        if console.isFloating() or solutions.isFloating():
            return
        self.tabifyDockWidget(console, solutions)

    def _reset_window_layout(self) -> None:
        """Restore factory dock/toolbar layout and persist it."""
        factory_geometry = getattr(self, "_factory_window_geometry", None)
        factory_state = getattr(self, "_factory_window_state", None)
        if factory_geometry:
            self.restoreGeometry(QByteArray(factory_geometry))
        if factory_state:
            self.restoreState(QByteArray(factory_state))

        self._toolbar.setVisible(True)
        for dock in (
            self.explorer_dock,
            self.inspector_dock,
            self.console_dock,
            self.solutions_dock,
        ):
            dock.setVisible(True)
        self._raise_dock(self.console_dock)

        self._persist_window_layout()
        self._status("status.window_layout_reset")

    def _raise_dock(self, dock: QDockWidget) -> None:
        """Raise a dock tab/window safely (deferred; avoids macOS SIGSEGV).

        Calling ``QWidget.raise_()`` synchronously from a QAction slot while
        QDockWidget is mid-layout update can crash Qt 6.11 on macOS
        (``QDockWidget::event`` / pointer auth failure). Defer to next tick
        and skip destroyed or hidden docks.
        """
        if dock is None:
            return
        QTimer.singleShot(0, lambda d=dock: self._raise_dock_now(d))

    def _raise_dock_now(self, dock: QDockWidget) -> None:
        if not _qt_is_valid(dock) or not dock.isVisible():
            return
        dock.raise_()

    def _persist_window_layout(self) -> None:
        """Save geometry and dock/toolbar state into preferences."""
        prefs = self.services.preferences.current
        geometry = _qbytearray_to_bytes(self.saveGeometry().toBase64()).decode("ascii")
        state = _qbytearray_to_bytes(self.saveState().toBase64()).decode("ascii")
        try:
            self.services.preferences.update(
                dataclass_replace(
                    prefs,
                    window_geometry=geometry,
                    window_state=state,
                )
            )
        except OSError:
            # Prefer closing over failing if preferences.json is unreachable.
            pass

    def _close_event(self, event):
        try:
            if not self._confirm_discard_unsaved_changes():
                event.ignore()
                return
            self._persist_window_layout()
            event.accept()
        except KeyboardInterrupt:
            # Ctrl+C while a modal dialog/persist runs — still quit cleanly.
            try:
                self._persist_window_layout()
            except OSError:
                pass
            event.accept()

    def showEvent(self, event) -> None:  # pylint: disable=invalid-name
        """Process pending layout events so widgets have correct geometry."""
        super().showEvent(event)
        from PySide6.QtWidgets import QApplication

        app = QApplication.instance()
        if app is not None:
            app.processEvents()
            app.processEvents()

    def closeEvent(  # pylint: disable=invalid-name
        self,
        event: QCloseEvent,
    ) -> None:
        """Handle the Qt window close event."""
        self._close_event(event)

    def _explorer_context_tip_key(self, key: str, role: object) -> str | None:
        """Return i18n tip key for an Explorador context action (or None)."""
        if key == "rename":
            parsed = parse_explorer_role(role)
            if parsed is not None and parsed[0] == "project":
                return "tip.rename_project"
            return "tip.rename_selection"
        if key == "edit":
            parsed = parse_explorer_role(role)
            if parsed is not None and parsed[0] == "project":
                return "tip.edit_project_metadata"
            return "tip.edit_selection"
        if key == "preview_solution":
            if self.services.layout.solutions_outdated:
                return "tip.preview_solution_outdated"
            return "tip.preview_solution"
        tips = {
            "edit": "tip.edit_selection",
            "duplicate": "tip.duplicate_piece",
            "delete": "tip.delete_piece",
            "copy_id": "tip.copy_selection_id",
            "copy_size": "tip.copy_piece_size",
            "copy_board_size": "tip.copy_board_size",
            "add_board": "tip.add_board",
            "add_piece": "tip.add_piece",
            "reveal_folder": "tip.reveal_project_folder",
            "copy_path": "tip.copy_project_path",
        }
        return tips.get(key)

    def _on_explorer_context_menu(self, position: QPoint) -> None:
        item = self.explorer.itemAt(position)
        if item is None:
            return
        role = item.data(0, Qt.ItemDataRole.UserRole)
        actions = explorer_context_actions(role)
        if not actions:
            return

        self.explorer.setCurrentItem(item)
        menu = QMenu(self)
        triggered: dict[QAction, str] = {}
        project = self.services.projects.current_project
        for key in actions:
            action = menu.addAction(self._tr(f"explorer.context.{key}"))
            if key in {"reveal_folder", "copy_path"} and (
                not self.services.projects.filename
            ):
                action.setEnabled(False)
                unavailable = (
                    "status.project_path_unavailable"
                    if key == "copy_path"
                    else "status.project_folder_unavailable"
                )
                action.setStatusTip(self._tr(unavailable))
            elif key == "place_on_board":
                parsed = parse_explorer_role(role)
                can_place = False
                already_placed = False
                if parsed is not None and parsed[0] == "piece" and project is not None:
                    already_placed = (
                        project.placement_by_piece_id(parsed[1]) is not None
                    )
                    if (
                        not already_placed
                        and self.workspace.placement_target_board_id() is not None
                    ):
                        can_place = True
                action.setEnabled(can_place)
                if can_place:
                    action.setStatusTip(self._tr("explorer.context.place_on_board"))
                elif already_placed:
                    action.setStatusTip(
                        self._tr("status.piece_already_placed", id=parsed[1])
                    )
                else:
                    action.setStatusTip(self._tr("status.place_needs_board_focus"))
            else:
                tip_key = self._explorer_context_tip_key(key, role)
                if tip_key is not None:
                    tip = self._tr(tip_key)
                    action.setStatusTip(
                        with_native_shortcuts(tip) if tip != tip_key else tip
                    )
            triggered[action] = key
        chosen = menu.exec(self.explorer.viewport().mapToGlobal(position))
        if chosen is None:
            return
        action_key = triggered.get(chosen)
        if action_key is None:
            return
        self._run_explorer_context_action(action_key, role)

    def _run_explorer_context_action(self, action_key: str, role: object) -> None:
        parsed = parse_explorer_role(role)
        if parsed is None:
            return
        kind, object_id = parsed

        if kind == "project" and action_key == "rename":
            self._rename_project()
            return
        if kind == "project" and action_key == "edit":
            self._edit_project_metadata()
            return
        if kind == "project" and action_key == "reveal_folder":
            self._reveal_project_folder()
            return
        if kind == "project" and action_key == "copy_path":
            self._copy_project_path()
            return
        if action_key == "add_board":
            self._add_board()
            return
        if action_key == "add_piece":
            self._add_piece()
            return
        if action_key == "preview_solution" and kind == "solution":
            try:
                index = int(object_id)
            except ValueError:
                return
            self._select_layout_solution(index)
            return
        if action_key == "copy_id" and kind in {"piece", "board"}:
            self._copy_text_to_clipboard(object_id)
            self._status("status.id_copied", id=object_id)
            return
        if action_key == "copy_size" and kind == "piece":
            self._copy_piece_size(object_id)
            return
        if action_key == "copy_board_size" and kind == "board":
            self._copy_board_size(object_id)
            return
        if kind == "piece":
            if action_key == "place_on_board":
                # Do not select_piece first: it clears the red highlight even
                # though sticky target remains; place, then select.
                self._place_piece_on_focused_board(object_id)
                return
            self.workspace.select_piece(object_id)
            self.services.selection.select_one(object_id)
            if action_key == "edit":
                self._edit_piece(object_id)
            elif action_key == "rename":
                self._rename_piece(object_id)
            elif action_key == "duplicate":
                self._duplicate_selected_piece()
            elif action_key == "delete":
                self._delete_selected_piece()
            return
        if kind == "board":
            if action_key == "edit":
                self._edit_board(object_id)
            elif action_key == "rename":
                self._rename_board(object_id)
            elif action_key == "duplicate":
                self._duplicate_board(object_id)
            elif action_key == "delete":
                self._delete_board(object_id)

    def _copy_text_to_clipboard(self, text: str) -> None:
        from PySide6.QtWidgets import QApplication

        clipboard = QApplication.clipboard()
        if clipboard is not None:
            clipboard.setText(text)

    def _duplicate_board(self, board_id: str) -> None:
        project = self.services.projects.current_project
        if project is None:
            return
        source = next(
            (board for board in project.boards if board.board_id == board_id),
            None,
        )
        if source is None:
            return

        existing_ids = casefolded_board_ids(project)
        new_id = allocate_unique_board_id(f"{source.board_id}-copy", existing_ids)
        clone = dataclass_replace(source, board_id=new_id)
        command = DuplicateBoardCommand(self.services, clone)
        self.services.commands.execute(command)

        self.workspace.reload_project()
        self._reload_explorer()
        self.select_explorer_board(new_id)
        self._mark_project_modified(reason="board_duplicated")
        self.update_window_title()
        self.update_undo_redo()
        self._status("status.board_duplicated", id=new_id)

    def _reveal_project_folder(self) -> None:
        from studio.file_reveal import reveal_in_file_manager

        filename = self.services.projects.filename
        if not filename:
            self._status("status.project_folder_unavailable")
            return
        if not reveal_in_file_manager(filename):
            self._status("status.project_folder_failed")
            return
        self._status("status.project_folder_opened")

    def _copy_project_path(self) -> None:
        """Copy the saved .bcproj path (IDE-0061)."""
        filename = self.services.projects.filename
        if not filename:
            self._status("status.project_path_unavailable")
            return
        self._copy_text_to_clipboard(filename)
        self._status("status.project_path_copied")

    def _diff_bcproj(self) -> None:
        """Open structural .bcproj diff dialog (FLW-006 / Core ``diff_bcproj``)."""
        project = self.services.projects.current_project
        current = project_to_dict(project) if project is not None else None
        filename = self.services.projects.filename
        start_dir = self._suggested_diff_directory()
        if not start_dir:
            start_dir = str(Path(filename).parent) if filename else str(Path.home())
        label = filename or (
            self._tr("diff_bcproj.current_project") if current is not None else None
        )
        dialog = BcprojDiffDialog(
            self,
            language=self._ui_language(),
            current_project=current,
            current_label=label,
            project_path=filename,
            start_dir=start_dir,
            on_path_chosen=self._remember_diff_directory,
        )
        if dialog.exec() != dialog.DialogCode.Accepted:
            return
        if dialog.restore_path is not None:
            self._restore_local_revision(Path(dialog.restore_path))

    def _restore_latest_local_revision(self) -> None:
        """Restore the newest local ring snapshot (Project menu / shortcut)."""
        filename = self.services.projects.filename
        if not filename:
            self._status("status.revision_restore_no_file")
            return
        revision = latest_revision(filename)
        if revision is None:
            self._status("status.revision_restore_empty")
            return
        self._restore_local_revision(revision)

    def _export_revision_backup(self) -> None:
        """Copy .bcproj + revision ring to a user-chosen folder (DT-0006 D)."""
        filename = self.services.projects.filename
        if not filename:
            self._status("status.revision_backup_no_file")
            return
        dest = QFileDialog.getExistingDirectory(
            self,
            self._tr("dialog.export_revision_backup"),
            self._suggested_backup_directory(filename),
        )
        if not dest:
            return
        try:
            folder = export_project_backup(filename, dest)
        except OSError as exc:
            QMessageBox.warning(
                self,
                self._tr("action.export_revision_backup"),
                self._tr("status.revision_backup_failed", error=str(exc)),
            )
            return
        self._remember_backup_directory(dest)
        self._status("status.revision_backup_done", path=str(folder))
        self._offer_open_exported_path(folder)

    def _suggested_backup_directory(self, project_path: str | Path) -> str:
        """Prefer last successful backup folder when it still exists."""
        directory = self.services.preferences.current.last_backup_directory
        if directory:
            folder = Path(directory).expanduser()
            if folder.is_dir():
                return str(folder)
        return str(Path(project_path).expanduser().resolve().parent)

    def _remember_backup_directory(self, path: str | Path) -> None:
        """Persist the destination chosen for a successful revision backup."""
        folder = str(Path(path).expanduser().resolve())
        if not Path(folder).is_dir():
            return
        prefs = self.services.preferences.current
        if prefs.last_backup_directory == folder:
            return
        self.services.preferences.update(
            dataclass_replace(prefs, last_backup_directory=folder)
        )

    def _restore_local_revision(self, revision_path: Path) -> None:
        """Load a ring snapshot into memory while keeping the live .bcproj path."""
        filename = self.services.projects.filename
        if not filename:
            self._status("status.revision_restore_no_file")
            return

        allowed = {path.resolve() for path in list_revisions(filename)}
        try:
            resolved = revision_path.resolve()
        except OSError:
            self._status("status.revision_restore_failed", error="path")
            return
        if resolved not in allowed:
            QMessageBox.warning(
                self,
                self._tr("diff_bcproj.restore_error_title"),
                self._tr("diff_bcproj.restore_not_in_ring"),
            )
            return

        reply = QMessageBox.question(
            self,
            self._tr("diff_bcproj.restore_confirm_title"),
            self._tr(
                "diff_bcproj.restore_confirm",
                name=revision_path.name,
                path=filename,
            ),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        try:
            project = load_project(revision_path)
        except (UnsupportedProjectVersionError, OSError, ValueError) as error:
            QMessageBox.warning(
                self,
                self._tr("diff_bcproj.restore_error_title"),
                str(error),
            )
            self._status("status.revision_restore_failed", error=str(error))
            return

        self.services.projects.open_project(project, filename)
        self.services.projects.mark_modified()
        self._clear_command_history()
        self.services.layout.clear_solutions()

        self._show_workspace()
        self.workspace.reload_project()
        self._reload_explorer()
        self._reload_solution_table()
        self.update_window_title()

        self._status("status.revision_restored", name=revision_path.name)

    def _rename_selection(self) -> None:
        """Rename the Explorador selection (piece, board, or project) via F2."""
        item = self.explorer.currentItem()
        if item is not None:
            parsed = parse_explorer_role(item.data(0, Qt.ItemDataRole.UserRole))
            if parsed is not None:
                kind, object_id = parsed
                if kind == "project":
                    self._rename_project()
                    return
                if kind == "piece":
                    self._rename_piece(object_id)
                    return
                if kind == "board":
                    self._rename_board(object_id)
                    return

        selected = self.workspace.selection.selected()
        if len(selected) == 1:
            self._rename_piece(selected[0])
            return

        self._status("status.nothing_to_rename_selection")

    def _edit_selection(self) -> None:
        """Edit the selected piece or board (Return / Editar…)."""
        item = self.explorer.currentItem()
        if item is not None:
            parsed = parse_explorer_role(item.data(0, Qt.ItemDataRole.UserRole))
            if parsed is not None:
                kind, object_id = parsed
                if kind == "project":
                    self._edit_project_metadata()
                    return
                if kind == "piece":
                    self._edit_piece(object_id)
                    return
                if kind == "board":
                    self._edit_board(object_id)
                    return

        selected = self.workspace.selection.selected()
        if len(selected) == 1:
            self._edit_piece(selected[0])
            return

        focused = self.workspace.focused_board_id()
        if focused is not None:
            self._edit_board(focused)
            return

        self._status("status.nothing_to_edit_selection")

    def _copy_selection_id(self) -> None:
        """Copy the selected piece or board id to the clipboard."""
        item = self.explorer.currentItem()
        if item is not None:
            parsed = parse_explorer_role(item.data(0, Qt.ItemDataRole.UserRole))
            if parsed is not None:
                kind, object_id = parsed
                if kind in {"piece", "board"}:
                    self._copy_text_to_clipboard(object_id)
                    self._status("status.id_copied", id=object_id)
                    return

        selected = self.workspace.selection.selected()
        if len(selected) == 1:
            self._copy_text_to_clipboard(selected[0])
            self._status("status.id_copied", id=selected[0])
            return

        focused = self.workspace.focused_board_id()
        if focused is not None:
            self._copy_text_to_clipboard(focused)
            self._status("status.id_copied", id=focused)
            return

        self._status("status.nothing_to_copy_id")

    def _single_piece_id_for_size(self) -> str | None:
        """One piece from the Explorador, else a single canvas selection."""
        item = self.explorer.currentItem()
        if item is not None:
            parsed = parse_explorer_role(item.data(0, Qt.ItemDataRole.UserRole))
            if parsed is not None and parsed[0] == "piece":
                return parsed[1]
        selected = self.workspace.selection.selected()
        if len(selected) == 1:
            return selected[0]
        return None

    def _sync_copy_piece_size_action(self) -> None:
        action = self._actions.get("copy_piece_size")
        if action is None:
            return
        piece_id = self._single_piece_id_for_size()
        project = self.services.projects.current_project
        enabled = False
        if piece_id is not None and project is not None:
            try:
                project.piece_by_id(piece_id)
            except KeyError:
                enabled = False
            else:
                enabled = True
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_piece_size"))
            if enabled
            else self._tr("status.nothing_to_copy_piece_size")
        )

    def _copy_piece_size(self, piece_id: str | bool | None = None) -> None:
        """Copy one piece's length × width in Preferences units (IDE-0064)."""
        if not isinstance(piece_id, str):
            piece_id = self._single_piece_id_for_size()
        project = self.services.projects.current_project
        if piece_id is None or project is None:
            self._status("status.nothing_to_copy_piece_size")
            return
        try:
            piece = project.piece_by_id(piece_id)
        except KeyError:
            self._status("status.nothing_to_copy_piece_size")
            return
        size = self._format_size(piece.length_mm, piece.width_mm)
        self._copy_text_to_clipboard(size)
        self._status("status.piece_size_copied", size=size)

    def _single_board_id_for_size(self) -> str | None:
        """One board from the Explorador, else the focused canvas board."""
        item = self.explorer.currentItem()
        if item is not None:
            parsed = parse_explorer_role(item.data(0, Qt.ItemDataRole.UserRole))
            if parsed is not None and parsed[0] == "board":
                return parsed[1]
        return self.workspace.focused_board_id()

    def _sync_copy_board_size_action(self) -> None:
        action = self._actions.get("copy_board_size")
        if action is None:
            return
        board_id = self._single_board_id_for_size()
        project = self.services.projects.current_project
        enabled = False
        if board_id is not None and project is not None:
            try:
                project.board_by_id(board_id)
            except KeyError:
                enabled = False
            else:
                enabled = True
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_board_size"))
            if enabled
            else self._tr("status.nothing_to_copy_board_size")
        )

    def _copy_board_size(self, board_id: str | bool | None = None) -> None:
        """Copy one board sheet's length × width in Preferences units (IDE-0068)."""
        if not isinstance(board_id, str):
            board_id = self._single_board_id_for_size()
        project = self.services.projects.current_project
        if board_id is None or project is None:
            self._status("status.nothing_to_copy_board_size")
            return
        try:
            board = project.board_by_id(board_id)
        except KeyError:
            self._status("status.nothing_to_copy_board_size")
            return
        size = self._format_size(board.length_mm, board.width_mm)
        self._copy_text_to_clipboard(size)
        self._status("status.board_size_copied", size=size)

    def _sync_copy_board_thickness_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_board_thickness")
        if action is None:
            return
        enabled = self._board_for_thickness_status() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_board_thickness"))
            if enabled
            else self._tr("status.nothing_to_copy_board_thickness")
        )

    def _copy_board_thickness(self, _checked: bool = False) -> None:
        """Copy the status-bar board thickness in Preferences units (IDE-0075)."""
        del _checked
        board = self._board_for_thickness_status()
        if board is None:
            self._status("status.nothing_to_copy_board_thickness")
            return
        length = self._format_length(board.thickness_mm)
        self._copy_text_to_clipboard(length)
        self._status("status.board_thickness_copied", length=length)

    def _sync_copy_board_utilization_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_board_utilization")
        if action is None:
            return
        enabled = self._focused_board_utilization() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_board_utilization"))
            if enabled
            else self._tr("status.nothing_to_copy_board_utilization")
        )

    def _copy_board_utilization(self, _checked: bool = False) -> None:
        """Copy the status-bar board utilization percentage (IDE-0083)."""
        del _checked
        resolved = self._focused_board_utilization()
        if resolved is None:
            self._status("status.nothing_to_copy_board_utilization")
            return
        _board, ratio = resolved
        value = f"{ratio:.1%}"
        self._copy_text_to_clipboard(value)
        self._status("status.board_utilization_copied", value=value)

    def _sync_copy_board_free_material_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_board_free_material")
        if action is None:
            return
        enabled = self._focused_board_free_material() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_board_free_material"))
            if enabled
            else self._tr("status.nothing_to_copy_board_free_material")
        )

    def _copy_board_free_material(self, _checked: bool = False) -> None:
        """Copy the status-bar free-material percentage (IDE-0085)."""
        del _checked
        value = self._focused_board_free_material()
        if value is None:
            self._status("status.nothing_to_copy_board_free_material")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.board_free_material_copied", value=value)

    def _sync_copy_placed_pieces_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_placed_pieces")
        if action is None:
            return
        action.setEnabled(True)
        action.setStatusTip(with_native_shortcuts(self._tr("tip.copy_placed_pieces")))

    def _copy_placed_pieces(self, _checked: bool = False) -> None:
        """Copy the status-bar placed/total count (IDE-0087)."""
        del _checked
        placed, total = self._placed_piece_counts()
        value = self._tr("status.placed_pieces", placed=placed, total=total)
        self._copy_text_to_clipboard(value)
        self._status("status.placed_pieces_copied", value=value)

    def _sync_copy_omitted_pieces_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_omitted_pieces")
        if action is None:
            return
        enabled = self._omitted_piece_count() > 0
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_omitted_pieces"))
            if enabled
            else self._tr("status.nothing_to_copy_omitted_pieces")
        )

    def _copy_omitted_pieces(self, _checked: bool = False) -> None:
        """Copy the status-bar omitted-piece count (IDE-0088)."""
        del _checked
        count = self._omitted_piece_count()
        if count <= 0:
            self._status("status.nothing_to_copy_omitted_pieces")
            return
        value = str(count)
        self._copy_text_to_clipboard(value)
        self._status("status.omitted_pieces_copied", n=value)

    def _sync_copy_physical_boards_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_physical_boards")
        if action is None:
            return
        enabled = self._physical_board_count() > 0
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_physical_boards"))
            if enabled
            else self._tr("status.nothing_to_copy_physical_boards")
        )

    def _copy_physical_boards(self, _checked: bool = False) -> None:
        """Copy the status-bar physical board count (IDE-0089)."""
        del _checked
        count = self._physical_board_count()
        if count <= 0:
            self._status("status.nothing_to_copy_physical_boards")
            return
        value = str(count)
        self._copy_text_to_clipboard(value)
        self._status("status.physical_boards_copied", n=value)

    def _sync_copy_selection_count_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_selection_count")
        if action is None:
            return
        enabled = bool(self.workspace.selection.selected())
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_selection_count"))
            if enabled
            else self._tr("status.nothing_to_copy_selection_count")
        )

    def _copy_selection_count(self, _checked: bool = False) -> None:
        """Copy the status-bar selection count (IDE-0090)."""
        del _checked
        count = len(self.workspace.selection.selected())
        if count <= 0:
            self._status("status.nothing_to_copy_selection_count")
            return
        value = str(count)
        self._copy_text_to_clipboard(value)
        self._status("status.selection_count_copied", n=value)

    def _zoom_status_text(self, zoom: float | None = None) -> str:
        factor = self.workspace.zoom if zoom is None else zoom
        percent = max(1, int(round(factor * 100)))
        return self._tr("status.zoom", n=percent)

    def _sync_copy_zoom_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_zoom")
        if action is None:
            return
        action.setEnabled(True)
        action.setStatusTip(with_native_shortcuts(self._tr("tip.copy_zoom")))

    def _copy_zoom(self, _checked: bool = False) -> None:
        """Copy the status-bar zoom (IDE-0091)."""
        del _checked
        value = self._zoom_status_text()
        self._copy_text_to_clipboard(value)
        self._status("status.zoom_copied", n=value)

    def _sync_copy_solution_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_index")
        if action is None:
            return
        enabled = self._selected_solution_index_label() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_index"))
            if enabled
            else self._tr("status.nothing_to_copy_solution")
        )

    def _copy_solution_index(self, _checked: bool = False) -> None:
        """Copy the status-bar solution index (IDE-0096)."""
        del _checked
        resolved = self._selected_solution_index_label()
        if resolved is None:
            self._status("status.nothing_to_copy_solution")
            return
        current, total = resolved
        value = f"{current}/{total}"
        self._copy_text_to_clipboard(value)
        self._status("status.solution_copied", n=value)

    def _sync_copy_solution_waste_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_waste")
        if action is None:
            return
        enabled = self._selected_solution_waste_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_waste"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_waste")
        )

    def _copy_solution_waste(self, _checked: bool = False) -> None:
        """Copy the status-bar internal gaps (IDE-0099)."""
        del _checked
        value = self._selected_solution_waste_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_waste")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_waste_copied", n=value)

    def _sync_copy_solution_strategy_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_strategy")
        if action is None:
            return
        enabled = self._selected_solution_strategy_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_strategy"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_strategy")
        )

    def _copy_solution_strategy(self, _checked: bool = False) -> None:
        """Copy the status-bar strategy name (IDE-0104)."""
        del _checked
        name = self._selected_solution_strategy_text()
        if name is None:
            self._status("status.nothing_to_copy_solution_strategy")
            return
        self._copy_text_to_clipboard(name)
        self._status("status.solution_strategy_copied", n=name)

    def _sync_copy_solution_pieces_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_pieces")
        if action is None:
            return
        enabled = self._selected_solution_piece_count() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_pieces"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_pieces")
        )

    def _copy_solution_pieces(self, _checked: bool = False) -> None:
        """Copy the status-bar solution piece count (IDE-0107)."""
        del _checked
        count = self._selected_solution_piece_count()
        if count is None:
            self._status("status.nothing_to_copy_solution_pieces")
            return
        value = str(count)
        self._copy_text_to_clipboard(value)
        self._status("status.solution_pieces_copied", n=value)

    def _sync_copy_solution_omitted_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_omitted")
        if action is None:
            return
        enabled = self._selected_solution_omitted_count() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_omitted"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_omitted")
        )

    def _copy_solution_omitted(self, _checked: bool = False) -> None:
        """Copy the status-bar omitted count (IDE-0110)."""
        del _checked
        count = self._selected_solution_omitted_count()
        if count is None:
            self._status("status.nothing_to_copy_solution_omitted")
            return
        value = str(count)
        self._copy_text_to_clipboard(value)
        self._status("status.solution_omitted_copied", n=value)

    def _sync_copy_solution_panels_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_panels")
        if action is None:
            return
        enabled = self._selected_solution_panel_count() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_panels"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_panels")
        )

    def _copy_solution_panels(self, _checked: bool = False) -> None:
        """Copy the status-bar solution panels count (IDE-0113)."""
        del _checked
        count = self._selected_solution_panel_count()
        if count is None:
            self._status("status.nothing_to_copy_solution_panels")
            return
        value = str(count)
        self._copy_text_to_clipboard(value)
        self._status("status.solution_panels_copied", n=value)

    def _sync_copy_solution_score_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_score")
        if action is None:
            return
        enabled = self._selected_solution_score_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_score"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_score")
        )

    def _copy_solution_score(self, _checked: bool = False) -> None:
        """Copy the status-bar solution score (IDE-0116)."""
        del _checked
        value = self._selected_solution_score_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_score")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_score_copied", value=value)

    def _sync_copy_solution_board_waste_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_board_waste")
        if action is None:
            return
        enabled = self._selected_solution_board_waste_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_board_waste"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_board_waste")
        )

    def _copy_solution_board_waste(self, _checked: bool = False) -> None:
        """Copy the status-bar solution unused board ratio (IDE-0119)."""
        del _checked
        value = self._selected_solution_board_waste_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_board_waste")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_board_waste_copied", value=value)

    def _sync_copy_solution_length_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_length")
        if action is None:
            return
        enabled = self._selected_solution_length_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_length"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_length")
        )

    def _copy_solution_length(self, _checked: bool = False) -> None:
        """Copy the status-bar solution total length (IDE-0122)."""
        del _checked
        length = self._selected_solution_length_text()
        if length is None:
            self._status("status.nothing_to_copy_solution_length")
            return
        self._copy_text_to_clipboard(length)
        self._status("status.solution_length_copied", length=length)

    def _sync_copy_solution_width_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_width")
        if action is None:
            return
        enabled = self._selected_solution_width_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_width"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_width")
        )

    def _copy_solution_width(self, _checked: bool = False) -> None:
        """Copy the status-bar solution total width (IDE-0125)."""
        del _checked
        length = self._selected_solution_width_text()
        if length is None:
            self._status("status.nothing_to_copy_solution_width")
            return
        self._copy_text_to_clipboard(length)
        self._status("status.solution_width_copied", length=length)

    def _sync_copy_solution_used_area_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_used_area")
        if action is None:
            return
        enabled = self._selected_solution_used_area_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_used_area"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_used_area")
        )

    def _copy_solution_used_area(self, _checked: bool = False) -> None:
        """Copy the status-bar solution used area (IDE-0128)."""
        del _checked
        area = self._selected_solution_used_area_text()
        if area is None:
            self._status("status.nothing_to_copy_solution_used_area")
            return
        self._copy_text_to_clipboard(area)
        self._status("status.solution_used_area_copied", area=area)

    def _sync_copy_solution_offcut_area_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_offcut_area")
        if action is None:
            return
        enabled = self._selected_solution_offcut_area_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_offcut_area"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_offcut_area")
        )

    def _copy_solution_offcut_area(self, _checked: bool = False) -> None:
        """Copy the status-bar solution offcut area (IDE-0131)."""
        del _checked
        area = self._selected_solution_offcut_area_text()
        if area is None:
            self._status("status.nothing_to_copy_solution_offcut_area")
            return
        self._copy_text_to_clipboard(area)
        self._status("status.solution_offcut_area_copied", area=area)

    def _sync_copy_solution_bounding_area_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_bounding_area")
        if action is None:
            return
        enabled = self._selected_solution_bounding_area_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_bounding_area"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_bounding_area")
        )

    def _copy_solution_bounding_area(self, _checked: bool = False) -> None:
        """Copy the status-bar solution bounding area (IDE-0134)."""
        del _checked
        area = self._selected_solution_bounding_area_text()
        if area is None:
            self._status("status.nothing_to_copy_solution_bounding_area")
            return
        self._copy_text_to_clipboard(area)
        self._status("status.solution_bounding_area_copied", area=area)

    def _sync_copy_solution_waste_area_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_waste_area")
        if action is None:
            return
        enabled = self._selected_solution_waste_area_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_waste_area"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_waste_area")
        )

    def _copy_solution_waste_area(self, _checked: bool = False) -> None:
        """Copy the status-bar solution internal gap area (IDE-0137)."""
        del _checked
        area = self._selected_solution_waste_area_text()
        if area is None:
            self._status("status.nothing_to_copy_solution_waste_area")
            return
        self._copy_text_to_clipboard(area)
        self._status("status.solution_waste_area_copied", area=area)

    def _sync_copy_solution_board_waste_area_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_board_waste_area")
        if action is None:
            return
        enabled = self._selected_solution_board_waste_area_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_board_waste_area"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_board_waste_area")
        )

    def _copy_solution_board_waste_area(self, _checked: bool = False) -> None:
        """Copy the status-bar solution unused board area (IDE-0140)."""
        del _checked
        area = self._selected_solution_board_waste_area_text()
        if area is None:
            self._status("status.nothing_to_copy_solution_board_waste_area")
            return
        self._copy_text_to_clipboard(area)
        self._status("status.solution_board_waste_area_copied", area=area)

    def _sync_copy_solution_panel_area_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_panel_area")
        if action is None:
            return
        enabled = self._selected_solution_panel_area_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_panel_area"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_panel_area")
        )

    def _copy_solution_panel_area(self, _checked: bool = False) -> None:
        """Copy the status-bar solution consumed panel area (IDE-0143)."""
        del _checked
        area = self._selected_solution_panel_area_text()
        if area is None:
            self._status("status.nothing_to_copy_solution_panel_area")
            return
        self._copy_text_to_clipboard(area)
        self._status("status.solution_panel_area_copied", area=area)

    def _sync_copy_solution_board_utilization_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_board_utilization")
        if action is None:
            return
        enabled = self._selected_solution_board_utilization_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_board_utilization"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_board_utilization")
        )

    def _copy_solution_board_utilization(self, _checked: bool = False) -> None:
        """Copy the status-bar solution board utilization ratio (IDE-0146)."""
        del _checked
        value = self._selected_solution_board_utilization_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_board_utilization")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_board_utilization_copied", value=value)

    def _sync_copy_solution_rotated_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_rotated")
        if action is None:
            return
        enabled = self._selected_solution_rotated_count() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_rotated"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_rotated")
        )

    def _copy_solution_rotated(self, _checked: bool = False) -> None:
        """Copy the status-bar solution rotated piece count (IDE-0149)."""
        del _checked
        count = self._selected_solution_rotated_count()
        if count is None:
            self._status("status.nothing_to_copy_solution_rotated")
            return
        text = str(count)
        self._copy_text_to_clipboard(text)
        self._status("status.solution_rotated_copied", n=text)

    def _sync_copy_solution_unrotated_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_unrotated")
        if action is None:
            return
        enabled = self._selected_solution_unrotated_count() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_unrotated"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_unrotated")
        )

    def _copy_solution_unrotated(self, _checked: bool = False) -> None:
        """Copy the status-bar solution unrotated piece count (IDE-0152)."""
        del _checked
        count = self._selected_solution_unrotated_count()
        if count is None:
            self._status("status.nothing_to_copy_solution_unrotated")
            return
        text = str(count)
        self._copy_text_to_clipboard(text)
        self._status("status.solution_unrotated_copied", n=text)

    def _sync_copy_solution_rotated_ratio_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_rotated_ratio")
        if action is None:
            return
        enabled = self._selected_solution_rotated_ratio_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_rotated_ratio"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_rotated_ratio")
        )

    def _copy_solution_rotated_ratio(self, _checked: bool = False) -> None:
        """Copy the status-bar solution rotated piece percentage (IDE-0155)."""
        del _checked
        value = self._selected_solution_rotated_ratio_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_rotated_ratio")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_rotated_ratio_copied", value=value)

    def _sync_copy_solution_unrotated_ratio_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_unrotated_ratio")
        if action is None:
            return
        enabled = self._selected_solution_unrotated_ratio_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_unrotated_ratio"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_unrotated_ratio")
        )

    def _copy_solution_unrotated_ratio(self, _checked: bool = False) -> None:
        """Copy the status-bar solution unrotated piece percentage (IDE-0158)."""
        del _checked
        value = self._selected_solution_unrotated_ratio_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_unrotated_ratio")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_unrotated_ratio_copied", value=value)

    def _sync_copy_solution_bounding_utilization_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_bounding_utilization")
        if action is None:
            return
        enabled = self._selected_solution_bounding_utilization_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_bounding_utilization"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_bounding_utilization")
        )

    def _copy_solution_bounding_utilization(self, _checked: bool = False) -> None:
        """Copy the status-bar solution bounding utilization (IDE-0161)."""
        del _checked
        value = self._selected_solution_bounding_utilization_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_bounding_utilization")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_bounding_utilization_copied", value=value)

    def _sync_copy_solution_offcut_ratio_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_offcut_ratio")
        if action is None:
            return
        enabled = self._selected_solution_offcut_ratio_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_offcut_ratio"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_offcut_ratio")
        )

    def _copy_solution_offcut_ratio(self, _checked: bool = False) -> None:
        """Copy the status-bar solution offcut percentage (IDE-0164)."""
        del _checked
        value = self._selected_solution_offcut_ratio_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_offcut_ratio")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_offcut_ratio_copied", value=value)

    def _sync_copy_solution_waste_score_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_waste_score")
        if action is None:
            return
        enabled = self._selected_solution_waste_score_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_waste_score"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_waste_score")
        )

    def _copy_solution_waste_score(self, _checked: bool = False) -> None:
        """Copy the status-bar solution waste score (IDE-0167)."""
        del _checked
        value = self._selected_solution_waste_score_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_waste_score")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_waste_score_copied", value=value)

    def _sync_copy_solution_material_usage_score_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_material_usage_score")
        if action is None:
            return
        enabled = self._selected_solution_material_usage_score_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_material_usage_score"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_material_usage_score")
        )

    def _copy_solution_material_usage_score(self, _checked: bool = False) -> None:
        """Copy the status-bar solution material usage score (IDE-0170)."""
        del _checked
        value = self._selected_solution_material_usage_score_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_material_usage_score")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_material_usage_score_copied", value=value)

    def _sync_copy_solution_cuts_score_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_cuts_score")
        if action is None:
            return
        enabled = self._selected_solution_cuts_score_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_cuts_score"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_cuts_score")
        )

    def _copy_solution_cuts_score(self, _checked: bool = False) -> None:
        """Copy the status-bar solution cuts score (IDE-0173)."""
        del _checked
        value = self._selected_solution_cuts_score_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_cuts_score")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_cuts_score_copied", value=value)

    def _sync_copy_solution_regularity_score_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_regularity_score")
        if action is None:
            return
        enabled = self._selected_solution_regularity_score_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_regularity_score"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_regularity_score")
        )

    def _copy_solution_regularity_score(self, _checked: bool = False) -> None:
        """Copy the status-bar solution regularity score (IDE-0176)."""
        del _checked
        value = self._selected_solution_regularity_score_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_regularity_score")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_regularity_score_copied", value=value)

    def _sync_copy_solution_grain_score_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_grain_score")
        if action is None:
            return
        enabled = self._selected_solution_grain_score_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_grain_score"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_grain_score")
        )

    def _copy_solution_grain_score(self, _checked: bool = False) -> None:
        """Copy the status-bar solution grain score (IDE-0179)."""
        del _checked
        value = self._selected_solution_grain_score_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_grain_score")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_grain_score_copied", value=value)

    def _sync_copy_solution_complete_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_complete")
        if action is None:
            return
        enabled = self._selected_solution_complete_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_complete"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_complete")
        )

    def _copy_solution_complete(self, _checked: bool = False) -> None:
        """Copy the status-bar solution completeness (IDE-0182)."""
        del _checked
        value = self._selected_solution_complete_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_complete")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_complete_copied", value=value)

    def _sync_copy_solution_largest_offcut_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_largest_offcut")
        if action is None:
            return
        enabled = self._selected_solution_largest_offcut_area_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_largest_offcut"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_largest_offcut")
        )

    def _copy_solution_largest_offcut(self, _checked: bool = False) -> None:
        """Copy the status-bar largest offcut area (IDE-0185)."""
        del _checked
        area = self._selected_solution_largest_offcut_area_text()
        if area is None:
            self._status("status.nothing_to_copy_solution_largest_offcut")
            return
        self._copy_text_to_clipboard(area)
        self._status("status.solution_largest_offcut_copied", area=area)

    def _sync_copy_solution_smallest_offcut_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_smallest_offcut")
        if action is None:
            return
        enabled = self._selected_solution_smallest_offcut_area_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_smallest_offcut"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_smallest_offcut")
        )

    def _copy_solution_smallest_offcut(self, _checked: bool = False) -> None:
        """Copy the status-bar smallest offcut area (IDE-0188)."""
        del _checked
        area = self._selected_solution_smallest_offcut_area_text()
        if area is None:
            self._status("status.nothing_to_copy_solution_smallest_offcut")
            return
        self._copy_text_to_clipboard(area)
        self._status("status.solution_smallest_offcut_copied", area=area)

    def _sync_copy_solution_largest_offcut_size_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_largest_offcut_size")
        if action is None:
            return
        enabled = self._selected_solution_largest_offcut_size_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_largest_offcut_size"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_largest_offcut_size")
        )

    def _copy_solution_largest_offcut_size(self, _checked: bool = False) -> None:
        """Copy the status-bar largest offcut size (IDE-0191)."""
        del _checked
        size = self._selected_solution_largest_offcut_size_text()
        if size is None:
            self._status("status.nothing_to_copy_solution_largest_offcut_size")
            return
        self._copy_text_to_clipboard(size)
        self._status("status.solution_largest_offcut_size_copied", size=size)

    def _sync_copy_solution_smallest_offcut_size_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_smallest_offcut_size")
        if action is None:
            return
        enabled = self._selected_solution_smallest_offcut_size_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_smallest_offcut_size"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_smallest_offcut_size")
        )

    def _copy_solution_smallest_offcut_size(self, _checked: bool = False) -> None:
        """Copy the status-bar smallest offcut size (IDE-0194)."""
        del _checked
        size = self._selected_solution_smallest_offcut_size_text()
        if size is None:
            self._status("status.nothing_to_copy_solution_smallest_offcut_size")
            return
        self._copy_text_to_clipboard(size)
        self._status("status.solution_smallest_offcut_size_copied", size=size)

    def _sync_copy_solution_mean_offcut_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_mean_offcut")
        if action is None:
            return
        enabled = self._selected_solution_mean_offcut_area_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_mean_offcut"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_mean_offcut")
        )

    def _copy_solution_mean_offcut(self, _checked: bool = False) -> None:
        """Copy the status-bar mean offcut area (IDE-0197)."""
        del _checked
        area = self._selected_solution_mean_offcut_area_text()
        if area is None:
            self._status("status.nothing_to_copy_solution_mean_offcut")
            return
        self._copy_text_to_clipboard(area)
        self._status("status.solution_mean_offcut_copied", area=area)

    def _sync_copy_solution_median_offcut_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_median_offcut")
        if action is None:
            return
        enabled = self._selected_solution_median_offcut_area_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_median_offcut"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_median_offcut")
        )

    def _copy_solution_median_offcut(self, _checked: bool = False) -> None:
        """Copy the status-bar median offcut area (IDE-0200)."""
        del _checked
        area = self._selected_solution_median_offcut_area_text()
        if area is None:
            self._status("status.nothing_to_copy_solution_median_offcut")
            return
        self._copy_text_to_clipboard(area)
        self._status("status.solution_median_offcut_copied", area=area)

    def _sync_copy_solution_median_offcut_size_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_median_offcut_size")
        if action is None:
            return
        enabled = self._selected_solution_median_offcut_size_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_median_offcut_size"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_median_offcut_size")
        )

    def _copy_solution_median_offcut_size(self, _checked: bool = False) -> None:
        """Copy the status-bar median-area offcut size (IDE-0203)."""
        del _checked
        size = self._selected_solution_median_offcut_size_text()
        if size is None:
            self._status("status.nothing_to_copy_solution_median_offcut_size")
            return
        self._copy_text_to_clipboard(size)
        self._status("status.solution_median_offcut_size_copied", size=size)

    def _sync_copy_solution_mean_offcut_size_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_mean_offcut_size")
        if action is None:
            return
        enabled = self._selected_solution_mean_offcut_size_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_mean_offcut_size"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_mean_offcut_size")
        )

    def _copy_solution_mean_offcut_size(self, _checked: bool = False) -> None:
        """Copy the status-bar mean-area offcut size (IDE-0206)."""
        del _checked
        size = self._selected_solution_mean_offcut_size_text()
        if size is None:
            self._status("status.nothing_to_copy_solution_mean_offcut_size")
            return
        self._copy_text_to_clipboard(size)
        self._status("status.solution_mean_offcut_size_copied", size=size)

    def _sync_copy_solution_offcut_area_span_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_offcut_area_span")
        if action is None:
            return
        enabled = self._selected_solution_offcut_area_span_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_offcut_area_span"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_offcut_area_span")
        )

    def _copy_solution_offcut_area_span(self, _checked: bool = False) -> None:
        """Copy the status-bar offcut area span (IDE-0209)."""
        del _checked
        area = self._selected_solution_offcut_area_span_text()
        if area is None:
            self._status("status.nothing_to_copy_solution_offcut_area_span")
            return
        self._copy_text_to_clipboard(area)
        self._status("status.solution_offcut_area_span_copied", area=area)

    def _sync_copy_solution_largest_offcut_share_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_largest_offcut_share")
        if action is None:
            return
        enabled = self._selected_solution_largest_offcut_share_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_largest_offcut_share"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_largest_offcut_share")
        )

    def _copy_solution_largest_offcut_share(self, _checked: bool = False) -> None:
        """Copy the status-bar largest offcut share (IDE-0212)."""
        del _checked
        value = self._selected_solution_largest_offcut_share_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_largest_offcut_share")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_largest_offcut_share_copied", value=value)

    def _sync_copy_solution_smallest_offcut_share_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_smallest_offcut_share")
        if action is None:
            return
        enabled = self._selected_solution_smallest_offcut_share_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_smallest_offcut_share"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_smallest_offcut_share")
        )

    def _copy_solution_smallest_offcut_share(self, _checked: bool = False) -> None:
        """Copy the status-bar smallest offcut share (IDE-0215)."""
        del _checked
        value = self._selected_solution_smallest_offcut_share_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_smallest_offcut_share")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_smallest_offcut_share_copied", value=value)

    def _sync_copy_solution_largest_offcut_aspect_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_largest_offcut_aspect")
        if action is None:
            return
        enabled = self._selected_solution_largest_offcut_aspect_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_largest_offcut_aspect"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_largest_offcut_aspect")
        )

    def _copy_solution_largest_offcut_aspect(self, _checked: bool = False) -> None:
        """Copy the status-bar largest offcut aspect ratio (IDE-0218)."""
        del _checked
        value = self._selected_solution_largest_offcut_aspect_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_largest_offcut_aspect")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_largest_offcut_aspect_copied", value=value)

    def _sync_copy_solution_smallest_offcut_aspect_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_smallest_offcut_aspect")
        if action is None:
            return
        enabled = self._selected_solution_smallest_offcut_aspect_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_smallest_offcut_aspect"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_smallest_offcut_aspect")
        )

    def _copy_solution_smallest_offcut_aspect(self, _checked: bool = False) -> None:
        """Copy the status-bar smallest offcut aspect ratio (IDE-0221)."""
        del _checked
        value = self._selected_solution_smallest_offcut_aspect_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_smallest_offcut_aspect")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_smallest_offcut_aspect_copied", value=value)

    def _sync_copy_solution_median_offcut_aspect_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_median_offcut_aspect")
        if action is None:
            return
        enabled = self._selected_solution_median_offcut_aspect_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_median_offcut_aspect"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_median_offcut_aspect")
        )

    def _copy_solution_median_offcut_aspect(self, _checked: bool = False) -> None:
        """Copy the status-bar median-area offcut aspect ratio (IDE-0224)."""
        del _checked
        value = self._selected_solution_median_offcut_aspect_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_median_offcut_aspect")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_median_offcut_aspect_copied", value=value)

    def _sync_copy_solution_mean_offcut_aspect_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_mean_offcut_aspect")
        if action is None:
            return
        enabled = self._selected_solution_mean_offcut_aspect_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_mean_offcut_aspect"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_mean_offcut_aspect")
        )

    def _copy_solution_mean_offcut_aspect(self, _checked: bool = False) -> None:
        """Copy the status-bar mean-area offcut aspect ratio (IDE-0227)."""
        del _checked
        value = self._selected_solution_mean_offcut_aspect_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_mean_offcut_aspect")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_mean_offcut_aspect_copied", value=value)

    def _sync_copy_solution_offcut_aspect_span_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_offcut_aspect_span")
        if action is None:
            return
        enabled = self._selected_solution_offcut_aspect_span_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_offcut_aspect_span"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_offcut_aspect_span")
        )

    def _copy_solution_offcut_aspect_span(self, _checked: bool = False) -> None:
        """Copy the status-bar offcut aspect-ratio span (IDE-0230)."""
        del _checked
        value = self._selected_solution_offcut_aspect_span_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_offcut_aspect_span")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_offcut_aspect_span_copied", value=value)

    def _sync_copy_solution_offcut_aspect_average_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_offcut_aspect_average")
        if action is None:
            return
        enabled = self._selected_solution_offcut_aspect_average_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_offcut_aspect_average"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_offcut_aspect_average")
        )

    def _copy_solution_offcut_aspect_average(self, _checked: bool = False) -> None:
        """Copy the status-bar mean offcut aspect ratio (IDE-0233)."""
        del _checked
        value = self._selected_solution_offcut_aspect_average_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_offcut_aspect_average")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_offcut_aspect_average_copied", value=value)

    def _sync_copy_solution_offcut_aspect_median_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_offcut_aspect_median")
        if action is None:
            return
        enabled = self._selected_solution_offcut_aspect_median_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_offcut_aspect_median"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_offcut_aspect_median")
        )

    def _copy_solution_offcut_aspect_median(self, _checked: bool = False) -> None:
        """Copy the status-bar median offcut aspect ratio (IDE-0236)."""
        del _checked
        value = self._selected_solution_offcut_aspect_median_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_offcut_aspect_median")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_offcut_aspect_median_copied", value=value)

    def _sync_copy_solution_offcut_aspect_stddev_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_offcut_aspect_stddev")
        if action is None:
            return
        enabled = self._selected_solution_offcut_aspect_stddev_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_offcut_aspect_stddev"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_offcut_aspect_stddev")
        )

    def _copy_solution_offcut_aspect_stddev(self, _checked: bool = False) -> None:
        """Copy the status-bar offcut aspect-ratio stddev (IDE-0239)."""
        del _checked
        value = self._selected_solution_offcut_aspect_stddev_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_offcut_aspect_stddev")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_offcut_aspect_stddev_copied", value=value)

    def _sync_copy_solution_offcut_aspect_geomean_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_offcut_aspect_geomean")
        if action is None:
            return
        enabled = self._selected_solution_offcut_aspect_geomean_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_solution_offcut_aspect_geomean"))
            if enabled
            else self._tr("status.nothing_to_copy_solution_offcut_aspect_geomean")
        )

    def _copy_solution_offcut_aspect_geomean(self, _checked: bool = False) -> None:
        """Copy the status-bar offcut aspect-ratio geometric mean (IDE-0242)."""
        del _checked
        value = self._selected_solution_offcut_aspect_geomean_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_offcut_aspect_geomean")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_offcut_aspect_geomean_copied", value=value)

    def _sync_copy_solution_offcut_aspect_max_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_solution_offcut_aspect_max")
        if action is None:
            return
        enabled = self._selected_solution_offcut_aspect_max_text() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            self._tr("tip.copy_solution_offcut_aspect_max")
            if enabled
            else self._tr("status.nothing_to_copy_solution_offcut_aspect_max")
        )

    def _copy_solution_offcut_aspect_max(self, _checked: bool = False) -> None:
        """Copy the status-bar maximum offcut aspect ratio (IDE-0245)."""
        del _checked
        value = self._selected_solution_offcut_aspect_max_text()
        if value is None:
            self._status("status.nothing_to_copy_solution_offcut_aspect_max")
            return
        self._copy_text_to_clipboard(value)
        self._status("status.solution_offcut_aspect_max_copied", value=value)

    def _sync_copy_offcuts_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_offcuts")
        if action is None:
            return
        enabled = self._selected_solution_offcut_count() > 0
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_offcuts"))
            if enabled
            else self._tr("status.nothing_to_copy_offcuts")
        )

    def _copy_offcuts(self, _checked: bool = False) -> None:
        """Copy the status-bar offcut count (IDE-0093)."""
        del _checked
        count = self._selected_solution_offcut_count()
        if count <= 0:
            self._status("status.nothing_to_copy_offcuts")
            return
        value = str(count)
        self._copy_text_to_clipboard(value)
        self._status("status.offcuts_copied", n=value)

    def _sync_copy_board_material_action(self) -> None:
        actions = getattr(self, "_actions", None)
        if not actions:
            return
        action = actions.get("copy_board_material")
        if action is None:
            return
        enabled = self._status_board_material() is not None
        action.setEnabled(enabled)
        action.setStatusTip(
            with_native_shortcuts(self._tr("tip.copy_board_material"))
            if enabled
            else self._tr("status.nothing_to_copy_board_material")
        )

    def _copy_board_material(self, _checked: bool = False) -> None:
        """Copy the status-bar board material (IDE-0077)."""
        del _checked
        material = self._status_board_material()
        if material is None:
            self._status("status.nothing_to_copy_board_material")
            return
        self._copy_text_to_clipboard(material)
        self._status("status.board_material_copied", material=material)

    def _sync_copy_inspector_action(self) -> None:
        action = self._actions.get("copy_inspector")
        if action is None:
            return
        has_text = bool(self.inspector.toPlainText().strip())
        action.setEnabled(has_text)
        tip = with_native_shortcuts(self._tr("tip.copy_inspector"))
        action.setStatusTip(
            tip
            if has_text
            else f"{tip} — {self._tr('status.nothing_to_copy_inspector')}"
        )

    def _copy_inspector(self) -> None:
        """Copy the visible Inspector text (IDE-0057)."""
        text = self.inspector.toPlainText()
        if not text.strip():
            self._status("status.nothing_to_copy_inspector")
            return
        self._copy_text_to_clipboard(text)
        self._status("status.inspector_copied")

    def _rename_project(self) -> None:
        project = self.services.projects.current_project
        if project is None:
            self._status("status.nothing_to_rename")
            return

        name, ok = QInputDialog.getText(
            self,
            self._tr("dialog.rename_project_title"),
            self._tr("form.project_name"),
            text=project.name,
        )
        if not ok:
            return
        cleaned = name.strip()
        if not cleaned:
            QMessageBox.warning(
                self,
                self._tr("dialog.rename_project_title"),
                self._tr("dialog.project_name_required"),
            )
            return
        if cleaned == project.name:
            self._status("status.rename_unchanged")
            return

        command = RenameProjectCommand(self.services, project.name, cleaned)
        self.services.commands.execute(command)
        self._mark_project_modified(affects_layout=False, reason="project_renamed")
        self._reload_explorer()
        self.update_window_title()
        self.update_undo_redo()
        self._status("status.project_renamed", name=cleaned)

    def _edit_project_metadata(self) -> None:
        project = self.services.projects.current_project
        if project is None:
            self._status("status.nothing_to_edit_metadata")
            return

        dialog = ProjectMetadataDialog(
            self,
            client=project.client,
            reference=project.reference,
            notes=project.notes,
            language=self._ui_language(),
        )
        if dialog.exec() != dialog.DialogCode.Accepted:
            return
        data = dialog.metadata()
        if (
            data["client"] == project.client
            and data["reference"] == project.reference
            and data["notes"] == project.notes
        ):
            self._status("status.project_metadata_unchanged")
            return

        command = EditProjectMetadataCommand(
            self.services,
            old_client=project.client,
            old_reference=project.reference,
            old_notes=project.notes,
            new_client=data["client"],
            new_reference=data["reference"],
            new_notes=data["notes"],
        )
        self.services.commands.execute(command)
        self._mark_project_modified(affects_layout=False, reason="project_metadata")
        self._show_project_inspector()
        self.update_window_title()
        self.update_undo_redo()
        self._status("status.project_metadata_saved")

    def _copy_project_kerf(self, _checked: bool = False) -> None:
        """Copy the project saw kerf in Preferences units (IDE-0072)."""
        del _checked
        project = self.services.projects.current_project
        if project is None:
            self._status("status.nothing_to_copy_kerf")
            return
        length = self._format_length(project.kerf_mm)
        self._copy_text_to_clipboard(length)
        self._status("status.kerf_copied", length=length)

    def _edit_project_kerf(self) -> None:
        project = self.services.projects.current_project
        if project is None:
            self._status("status.nothing_to_edit_kerf")
            return

        dialog = ProjectKerfDialog(
            self,
            kerf_mm=project.kerf_mm,
            language=self._ui_language(),
        )
        if dialog.exec() != dialog.DialogCode.Accepted:
            return
        new_kerf = dialog.value()
        if new_kerf == project.kerf_mm:
            self._status("status.project_kerf_unchanged")
            return

        selected_ids = self.workspace.selection.selected()
        command = EditProjectKerfCommand(self.services, project.kerf_mm, new_kerf)
        self.services.commands.execute(command)
        self._mark_project_modified(reason="project_kerf")
        self._refresh_project_views(fit=False)
        if selected_ids:
            self.workspace.select_pieces(selected_ids)
        self.update_undo_redo()
        self._status("status.project_kerf_saved")

    def _rename_piece(self, piece_id: str) -> None:
        project = self.services.projects.current_project
        if project is None:
            return
        try:
            piece = project.piece_by_id(piece_id)
        except KeyError:
            return

        name, ok = QInputDialog.getText(
            self,
            self._tr("dialog.rename_piece_title"),
            self._tr("form.id"),
            text=piece.piece_id,
        )
        if not ok:
            return
        new_piece_id = name.strip()
        if not new_piece_id:
            self._status("status.piece_id_empty")
            return
        if new_piece_id == piece_id:
            self._status("status.rename_unchanged")
            return
        if id_taken(
            new_piece_id,
            (existing.piece_id for existing in project.pieces),
            excluding=piece_id,
        ):
            self._status("status.piece_id_exists", id=new_piece_id)
            return

        updated = StudioPiece(
            piece_id=new_piece_id,
            length_mm=piece.length_mm,
            width_mm=piece.width_mm,
            material=piece.material,
            thickness_mm=piece.thickness_mm,
            grain=piece.grain,
        )
        command = EditPieceCommand(self.services, piece, updated)
        self.services.commands.execute(command)

        self._mark_project_modified(reason="piece_renamed")
        self.workspace.reload_project()
        self._reload_explorer()
        self._reload_solution_table()
        self.services.selection.select_one(new_piece_id)
        self.workspace.select_piece(new_piece_id)
        self.refresh_inspector_for_piece(new_piece_id)
        self.update_window_title()
        self.update_undo_redo()
        self._status("status.piece_renamed", id=new_piece_id)

    def _rename_board(self, board_id: str) -> None:
        project = self.services.projects.current_project
        if project is None:
            return
        board = next(
            (
                candidate
                for candidate in project.boards
                if candidate.board_id == board_id
            ),
            None,
        )
        if board is None:
            return

        name, ok = QInputDialog.getText(
            self,
            self._tr("dialog.rename_board_title"),
            self._tr("form.id"),
            text=board.board_id,
        )
        if not ok:
            return
        new_board_id = name.strip()
        if not new_board_id:
            self._status("status.board_id_empty")
            return
        if new_board_id == board_id:
            self._status("status.rename_unchanged")
            return
        if id_taken(
            new_board_id,
            (existing.board_id for existing in project.boards),
            excluding=board_id,
        ):
            self._status("status.board_id_exists", id=new_board_id)
            return

        updated = dataclass_replace(board, board_id=new_board_id)
        command = EditBoardCommand(self.services, board, updated)
        self.services.commands.execute(command)

        self._mark_project_modified(reason="board_renamed")
        self.workspace.reload_project()
        self._reload_explorer()
        self._reload_solution_table()
        self.select_explorer_board(new_board_id)
        self.update_window_title()
        self.update_undo_redo()
        self._status("status.board_renamed", id=new_board_id)

    def _delete_board(self, board_id: str) -> None:
        project = self.services.projects.current_project
        if project is None:
            return
        if not any(board.board_id == board_id for board in project.boards):
            return

        placed = sum(
            1 for placement in project.placements if placement.board_id == board_id
        )
        if placed:
            answer = QMessageBox.question(
                self,
                self._tr("dialog.delete_board_title"),
                self._tr(
                    "dialog.delete_board_confirm_placements",
                    id=board_id,
                    n=placed,
                ),
            )
        else:
            answer = QMessageBox.question(
                self,
                self._tr("dialog.delete_board_title"),
                self._tr("dialog.delete_board_confirm", id=board_id),
            )
        if answer != QMessageBox.StandardButton.Yes:
            return

        command = DeleteBoardCommand(self.services, board_id)
        self.services.commands.execute(command)

        self.services.layout.clear_solutions()
        self.workspace.reload_project()
        self._reload_explorer()
        self._reload_solution_table()
        self.clear_inspector()
        self._mark_project_modified(reason="board_deleted")
        self._refresh_solutions_outdated_banner()
        self.update_window_title()
        self.update_undo_redo()
        self._status("status.board_deleted", id=board_id)

    def _on_explorer_item_activated(self, item, _column):
        """Double-click or Enter/Return on an Explorador row."""
        data = item.data(0, Qt.ItemDataRole.UserRole)
        parsed = parse_explorer_role(data)
        if parsed is None:
            return
        kind, object_id = parsed

        if kind == "board":
            self._edit_board(object_id)
            return

        if kind == "piece":
            project = self.services.projects.current_project
            if (
                project is not None
                and project.placement_by_piece_id(object_id) is None
                and self.workspace.placement_target_board_id() is not None
            ):
                self._place_piece_on_focused_board(object_id)
                return
            self._edit_piece(object_id)
            return

        if kind == "solution":
            try:
                index = int(object_id)
            except ValueError:
                return
            self._select_layout_solution(index)

    def _place_piece_on_focused_board(self, piece_id: str) -> None:
        """Place an unplaced piece on the Explorador-focused board panel."""
        project = self.services.projects.current_project
        if project is None:
            self._status("status.nothing_to_edit_selection")
            return

        if project.placement_by_piece_id(piece_id) is not None:
            self._status("status.piece_already_placed", id=piece_id)
            return

        board_id = self.workspace.placement_target_board_id()
        if board_id is None:
            self._status("status.place_needs_board_focus")
            return

        try:
            piece = project.piece_by_id(piece_id)
        except KeyError:
            self._status("status.place_piece_missing", id=piece_id)
            return

        board = next((b for b in project.boards if b.board_id == board_id), None)
        if board is None:
            self._status("status.place_board_missing", id=board_id)
            return

        reason = incompatibility_reason(piece, board)
        if reason is not None:
            self._status(
                f"status.place_incompatible_{reason}",
                piece=piece_id,
                board=board_id,
                piece_thickness=self._format_length(piece.thickness_mm),
                board_thickness=self._format_length(board.thickness_mm),
                piece_material=piece.material,
                board_material=board.material,
            )
            return

        stock_panel_index = next(
            (
                index
                for index, candidate in enumerate(project.boards)
                if candidate.board_id == board_id
            ),
            None,
        )
        if stock_panel_index is None:
            self._status("status.place_board_missing", id=board_id)
            return

        x_mm, y_mm, fits = self._find_free_piece_position_on_panel(
            board,
            piece.length_mm,
            piece.width_mm,
            board_id=board_id,
            board_instance=0,
            stock_panel_index=stock_panel_index,
        )
        if not fits:
            self._status(
                "status.place_no_space",
                piece=piece_id,
                board=board_id,
            )
            return

        placement = StudioPlacement(
            piece_id=piece_id,
            x_mm=x_mm,
            y_mm=y_mm,
            rotated=False,
            rotation=0,
            board_id=board_id,
            board_instance=0,
            stock_panel_index=stock_panel_index,
        )
        self.services.commands.execute(PlacePieceCommand(self.services, placement))
        self.workspace.reload_project()
        self._reload_explorer()
        self.workspace.focus_board(board_id)
        self.workspace.select_piece(piece_id)
        self.refresh_inspector_for_piece(piece_id)
        self._mark_project_modified(reason="piece_placed")
        self.update_window_title()
        self.update_undo_redo()
        self._status("status.piece_placed", piece=piece_id, board=board_id)

    def _find_free_piece_position_on_panel(
        self,
        board: StudioBoard,
        length_mm: float,
        width_mm: float,
        *,
        board_id: str,
        board_instance: int,
        stock_panel_index: int,
        extra_placements: list[StudioPlacement] | None = None,
        piece_lookup: dict[str, StudioPiece] | None = None,
    ) -> tuple[float, float, bool]:
        """Return ``(x, y, fits)`` for a free slot on one physical panel."""
        project = self.services.projects.current_project
        if project is None:
            return 0.0, 0.0, False

        margin = 20.0
        if (
            length_mm + 2 * margin > board.length_mm
            or width_mm + 2 * margin > board.width_mm
        ):
            # Try without margins if piece is large but still fits the panel.
            if length_mm > board.length_mm or width_mm > board.width_mm:
                return 0.0, 0.0, False
            margin = 0.0

        known_pieces = piece_lookup or {}

        def _piece_for(piece_id: str) -> StudioPiece | None:
            piece = known_pieces.get(piece_id)
            if piece is not None:
                return piece
            try:
                return project.piece_by_id(piece_id)
            except KeyError:
                return None

        occupied: list[tuple[float, float, float, float]] = []
        for placement in (*project.placements, *(extra_placements or ())):
            same_panel = (
                placement.board_id == board_id
                and placement.board_instance == board_instance
                and placement.stock_panel_index == stock_panel_index
            )
            if not same_panel:
                continue
            other = _piece_for(placement.piece_id)
            if other is None:
                continue
            placed_w = (
                other.width_mm if placement.rotation in (90, 270) else other.length_mm
            )
            placed_h = (
                other.length_mm if placement.rotation in (90, 270) else other.width_mm
            )
            occupied.append((placement.x_mm, placement.y_mm, placed_w, placed_h))

        def _overlaps(x: float, y: float) -> bool:
            for ox, oy, ow, oh in occupied:
                if not (
                    x + length_mm <= ox
                    or ox + ow <= x
                    or y + width_mm <= oy
                    or oy + oh <= y
                ):
                    return True
            return False

        step = max(10.0, margin)
        y = margin
        while y + width_mm <= board.width_mm - margin + 1e-6:
            x = margin
            while x + length_mm <= board.length_mm - margin + 1e-6:
                if not _overlaps(x, y):
                    return x, y, True
                x += step
            y += step

        # Last chance: origin if empty and fits.
        if not occupied and length_mm <= board.length_mm and width_mm <= board.width_mm:
            return 0.0, 0.0, True
        return 0.0, 0.0, False

    def _find_free_piece_position(
        self,
        length_mm: float,
        width_mm: float,
        *,
        extra_placements: list[StudioPlacement] | None = None,
        piece_lookup: dict[str, StudioPiece] | None = None,
    ) -> tuple[float, float]:
        project = self.services.projects.current_project

        if project is None or not project.boards:
            return 0.0, 0.0

        board = project.boards[0]
        x, y, _fits = self._find_free_piece_position_on_panel(
            board,
            length_mm,
            width_mm,
            board_id=board.board_id,
            board_instance=0,
            stock_panel_index=0,
            extra_placements=extra_placements,
            piece_lookup=piece_lookup,
        )
        return x, y

    def _refresh_explorer_solution_markers(self) -> None:
        """Update ✓ markers without rebuilding the tree.

        A full ``_reload_explorer`` mid double-click deletes the
        ``QTreeWidgetItem`` and drops ``itemDoubleClicked``/``itemActivated``.
        """
        selected = self.services.layout.selected_solution_index
        for index, solution in enumerate(self.services.layout.solutions):
            item = self._find_explorer_item_by_role(f"solution:{index}")
            if item is None:
                continue
            prefix = "✓ " if index == selected else ""
            item.setText(
                0,
                f"{prefix}"
                + self._tr(
                    "explorer.solution",
                    n=index + 1,
                    pieces=len(solution.placements),
                    waste=f"{solution.waste_ratio:.1%}",
                ),
            )
        selected_item = self._find_explorer_item_by_role(f"solution:{selected}")
        if selected_item is None:
            return
        self._select_explorer_solution(selected)

    def _select_explorer_solution(self, index: int) -> bool:
        """Highlight ``solution:{index}`` without changing the layout index."""
        item = self._find_explorer_item_by_role(f"solution:{index}")
        if item is None:
            return False
        blocked = self.explorer.blockSignals(True)
        try:
            self.explorer.setCurrentItem(item)
            self.explorer.scrollToItem(item)
        finally:
            self.explorer.blockSignals(blocked)
        return True

    def _select_layout_solution(self, index: int) -> None:
        solution = self.services.layout.select_solution(index)

        if solution is None:
            return

        self.workspace.preview_solution(solution)
        self._show_layout_solution(solution)
        self._refresh_explorer_solution_markers()
        self._reload_solution_table()

        selected_index = self.services.layout.selected_solution_index + 1
        total = len(self.services.layout.solutions)

        self._status(
            "status.previewing_solution",
            5000,
            current=selected_index,
            total=total,
        )
        self._emit(events.SOLUTION_SELECTED, index=selected_index, total=total)

    def _edit_board(self, board_id: str) -> None:
        project = self.services.projects.current_project
        if project is None:
            return

        board = next(board for board in project.boards if board.board_id == board_id)

        dialog = NewBoardDialog(
            self,
            board_id=board.board_id,
            length_mm=int(board.length_mm),
            width_mm=int(board.width_mm),
            thickness_mm=int(board.thickness_mm),
            quantity=board.quantity,
            material=board.material,
            title=self._tr("dialog.edit_board"),
            units=self._display_units(),
            language=self._ui_language(),
            catalog=self.services.material_catalog.catalog,
        )

        if dialog.exec() != dialog.DialogCode.Accepted:
            return

        data = dialog.board_data()
        new_board_id = data["board_id"]

        if new_board_id != board_id and any(
            existing.board_id == new_board_id for existing in project.boards
        ):
            self._status("status.board_id_exists", id=new_board_id)
            return

        updated_board = dataclass_replace(
            board,
            board_id=new_board_id,
            length_mm=data["length_mm"],
            width_mm=data["width_mm"],
            material=data["material"],
            thickness_mm=data["thickness_mm"],
            quantity=data["quantity"],
        )
        if updated_board == board:
            self._status("status.edit_unchanged")
            return

        command = EditBoardCommand(self.services, board, updated_board)
        self.services.commands.execute(command)
        self._remember_catalog_entry(
            data["material"],
            data["thickness_mm"],
            length_mm=data["length_mm"],
            width_mm=data["width_mm"],
        )

        self._mark_project_modified(reason="board_edited")

        self.workspace.reload_project()
        self._reload_explorer()
        self._reload_solution_table()
        self.update_window_title()
        self.update_undo_redo()

        if not self.services.layout.solutions_outdated:
            self._status("status.board_updated")

    def _edit_piece(self, piece_id: str) -> None:
        project = self.services.projects.current_project
        if project is None:
            return

        piece = project.piece_by_id(piece_id)

        dialog = NewPieceDialog(
            self,
            piece_id=piece.piece_id,
            length_mm=int(piece.length_mm),
            width_mm=int(piece.width_mm),
            thickness_mm=int(piece.thickness_mm),
            material=piece.material,
            grain=piece.grain,
            title=self._tr("dialog.edit_piece"),
            show_quantity=False,
            units=self._display_units(),
            language=self._ui_language(),
            catalog=self.services.material_catalog.catalog,
        )

        if dialog.exec() != dialog.DialogCode.Accepted:
            return

        data = dialog.piece_data()
        new_piece_id = data["piece_id"].strip()

        if not new_piece_id:
            self._status("status.piece_id_empty")
            return

        if id_taken(
            new_piece_id,
            (existing.piece_id for existing in project.pieces),
            excluding=piece_id,
        ):
            self._status("status.piece_id_exists", id=new_piece_id)
            return

        updated_piece = StudioPiece(
            piece_id=new_piece_id,
            length_mm=data["length_mm"],
            width_mm=data["width_mm"],
            material=data["material"],
            thickness_mm=data["thickness_mm"],
            grain=data.get("grain", "none"),
        )
        if updated_piece == piece:
            self._status("status.edit_unchanged")
            return

        command = EditPieceCommand(self.services, piece, updated_piece)
        self.services.commands.execute(command)
        self._remember_catalog_entry(data["material"], data["thickness_mm"])

        self._mark_project_modified(reason="piece_edited")

        self.workspace.reload_project()
        self._reload_explorer()
        self._reload_solution_table()

        self.services.selection.select_one(new_piece_id)
        self.workspace.select_piece(new_piece_id)
        self.refresh_inspector_for_piece(new_piece_id)

        self.update_window_title()
        self.update_undo_redo()
        if not self.services.layout.solutions_outdated:
            self._status("status.piece_updated")
