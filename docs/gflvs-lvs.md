# LVS with gflvs — UBC ePIC

## Installation

```bash
uv pip install gflvs
```

## Quick start

```python
from ubcpdk.lvs import DEFAULT_LVS_CONFIG, run_lvs_ubc

result = run_lvs_ubc(component, circuit)
```

## Layer table

| Layer name | GDS (layer/datatype) | Role |
|---|---|---|
| `WGdrawing` | 1/0 | Si waveguide core |
| `WGpin` | 1/10 | Waveguide optical pin (PORT) |
| `WGepin` | 1/11 | Waveguide electrical pin (PORTE) |
| `WG2drawing` | 31/0 | Second waveguide layer |
| `SLAB150drawing` | 2/0 | 150nm slab layer |
| `M1HEATERdrawing` | 11/0 | Heater metal 1 |
| `M2ROUTERdrawing` | 12/0 | Router metal 2 (= MTOP) |
| `PADOPENdrawing` | 13/0 | Pad opening |

## Metal connectivity

**CRITICAL**: No electrical via connectivity is declared in the UBC PDK source.
`M1_HEATER` and `M2_ROUTER` are not connected through a declared via layer.
`LAYER_CONNECTIVITY = {}`.

To enable heater net tracing, identify the via layer and add:
```python
from ubcpdk.lvs.lvs import LAYER_CONNECTIVITY
# Example — add when via layer is confirmed:
# LAYER_CONNECTIVITY["M1HEATERdrawing"] = ["VIAdrawing"]
# LAYER_CONNECTIVITY["VIAdrawing"] = ["M2ROUTERdrawing"]
```

## Configuration flags

| Flag | Default | Description |
|---|---|---|
| `INCLUDE_HEATERS` | `True` | Include heater metal layers |
| `INCLUDE_VIA_CELLS` | `True` | Include via stack templates |

## Running tests

```bash
make test-lvs
```
