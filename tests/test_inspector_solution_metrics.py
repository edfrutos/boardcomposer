"""Solution Inspector groups every metric of the candidate (IDE-0247)."""

import inspect

import pytest
from PySide6.QtWidgets import QApplication

from boardcomposer.domain import (
    AssemblySolution,
    BoardPlacement,
    Offcut,
    PanelReference,
    SolutionScore,
)
from studio.main_window import MainWindow
from studio.models import StudioBoard, StudioPiece, StudioProject
from studio.preferences import PreferencesManager, StudioPreferences
from studio.services import StudioServices

pytestmark = pytest.mark.usefixtures("qapp")

PANEL = PanelReference(0, 0)
SECTIONS_ES = ["Resumen", "Áreas", "Rotación", "Puntuación", "Retales"]


def _solution(*, offcuts: bool = True) -> AssemblySolution:
    return AssemblySolution(
        placements=[
            BoardPlacement("A", 0, 0, 400, 300, panel_reference=PANEL),
            BoardPlacement("B", 400, 0, 200, 100, rotated=True, panel_reference=PANEL),
            BoardPlacement("C", 400, 100, 200, 100, panel_reference=PANEL),
        ],
        # Areas 60000, 20000, 10000 and 2500 mm²: an even count, so the median
        # area (15000) matches no real offcut.
        offcuts=(
            Offcut(PANEL, 600, 0, 300, 200),
            Offcut(PANEL, 600, 200, 200, 100),
            Offcut(PANEL, 800, 200, 100, 100),
            Offcut(PANEL, 900, 200, 50, 50),
        )
        if offcuts
        else (),
        score=SolutionScore(
            waste_score=0.11,
            material_usage_score=0.22,
            cuts_score=0.33,
            regularity_score=0.44,
            grain_score=0.55,
        ),
    )


def _window(tmp_path, *solutions, units="mm", language="es") -> MainWindow:
    services = StudioServices(
        preferences=PreferencesManager(tmp_path / "preferences.json")
    )
    services.preferences.update(StudioPreferences(language=language, units=units))
    services.projects.new_project(
        StudioProject(
            project_id="PRJ-1",
            name="Métricas",
            boards=[StudioBoard("B1", 1000, 500, "Roble", 19, 1)],
            pieces=[
                StudioPiece("A", 400, 300, "Roble", 19),
                StudioPiece("B", 100, 200, "Roble", 19),
                StudioPiece("C", 200, 100, "Roble", 19),
            ],
            placements=[],
        )
    )
    window = MainWindow(services)
    services.layout.solutions = list(solutions)
    services.layout.selected_solution_index = 0
    window._show_layout_solution(solutions[0])
    return window


def _lines(window: MainWindow) -> list[str]:
    return window.inspector.toPlainText().splitlines()


def _section(window: MainWindow, title: str) -> list[str]:
    lines = _lines(window)
    start = lines.index(title) + 1
    end = lines.index("", start) if "" in lines[start:] else len(lines)
    return lines[start:end]


def test_sections_appear_in_order(tmp_path):
    lines = _lines(_window(tmp_path, _solution()))
    assert [line for line in lines if line in SECTIONS_ES] == SECTIONS_ES


def test_summary_section(tmp_path):
    summary = _section(_window(tmp_path, _solution()), "Resumen")
    assert summary[0] == "Solución: 1 / 1"
    assert "Completa: sí" in summary
    assert "Piezas colocadas: 3" in summary
    assert "Piezas omitidas: 0" in summary
    assert "Tableros usados: 1" in summary
    assert "Puntuación total: 1.65" in summary
    assert "Largo total: 600 mm" in summary
    assert "Ancho total: 300 mm" in summary
    assert any(line.startswith("Coste material:") for line in summary)


def test_summary_lists_omitted_pieces(tmp_path):
    solution = AssemblySolution(
        placements=[BoardPlacement("A", 0, 0, 400, 300, panel_reference=PANEL)],
        omitted_piece_ids=("B", "C"),
    )
    summary = _section(_window(tmp_path, solution), "Resumen")
    assert "Completa: no" in summary
    assert "Piezas omitidas: 2 (B, C)" in summary


