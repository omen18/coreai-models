# Copyright 2026 Apple Inc.
#
# Use of this source code is governed by a BSD-3-clause license that can
# be found in the LICENSE file or at https://opensource.org/licenses/BSD-3-Clause

import pytest

from coreai_models.export.presets import (
    DEFAULT_IOS_COMPRESSION_PRESET,
    DEFAULT_MACOS_COMPRESSION_PRESET,
    IOS_PRESETS,
    MACOS_PRESETS,
    get_preset,
    get_preset_description,
    has_preset,
    list_ios_presets,
    list_macos_presets,
    list_presets,
)


def test_preset_lists():
    """Verify list_macos_presets, list_ios_presets, and list_presets."""
    macos_presets = list_macos_presets()
    ios_presets = list_ios_presets()
    all_presets = list_presets()

    assert "4bit" in macos_presets
    assert "none" in macos_presets
    assert "4bit_weight_palettized_group32" in ios_presets
    assert "none" in ios_presets

    for p in macos_presets:
        assert p in all_presets
    for p in ios_presets:
        assert p in all_presets


def test_default_presets():
    """Verify default preset constants are valid keys."""
    assert DEFAULT_MACOS_COMPRESSION_PRESET in MACOS_PRESETS
    assert DEFAULT_IOS_COMPRESSION_PRESET in IOS_PRESETS


def test_get_preset_success():
    """Verify get_preset returns valid dictionary configurations."""
    preset_4bit = get_preset("4bit")
    assert "torch_quantization_config" in preset_4bit
    assert preset_4bit["suffix"] == "4bit"
    assert "description" in preset_4bit

    preset_ios = get_preset("4bit_weight_palettized_group32")
    assert "torch_palettization_config" in preset_ios
    assert preset_ios["suffix"] == "4bit_palettized_group32"


def test_get_preset_unknown_raises_keyerror():
    """Verify get_preset raises KeyError with helpful message for unknown preset."""
    with pytest.raises(KeyError, match="Unknown compression preset 'invalid_preset_name'"):
        get_preset("invalid_preset_name")


def test_macos_presets_structure():
    """Verify structure and exclusions of all macOS presets."""
    for name, config in MACOS_PRESETS.items():
        assert "suffix" in config
        assert "description" in config
        if "torch_quantization_config" in config:
            qconfig = config["torch_quantization_config"]
            assert "global_config" in qconfig
            assert "module_type_configs" in qconfig


def test_ios_presets_structure():
    """Verify structure and exclusions of all iOS presets."""
    for name, config in IOS_PRESETS.items():
        assert "suffix" in config
        assert "description" in config
        if "torch_palettization_config" in config:
            pconfig = config["torch_palettization_config"]
            assert "global_config" in pconfig
            assert "module_type_configs" in pconfig


def test_has_preset():
    """Verify has_preset returns True for valid presets and False otherwise."""
    assert has_preset("4bit") is True
    assert has_preset("none") is True
    assert has_preset("4bit_weight_palettized_group32") is True
    assert has_preset("non_existent_preset_12345") is False


def test_get_preset_description():
    """Verify get_preset_description returns expected descriptions."""
    desc = get_preset_description("4bit")
    assert "INT4" in desc
    assert "symmetric" in desc

    with pytest.raises(KeyError):
        get_preset_description("unknown_preset")
