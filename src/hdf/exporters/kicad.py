from __future__ import annotations
from pathlib import Path
from hdf.board import Board, MountingHole
from hdf.component import BoardLayer, Component

def _fmt(value: float) -> str:
    text = f"{value:.4f}".rstrip("0").rstrip(".")
    return text if text else "0"

class KiCadPCBExporter:
    FORMAT_VERSION = 20240108

    def export(self, board: Board, destination: Path) -> Path:
        destination = Path(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(self.render(board), encoding="utf-8")
        return destination

    def render(self, board: Board) -> str:
        if board.layers != 2:
            raise NotImplementedError("Current exporter supports 2-layer boards only")

        ox, oy = board.origin_x, board.origin_y
        holes = "\n".join(self._render_mounting_hole(board, h) for h in board.mounting_holes)
        components = "\n".join(self._render_component(board, c) for c in board.components)

        return f"""(kicad_pcb
  (version {self.FORMAT_VERSION})
  (generator "hardware-engine")

  (general (thickness 1.6))
  (paper "A4")

  (layers
    (0 "F.Cu" signal)
    (31 "B.Cu" signal)
    (36 "B.SilkS" user "b.silkscreen")
    (37 "F.SilkS" user "f.silkscreen")
    (44 "Edge.Cuts" user)
  )

  (setup (pad_to_mask_clearance 0))

  (gr_rect
    (start {_fmt(ox)} {_fmt(oy)})
    (end {_fmt(board.right)} {_fmt(board.bottom)})
    (stroke (width 0.25) (type default))
    (fill none)
    (layer "Edge.Cuts")
  )

  (gr_text "{board.name}"
    (at {_fmt(ox + board.width / 2)} {_fmt(oy + 2.5)})
    (layer "F.SilkS")
    (effects (font (size 1.2 1.2) (thickness 0.2)))
  )

{holes}

{components}
)
"""

    def _render_component(self, board: Board, component: Component) -> str:
        if component.kind == "resistor_0805":
            return self._render_resistor_0805(board, component)
        raise NotImplementedError(
            f"No KiCad renderer registered for {component.kind!r} ({component.ref})"
        )

    def _render_resistor_0805(self, board: Board, component: Component) -> str:
        x = board.origin_x + component.position.x
        y = board.origin_y + component.position.y
        rot = component.rotation

        if component.layer == BoardLayer.FRONT:
            layer, silk, fab = "F.Cu", "F.SilkS", "F.Fab"
            pads = '"F.Cu" "F.Paste" "F.Mask"'
        else:
            layer, silk, fab = "B.Cu", "B.SilkS", "B.Fab"
            pads = '"B.Cu" "B.Paste" "B.Mask"'

        return f"""  (footprint "{component.footprint}"
    (layer "{layer}")
    (at {_fmt(x)} {_fmt(y)} {_fmt(rot)})
    (property "Reference" "{component.ref}"
      (at 0 -1.65 {_fmt(rot)})
      (layer "{silk}")
      (effects (font (size 1 1) (thickness 0.15)))
    )
    (property "Value" "{component.value}"
      (at 0 1.65 {_fmt(rot)})
      (layer "{fab}")
      (effects (font (size 1 1) (thickness 0.15)))
    )
    (fp_rect
      (start -1 -0.65)
      (end 1 0.65)
      (stroke (width 0.12) (type default))
      (fill none)
      (layer "{fab}")
    )
    (fp_line
      (start -0.4 -0.85)
      (end 0.4 -0.85)
      (stroke (width 0.12) (type default))
      (layer "{silk}")
    )
    (fp_line
      (start -0.4 0.85)
      (end 0.4 0.85)
      (stroke (width 0.12) (type default))
      (layer "{silk}")
    )
    (pad "1" smd roundrect
      (at -0.95 0)
      (size 1 1.4)
      (layers {pads})
      (roundrect_rratio 0.2)
    )
    (pad "2" smd roundrect
      (at 0.95 0)
      (size 1 1.4)
      (layers {pads})
      (roundrect_rratio 0.2)
    )
  )"""

    def _render_mounting_hole(self, board: Board, hole: MountingHole) -> str:
        x = board.origin_x + hole.x
        y = board.origin_y + hole.y
        d = hole.diameter

        return f"""  (footprint "HDF:MountingHole_{_fmt(d)}mm"
    (layer "F.Cu")
    (at {_fmt(x)} {_fmt(y)})
    (property "Reference" "{hole.ref}" (at 0 -3) (layer "F.SilkS") (hide yes))
    (property "Value" "MountingHole_{_fmt(d)}mm" (at 0 3) (layer "F.Fab") (hide yes))
    (fp_circle
      (center 0 0)
      (end {_fmt(d / 2 + 0.7)} 0)
      (stroke (width 0.25) (type default))
      (fill none)
      (layer "F.SilkS")
    )
    (pad "" np_thru_hole circle
      (at 0 0)
      (size {_fmt(d)} {_fmt(d)})
      (drill {_fmt(d)})
      (layers "*.Cu" "*.Mask")
    )
  )"""
