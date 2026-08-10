# Primitive component model

v0.3.0 adds the physical primitives needed to build the first composite input channel:

- `resistor_0805()`
- `capacitor_0805()`
- `header_1x02()`
- `header_1x03()`
- `test_point()`
- `solder_jumper()`

These objects intentionally have no electrical nets yet. v0.4.0 adds pad endpoints, nets and KiCad ratsnest generation.
