from pathlib import Path


def f(v):
    s = f"{v:.4f}".rstrip("0").rstrip(".")
    return s or "0"


class KiCadPCBExporter:
    VERSION = 20240108

    def export(self, board, dest):
        dest = Path(dest)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(self.render(board), encoding="utf-8")
        return dest

    def track(
      self,
      board,
      track,
      net_ids,
    ):  
      if track.net not in net_ids:
          raise ValueError(
              f"Track references unknown net: {track.net}"
          )

      net_id = net_ids[
          track.net
      ]

      start_x = (
          board.origin_x
          + track.start.x
      )

      start_y = (
          board.origin_y
          + track.start.y
      )

      end_x = (
          board.origin_x
          + track.end.x
      )

      end_y = (
          board.origin_y
          + track.end.y
      )

      return f'''  (segment
      (start {f(start_x)} {f(start_y)})
      (end {f(end_x)} {f(end_y)})
      (width {f(track.width)})
      (layer "{track.layer}")
      (net {net_id})
    )'''

    def render(self, board):
        net_lookup = {}

        for net_id, net in enumerate(board.nets, start=1):
            for endpoint in net.endpoints:
                net_lookup[(endpoint.component, endpoint.pad)] = (
                    net_id,
                    net.name,
                )

        net_ids = {
          net.name: net_id
          for net_id, net in enumerate(
              board.nets,
              start=1,
          )
        }        

        net_definitions = ['  (net 0 "")']

        for net_id, net in enumerate(board.nets, start=1):
            net_definitions.append(
                f'  (net {net_id} "{net.name}")'
            )

        nets_text = "\n".join(net_definitions)

        items = [
            self.hole(board, h)
            for h in board.mounting_holes
        ]

        items += [
            self.component(board, c, net_lookup)
            for c in board.components
        ]

        items += [
            self.track(board, track, net_ids)
            for track in board.tracks
        ]

        return f'''(kicad_pcb
  (version {self.VERSION})
  (generator "hardware-engine")

  (general
    (thickness 1.6)
  )

  (paper "A4")

  (layers
    (0 "F.Cu" signal)
    (31 "B.Cu" signal)
    (36 "B.SilkS" user "b.silkscreen")
    (37 "F.SilkS" user "f.silkscreen")
    (44 "Edge.Cuts" user)
  )

  (setup
    (pad_to_mask_clearance 0)
  )

{nets_text}

  (gr_rect
    (start {f(board.origin_x)} {f(board.origin_y)})
    (end {f(board.right)} {f(board.bottom)})
    (stroke
      (width 0.25)
      (type default)
    )
    (fill none)
    (layer "Edge.Cuts")
  )

  (gr_text "{board.name}"
    (at {f(board.origin_x + board.width / 2)} {f(board.origin_y + 2.5)})
    (layer "F.SilkS")
    (effects
      (font
        (size 1.2 1.2)
        (thickness 0.2)
      )
    )
  )

{chr(10).join(items)}
)
'''

    def xy(self, board, component):
        return (
            board.origin_x + component.position.x,
            board.origin_y + component.position.y,
        )

    def component(self, board, component, net_lookup):
        if component.kind in (
            "resistor_0805",
            "capacitor_0805",
        ):
            return self.smd0805(
                board,
                component,
                net_lookup,
            )

        if component.kind == "header_1x02":
            return self.header(
                board,
                component,
                2,
                net_lookup,
            )

        if component.kind == "header_1x03":
            return self.header(
                board,
                component,
                3,
                net_lookup,
            )

        if component.kind == "test_point":
            return self.testpoint(
                board,
                component,
                net_lookup,
            )

        if component.kind == "solder_jumper":
            return self.jumper(
                board,
                component,
                net_lookup,
            )

        if component.kind == "ad8055_soic8":
            return self.soic8(
                board,
                component,
                net_lookup,
            )

        raise NotImplementedError(
            f"No KiCad renderer for component kind "
            f"{component.kind!r}"
        )

    def pad_net(self, component, pad, net_lookup):
        entry = net_lookup.get(
            (component.ref, str(pad))
        )

        if entry is None:
            return ""

        net_id, net_name = entry

        return f'(net {net_id} "{net_name}")'

    def smd0805(self, board, component, net_lookup):
        x, y = self.xy(board, component)

        pad1_net = self.pad_net(
            component,
            "1",
            net_lookup,
        )

        pad2_net = self.pad_net(
            component,
            "2",
            net_lookup,
        )

        return f'''  (footprint "{component.footprint}"
    (layer "F.Cu")
    (at {f(x)} {f(y)} {f(component.rotation)})

    (property "Reference" "{component.ref}"
      (at 0 -1.65)
      (layer "F.SilkS")
    )

    (property "Value" "{component.value}"
      (at 0 1.65)
      (layer "F.Fab")
    )

    (fp_rect
      (start -1 -0.65)
      (end 1 0.65)
      (stroke
        (width 0.12)
        (type default)
      )
      (fill none)
      (layer "F.Fab")
    )

    (pad "1" smd roundrect
      (at -0.95 0)
      (size 1 1.4)
      (layers "F.Cu" "F.Paste" "F.Mask")
      (roundrect_rratio 0.2)
      {pad1_net}
    )

    (pad "2" smd roundrect
      (at 0.95 0)
      (size 1 1.4)
      (layers "F.Cu" "F.Paste" "F.Mask")
      (roundrect_rratio 0.2)
      {pad2_net}
    )
  )'''

    def header(
        self,
        board,
        component,
        count,
        net_lookup,
    ):
        x, y = self.xy(board, component)

        pads = []

        for i in range(count):
            pad_number = str(i + 1)
            shape = "rect" if i == 0 else "oval"

            pad_net = self.pad_net(
                component,
                pad_number,
                net_lookup,
            )

            pads.append(
                f'''    (pad "{pad_number}" thru_hole {shape}
      (at 0 {f(i * 2.54)})
      (size 1.7 1.7)
      (drill 1)
      (layers "*.Cu" "*.Mask")
      {pad_net}
    )'''
            )

        return f'''  (footprint "{component.footprint}"
    (layer "F.Cu")
    (at {f(x)} {f(y)} {f(component.rotation)})

    (property "Reference" "{component.ref}"
      (at 0 -2.2)
      (layer "F.SilkS")
    )

    (property "Value" "{component.value}"
      (at 0 {f(count * 2.54)})
      (layer "F.Fab")
    )

    (fp_rect
      (start -1.27 -1.27)
      (end 1.27 {f((count - 1) * 2.54 + 1.27)})
      (stroke
        (width 0.12)
        (type default)
      )
      (fill none)
      (layer "F.SilkS")
    )

{chr(10).join(pads)}
  )'''

    def testpoint(
        self,
        board,
        component,
        net_lookup,
    ):
        x, y = self.xy(board, component)

        pad_net = self.pad_net(
            component,
            "1",
            net_lookup,
        )

        return f'''  (footprint "{component.footprint}"
    (layer "F.Cu")
    (at {f(x)} {f(y)})

    (property "Reference" "{component.ref}"
      (at 0 -2.2)
      (layer "F.SilkS")
    )

    (property "Value" "{component.value}"
      (at 0 2.2)
      (layer "F.Fab")
    )

    (fp_circle
      (center 0 0)
      (end 1.25 0)
      (stroke
        (width 0.12)
        (type default)
      )
      (fill none)
      (layer "F.SilkS")
    )

    (pad "1" thru_hole circle
      (at 0 0)
      (size 2.2 2.2)
      (drill 0.7)
      (layers "*.Cu" "*.Mask")
      {pad_net}
    )
  )'''

    def jumper(
        self,
        board,
        component,
        net_lookup,
    ):
        x, y = self.xy(board, component)

        pad1_net = self.pad_net(
            component,
            "1",
            net_lookup,
        )

        pad2_net = self.pad_net(
            component,
            "2",
            net_lookup,
        )

        return f'''  (footprint "{component.footprint}"
    (layer "F.Cu")
    (at {f(x)} {f(y)} {f(component.rotation)})

    (property "Reference" "{component.ref}"
      (at 0 -1.8)
      (layer "F.SilkS")
    )

    (property "Value" "{component.value}"
      (at 0 1.8)
      (layer "F.Fab")
    )

    (pad "1" smd roundrect
      (at -0.65 0)
      (size 1 1.5)
      (layers "F.Cu" "F.Paste" "F.Mask")
      (roundrect_rratio 0.2)
      {pad1_net}
    )

    (pad "2" smd roundrect
      (at 0.65 0)
      (size 1 1.5)
      (layers "F.Cu" "F.Paste" "F.Mask")
      (roundrect_rratio 0.2)
      {pad2_net}
    )
  )'''

    def soic8(
        self,
        board,
        component,
        net_lookup,
    ):
        x, y = self.xy(board, component)

        # Nominal SOIC-8 geometry:
        # body approx. 3.9 x 4.9 mm
        # pin pitch 1.27 mm
        # pin 1 upper-left, numbered counter-clockwise.

        pads = []

        for pad_number, (
            pad_x,
            pad_y,
        ) in component.pad_geometry.items():
            pad_net = self.pad_net(
                component,
                pad_number,
                net_lookup,
            )

            pads.append(
                f'''    (pad "{pad_number}" smd roundrect
      (at {f(pad_x)} {f(pad_y)})
      (size 1.75 0.6)
      (layers "F.Cu" "F.Paste" "F.Mask")
      (roundrect_rratio 0.25)
      {pad_net}
    )'''
            )

        return f'''  (footprint "{component.footprint}"
    (layer "F.Cu")
    (at {f(x)} {f(y)} {f(component.rotation)})

    (property "Reference" "{component.ref}"
      (at 0 -3.6)
      (layer "F.SilkS")
    )

    (property "Value" "{component.value}"
      (at 0 3.6)
      (layer "F.Fab")
    )

    (fp_rect
      (start -1.95 -2.45)
      (end 1.95 2.45)
      (stroke
        (width 0.12)
        (type default)
      )
      (fill none)
      (layer "F.Fab")
    )

    (fp_line
      (start -1.95 -2.45)
      (end 1.95 -2.45)
      (stroke
        (width 0.15)
        (type default)
      )
      (layer "F.SilkS")
    )

    (fp_circle
      (center -1.2 -1.7)
      (end -0.9 -1.7)
      (stroke
        (width 0.15)
        (type default)
      )
      (fill none)
      (layer "F.SilkS")
    )

{chr(10).join(pads)}
  )'''

    def hole(self, board, hole):
        x = board.origin_x + hole.x
        y = board.origin_y + hole.y
        diameter = hole.diameter

        return f'''  (footprint "HDF:MountingHole_{f(diameter)}mm"
    (layer "F.Cu")
    (at {f(x)} {f(y)})

    (property "Reference" "{hole.ref}"
      (at 0 -3)
      (layer "F.SilkS")
      (hide yes)
    )

    (property "Value" "MountingHole_{f(diameter)}mm"
      (at 0 3)
      (layer "F.Fab")
      (hide yes)
    )

    (fp_circle
      (center 0 0)
      (end {f(diameter / 2 + 0.7)} 0)
      (stroke
        (width 0.25)
        (type default)
      )
      (fill none)
      (layer "F.SilkS")
    )

    (pad "" np_thru_hole circle
      (at 0 0)
      (size {f(diameter)} {f(diameter)})
      (drill {f(diameter)})
      (layers "*.Cu" "*.Mask")
    )
  )'''