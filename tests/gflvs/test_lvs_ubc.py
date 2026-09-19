"""Integration tests for UBC ePIC LVS configuration."""

from __future__ import annotations

import pytest

gflvs = pytest.importorskip("gflvs")

from ubcpdk.lvs import DEFAULT_LVS_CONFIG
from ubcpdk.lvs.lvs import GDS_TABLE, LAYER_CONNECTIVITY


def test_lvs_config_importable() -> None:
    assert DEFAULT_LVS_CONFIG is not None


def test_gds_table_nonempty() -> None:
    assert len(GDS_TABLE) > 0


def test_waveguide_layer_present() -> None:
    assert "WGdrawing" in GDS_TABLE
    assert GDS_TABLE["WGdrawing"].layer == 1
    assert GDS_TABLE["WGdrawing"].datatype == 0


def test_no_active_connectivity() -> None:
    # No via stack declared in UBC PDK source — connectivity is empty
    assert LAYER_CONNECTIVITY == {}


def test_waveguide_stub_lvs() -> None:
    import gdsfactory as gf
    from gflvs import run_lvs
    from gflvs.schematic import (
        build_circuit,
        build_external_module,
        build_module,
        build_module_reference,
        build_terminal,
    )

    wg = build_external_module("straight", terminals=[
        build_terminal("o1"), build_terminal("o2"),
    ])
    top = build_module("test", module_references=[build_module_reference("wg1", "straight")])
    circuit = build_circuit("test", top_module="test", modules=[top], ext_modules=[wg])

    component = gf.Component("test_ubc")
    result = run_lvs(component, circuit, DEFAULT_LVS_CONFIG)
    assert result is not None
