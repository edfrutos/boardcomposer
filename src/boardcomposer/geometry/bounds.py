from collections.abc import Sequence
from typing import Protocol

from boardcomposer.geometry.rectangle import Rectangle


class HasBounds(Protocol):
    """Anything with axis-aligned edges, so geometry need not import domain."""

    @property
    def x_mm(self) -> float: ...

    @property
    def y_mm(self) -> float: ...

    @property
    def right_mm(self) -> float: ...

    @property
    def top_mm(self) -> float: ...


def bounding_rectangle(placements: Sequence[HasBounds]) -> Rectangle:
    if not placements:
        return Rectangle(0, 0, 0, 0)

    min_x = min(p.x_mm for p in placements)
    min_y = min(p.y_mm for p in placements)
    max_x = max(p.right_mm for p in placements)
    max_y = max(p.top_mm for p in placements)

    return Rectangle(
        x_mm=min_x,
        y_mm=min_y,
        length_mm=max_x - min_x,
        width_mm=max_y - min_y,
    )
