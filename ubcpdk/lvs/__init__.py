"""gflvs LVS configuration for UBC ePIC Si photonics PDK."""

from ubcpdk.lvs.lvs import (
    DEFAULT_LVS_CONFIG,
    DEVICE_TEMPLATES,
    DRAWING_LAYERS,
    GDS_TABLE,
    LABEL_LOGIC_LAYERS,
    LAYER_CONNECTIVITY,
    PIN_LOGIC_LAYERS,
    VIA_DRAWING_LAYERS,
    run_lvs_ubc,
)

__all__ = [
    "DEFAULT_LVS_CONFIG",
    "DEVICE_TEMPLATES",
    "DRAWING_LAYERS",
    "GDS_TABLE",
    "LABEL_LOGIC_LAYERS",
    "LAYER_CONNECTIVITY",
    "PIN_LOGIC_LAYERS",
    "VIA_DRAWING_LAYERS",
    "run_lvs_ubc",
]