def test_areas_section_pairs_area_with_its_ratio(tmp_path):
    assert _section(_window(tmp_path, _solution()), "Áreas") == [
        "Tableros consumidos: 500000 mm²",
        "Área usada: 160000 mm² (32.0% de los tableros)",
        "Material libre: 340000 mm² (68.0% de los tableros)",
        "Área de retales: 92500 mm² (18.5% de los tableros)",
        "Envolvente: 180000 mm² (aprovechamiento 88.9%)",
        "Huecos internos: 20000 mm² (11.1% de la envolvente)",
    ]


def test_rotation_and_score_sections(tmp_path):
    window = _window(tmp_path, _solution())
    assert _section(window, "Rotación") == ["Rotadas: 1 (33.3%) · Sin rotar: 2 (66.7%)"]
    assert _section(window, "Puntuación") == [
        "Desperdicio: 0.11 · Uso de material: 0.22 · Cortes: 0.33 "
        "· Regularidad: 0.44 · Veta: 0.55"
    ]


def test_offcuts_section_separates_computed_area_from_real_offcut(tmp_path):
    # Aspect ratios: 1.5, 2, 1 and 1.
    assert _section(_window(tmp_path, _solution()), "Retales") == [
        "Retales aprovechables: 4 (área total 92500 mm²)",
        "Mayor: 60000 mm² · 300 x 200 mm · 64.9% del total · relación de forma 1.50",
        "Menor: 2500 mm² · 50 x 50 mm · 2.7% del total · relación de forma 1.00",
        "Área mediana: 15000 mm²",
        "Retal central por área: 100 x 100 mm · relación de forma 1.00",
        "Área media: 23125 mm²",
        "Retal más próximo a la media: 200 x 100 mm · relación de forma 2.00",
        "Amplitud de áreas: 57500 mm²",
        "Relaciones de forma: media 1.38 · mediana 1.00 · media geométrica 1.32 "
        "· desviación típica 0.41 · amplitud 1.00 · máxima 2.00",
    ]


def test_offcuts_section_is_hidden_without_offcuts(tmp_path):
    window = _window(tmp_path, _solution(offcuts=False))
    lines = _lines(window)
    assert "Retales" not in lines
    assert [line for line in lines if line in SECTIONS_ES] == SECTIONS_ES[:-1]
    assert "Área de retales: 0 mm² (0.0% de los tableros)" in lines
    assert "—" not in "\n".join(_section(window, "Áreas"))


@pytest.mark.parametrize("units", ["mm", "cm", "in"])
@pytest.mark.parametrize("language", ["es", "en"])
def test_every_status_bar_value_is_in_the_inspector(tmp_path, units, language):
    window = _window(tmp_path, _solution(), units=units, language=language)
    text = window.inspector.toPlainText()
    getters = [
        name
        for name, _ in inspect.getmembers(MainWindow, inspect.isfunction)
        if name.startswith("_selected_solution_")
    ]
    assert len(getters) == 51
    for name in getters:
        value = getattr(window, name)()
        if name == "_selected_solution_index_label":
            value = "{} / {}".format(*value)
        assert value is not None, name
        assert str(value) in text, name
    assert "inspector." not in text


def test_changing_candidate_updates_the_sections(tmp_path):
    window = _window(tmp_path, _solution(), _solution(offcuts=False))
    assert "Retales" in _lines(window)
    window._select_layout_solution(1)
    assert "Solución: 2 / 2" in _lines(window)
    assert "Retales" not in _lines(window)


def test_changing_units_and_language_updates_the_sections(tmp_path):
    window = _window(tmp_path, _solution())
    window.services.preferences.update(StudioPreferences(language="en", units="cm"))
    window._apply_preferences()
    lines = _lines(window)
    assert [line for line in lines if line in ("Summary", "Areas", "Offcuts")] == [
        "Summary",
        "Areas",
        "Offcuts",
    ]
    assert "Used area: 1600 cm² (32.0% of the boards)" in lines
    assert "Median area: 150 cm²" in lines
    assert "mm" not in "\n".join(_section(window, "Offcuts"))


def test_copy_inspector_includes_the_new_sections(tmp_path):
    window = _window(tmp_path, _solution())
    window._copy_inspector()
    assert QApplication.clipboard().text() == window.inspector.toPlainText()
    assert "Amplitud de áreas: 57500 mm²" in QApplication.clipboard().text()
