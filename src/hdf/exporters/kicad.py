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

    def render(self, board):
        items = [self.hole(board,h) for h in board.mounting_holes]
        items += [self.component(board,c) for c in board.components]
        return f'''(kicad_pcb
  (version {self.VERSION})
  (generator "hardware-engine")
  (general (thickness 1.6))
  (paper "A4")
  (layers
    (0 "F.Cu" signal)
    (31 "B.Cu" signal)
    (36 "B.SilkS" user "b.silkscreen")
    (37 "F.SilkS" user "f.silkscreen")
    (44 "Edge.Cuts" user))
  (setup (pad_to_mask_clearance 0))
  (gr_rect (start {f(board.origin_x)} {f(board.origin_y)})
    (end {f(board.right)} {f(board.bottom)})
    (stroke (width 0.25) (type default)) (fill none) (layer "Edge.Cuts"))
  (gr_text "{board.name}"
    (at {f(board.origin_x+board.width/2)} {f(board.origin_y+2.5)})
    (layer "F.SilkS") (effects (font (size 1.2 1.2) (thickness 0.2))))
{chr(10).join(items)}
)
'''

    def xy(self,b,c):
        return b.origin_x+c.position.x, b.origin_y+c.position.y

    def component(self,b,c):
        if c.kind in ("resistor_0805","capacitor_0805"):
            return self.smd0805(b,c)
        if c.kind == "header_1x02":
            return self.header(b,c,2)
        if c.kind == "header_1x03":
            return self.header(b,c,3)
        if c.kind == "test_point":
            return self.testpoint(b,c)
        if c.kind == "solder_jumper":
            return self.jumper(b,c)
        raise NotImplementedError(c.kind)

    def smd0805(self,b,c):
        x,y = self.xy(b,c)
        return f'''  (footprint "{c.footprint}" (layer "F.Cu")
    (at {f(x)} {f(y)} {f(c.rotation)})
    (property "Reference" "{c.ref}" (at 0 -1.65) (layer "F.SilkS"))
    (property "Value" "{c.value}" (at 0 1.65) (layer "F.Fab"))
    (fp_rect (start -1 -0.65) (end 1 0.65)
      (stroke (width 0.12) (type default)) (fill none) (layer "F.Fab"))
    (pad "1" smd roundrect (at -0.95 0) (size 1 1.4)
      (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.2))
    (pad "2" smd roundrect (at 0.95 0) (size 1 1.4)
      (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.2))
  )'''

    def header(self,b,c,n):
        x,y = self.xy(b,c)
        pads=[]
        for i in range(n):
            shape = "rect" if i == 0 else "oval"
            pads.append(f'''    (pad "{i+1}" thru_hole {shape} (at 0 {f(i*2.54)})
      (size 1.7 1.7) (drill 1) (layers "*.Cu" "*.Mask"))''')
        return f'''  (footprint "{c.footprint}" (layer "F.Cu")
    (at {f(x)} {f(y)} {f(c.rotation)})
    (property "Reference" "{c.ref}" (at 0 -2.2) (layer "F.SilkS"))
    (property "Value" "{c.value}" (at 0 {f(n*2.54)}) (layer "F.Fab"))
    (fp_rect (start -1.27 -1.27) (end 1.27 {f((n-1)*2.54+1.27)})
      (stroke (width 0.12) (type default)) (fill none) (layer "F.SilkS"))
{chr(10).join(pads)}
  )'''

    def testpoint(self,b,c):
        x,y = self.xy(b,c)
        return f'''  (footprint "{c.footprint}" (layer "F.Cu")
    (at {f(x)} {f(y)})
    (property "Reference" "{c.ref}" (at 0 -2.2) (layer "F.SilkS"))
    (property "Value" "{c.value}" (at 0 2.2) (layer "F.Fab"))
    (fp_circle (center 0 0) (end 1.25 0)
      (stroke (width 0.12) (type default)) (fill none) (layer "F.SilkS"))
    (pad "1" thru_hole circle (at 0 0) (size 2.2 2.2) (drill 0.7)
      (layers "*.Cu" "*.Mask"))
  )'''

    def jumper(self,b,c):
        x,y = self.xy(b,c)
        return f'''  (footprint "{c.footprint}" (layer "F.Cu")
    (at {f(x)} {f(y)} {f(c.rotation)})
    (property "Reference" "{c.ref}" (at 0 -1.8) (layer "F.SilkS"))
    (property "Value" "{c.value}" (at 0 1.8) (layer "F.Fab"))
    (pad "1" smd roundrect (at -0.65 0) (size 1 1.5)
      (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.2))
    (pad "2" smd roundrect (at 0.65 0) (size 1 1.5)
      (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.2))
  )'''

    def hole(self,b,h):
        x=b.origin_x+h.x; y=b.origin_y+h.y; d=h.diameter
        return f'''  (footprint "HDF:MountingHole_{f(d)}mm" (layer "F.Cu")
    (at {f(x)} {f(y)})
    (property "Reference" "{h.ref}" (at 0 -3) (layer "F.SilkS") (hide yes))
    (property "Value" "MountingHole_{f(d)}mm" (at 0 3) (layer "F.Fab") (hide yes))
    (fp_circle (center 0 0) (end {f(d/2+0.7)} 0)
      (stroke (width 0.25) (type default)) (fill none) (layer "F.SilkS"))
    (pad "" np_thru_hole circle (at 0 0) (size {f(d)} {f(d)}) (drill {f(d)})
      (layers "*.Cu" "*.Mask"))
  )'''
