"""LVS configuration for UBC ePIC Si photonics PDK.

Layer data from ubcpdk/tech.py (class LayerMapUbc).
CRITICAL: No electrical connectivity is declared in the UBC PDK source.
LAYER_CONNECTIVITY is left empty — thermal heater metal (M1_HEATER, M2_ROUTER)
forms isolated nets with no via-mediated stack connection.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from gflvs.gflvs_schema import (
    DeviceTemplate,
    LayerGds,
    LvsRunConfig,
    LvsRunMode,
)
from gflvs.gflvs_schema.lvs_config import ConnectivityKeyValuePair
from gflvs.helpers import lr
from gflvs.lvs import LvsResult, run_lvs

if TYPE_CHECKING:
    from gdsfactory import Component
    from gdstk import Library
    from gflvs.gflvs_schema.circuit import Circuit
    from gflvs.gflvs_schema.layout_to_netlist import Device
    from gflvs.gflvs_schema.layout_to_netlist import Port as SchemaPort
    from gflvs.tech import GdsTable

# ── Flag Switches ─────────────────────────────────────────────────────────────
INCLUDE_HEATERS = True
INCLUDE_VIA_CELLS = True

# ── GDS Layer Table ───────────────────────────────────────────────────────────
# Exact (layer, datatype) from ubcpdk/tech.py — class LayerMapUbc.
GDS_TABLE: dict[str, LayerGds] = {
    # ── Waveguide ─────────────────────────────────────────────────────
    "WGdrawing": LayerGds(layer=1, datatype=0),          # WG (1/0) Si waveguide core
    "WGpin": LayerGds(layer=1, datatype=10),              # PORT (1/10) waveguide pin
    "WGepin": LayerGds(layer=1, datatype=11),             # PORTE (1/11) electrical pin
    "WG2drawing": LayerGds(layer=31, datatype=0),         # WG2 (31/0)
    "SLAB150drawing": LayerGds(layer=2, datatype=0),      # SLAB150 (2/0)
    # ── Metal ─────────────────────────────────────────────────────────
    "M1HEATERdrawing": LayerGds(layer=11, datatype=0),   # M1_HEATER (11/0)
    "M2ROUTERdrawing": LayerGds(layer=12, datatype=0),   # M2_ROUTER (12/0) = MTOP
    # ── Pad ───────────────────────────────────────────────────────────
    "PADOPENdrawing": LayerGds(layer=13, datatype=0),    # PAD_OPEN (13/0)
}

# ── Layer Lists ───────────────────────────────────────────────────────────────

DRAWING_LAYERS: list[str] = [
    "M1HEATERdrawing",
    "M2ROUTERdrawing",
]

VIA_DRAWING_LAYERS: list[str] = []

PIN_LOGIC_LAYERS: list[str] = [
    "WGpin",
    "WGepin",
]

LABEL_LOGIC_LAYERS: list[str] = []

# ── Layer Connectivity ────────────────────────────────────────────────────────
# CRITICAL: No connectivity declared in UBC PDK source.
# M1_HEATER and M2_ROUTER are not connected through a declared via stack.
# TODO: Identify via layer between M1_HEATER (11/0) and M2_ROUTER (12/0) before
# enabling net tracing through the heater metal stack.
LAYER_CONNECTIVITY: dict[str, list[str]] = {}

# ── Device Templates ──────────────────────────────────────────────────────────

DEVICE_TEMPLATES: list[DeviceTemplate] = []

if INCLUDE_VIA_CELLS:
    DEVICE_TEMPLATES.append(
        DeviceTemplate(device_name="via_stack_heater_mtop", device_class_name="via")
    )

# ── Connectivity Pairs ────────────────────────────────────────────────────────

_CONNECTIVITY_PAIRS: list[ConnectivityKeyValuePair] = [
    ConnectivityKeyValuePair(
        source_layer=lr(src, GDS_TABLE),
        to=lr(dst, GDS_TABLE),
    )
    for src, dsts in LAYER_CONNECTIVITY.items()
    for dst in dsts
    if src in GDS_TABLE and dst in GDS_TABLE
]

# ── Default LVS Run Configuration ─────────────────────────────────────────────

UBC_LVS_CONFIG = LvsRunConfig(
    run_mode=LvsRunMode.HIERARCHICAL,
    drawing_layers=DRAWING_LAYERS,
    via_drawing_layers=VIA_DRAWING_LAYERS,
    pin_logic_layers=PIN_LOGIC_LAYERS,
    label_logic_layers=LABEL_LOGIC_LAYERS,
    layer_connectivity=_CONNECTIVITY_PAIRS,
    device_templates=DEVICE_TEMPLATES,
    dbu=1e3,
    precision=1e-3,
)

DEFAULT_LVS_CONFIG = UBC_LVS_CONFIG


def run_lvs_ubc(
    lib: Library | Component,
    circuit: Circuit,
    *,
    config: LvsRunConfig | None = None,
    devices: list[Device] | None = None,
    components: list[Component] | None = None,
    device_ports: dict[str, dict[str, SchemaPort]] | None = None,
    tech_gds_table: GdsTable | None = None,
    original_file: str = "",
) -> LvsResult:
    """Run LVS for the UBC ePIC Si photonics PDK with default configuration."""
    return run_lvs(
        lib,
        circuit,
        config or UBC_LVS_CONFIG,
        devices=devices,
        components=components,
        device_ports=device_ports,
        tech_gds_table=tech_gds_table or GDS_TABLE,
        original_file=original_file,
    )
