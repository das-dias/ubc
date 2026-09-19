# GFLVS LVS Config Plan — UBC ePIC (Si Photonics)

## PDK Info
- Package: `ubcpdk`
- Classification: photonic (Si photonics + heater metal)
- Layers file: `ubcpdk/tech.py` (class `LayerMapUbc`)
- Dev branch: `dev/gflvs-config`

## Namespace Note
Create config at `ubcpdk/lvs/__init__.py` and `ubcpdk/lvs/lvs.py`.
Do NOT use `gflvs/` subdirectory — it would shadow the installed `gflvs` library.

## Files to Create
- `ubcpdk/lvs/__init__.py`
- `ubcpdk/lvs/lvs.py`
- `tests/gflvs/build_layout.py` — 3×3 ring modulator transceiver
- `tests/gflvs/build_schematic.py`
- `tests/gflvs/test_lvs_ubc.py`
- `docs/gflvs-lvs.md`
- `Makefile`: `test-lvs` recipe → `uv run pytest tests/gflvs/ -v`

## Layer Data (from ubcpdk/tech.py — class LayerMapUbc)
All layers with exact (layer, datatype) — use verbatim in GDS_TABLE:
- WG (1/0)          → "WGdrawing"       — Si waveguide core
- WG2 (31/0)        → "WG2drawing"      — second waveguide layer
- M1_HEATER (11/0)  → "M1HEATERdrawing" — heater metal
- M2_ROUTER (12/0)  → "M2ROUTERdrawing" — routing metal (same layer as MTOP)
- PAD_OPEN (13/0)   → "PADOPENdrawing"
- SLAB150 (2/0)     → "SLAB150drawing"  — slab layer
- DEVREC (68/0), PORT (1/10), PORTE (1/11), PADDING (67/0) — utility (exclude from GDS_TABLE)

Waveguide drawing layers: WG (1/0), WG2 (31/0).
Heater: M1_HEATER (11/0).
Router: M2_ROUTER (12/0).

## Connectivity
No electrical connectivity found in source (waveguide-only LVS + thermal heater).
```python
LAYER_CONNECTIVITY: dict[str, list[str]] = {}
```

## Flag Switches
```python
INCLUDE_HEATERS   = True   # straight_heater_metal, straight_heater_meander
INCLUDE_VIA_CELLS = True   # via_stack_heater_mtop
```

## Test Circuit (3×3 ring modulator transceiver)
UBC cells: ring_single (cells/rings.py), mmi1x2 (cells/mmis.py),
ebeam_gc_te1550 or grating_coupler_elliptical (fixed_ebeam.py or grating_couplers.py).
Build 3×3 transceiver following tests/gpdk/transceiver/ pattern:
- 9 ring modulator instances in 3×3 grid (RM_R{1,2,3}_C{1,2,3})
- 3 MZI phase shifters (MZI_{1,2,3})
- 2 combining MMIs (MMI_1, MMI_2)
- 4 grating couplers (GC_R1, GC_R2, GC_R3 inputs + GCOUT)
- 28 terminals: 4 WG fiber ports + 18 electrical ring drives + 6 MZI drives
Guard: `pytest.importorskip("gflvs")` at module top.

## CI Workflow
File: `.github/workflows/test_lvs.yml`
Trigger: `workflow_dispatch` only (skipped by default in CI).
Steps: checkout → uv → `uv pip install gflvs` → `make test-lvs`.

## Verification Checklist
- [ ] WG (1/0) and WG2 (31/0) both in GDS_TABLE as waveguide layers
- [ ] `python -c "from ubcpdk.lvs import DEFAULT_LVS_CONFIG"` succeeds
- [ ] `ruff check ubcpdk/lvs/` passes
- [ ] Test skips cleanly when gflvs is not installed
