# Copyright 2026 Apple Inc.
#
# Use of this source code is governed by a BSD-3-clause license that can
# be found in the LICENSE file or at https://opensource.org/licenses/BSD-3-Clause

import time
import pytest

from coreai_models.export.metadata import (
    _METADATA,
    AIModelMetadataFields,
    build_aimodel_metadata,
)


def test_metadata_registry_structure():
    """Verify all registered models have non-empty author, license, and description."""
    assert len(_METADATA) > 0
    for model_id, fields in _METADATA.items():
        assert isinstance(model_id, str) and model_id
        assert isinstance(fields, AIModelMetadataFields)
        assert fields.author, f"Model {model_id} has empty author"
        assert fields.license, f"Model {model_id} has empty license"
        assert fields.model_description, f"Model {model_id} has empty description"
        assert "Source:" in fields.model_description, f"Model {model_id} description missing Source link"


def test_build_aimodel_metadata_registered_model():
    """Verify build_aimodel_metadata populates all fields for registered models."""
    model_id = "Qwen/Qwen2.5-1.5B-Instruct"
    metadata = build_aimodel_metadata(model_id)

    assert metadata.author == "Qwen Team"
    assert metadata.license == "Apache-2.0"
    assert "Qwen2.5-1.5B-Instruct is a 1.5B-parameter" in metadata.model_description
    assert isinstance(metadata.creation_date, (int, float))
    assert metadata.creation_date > 0


def test_build_aimodel_metadata_with_component():
    """Verify component suffix is correctly appended to model description."""
    model_id = "facebook/sam3"
    metadata = build_aimodel_metadata(model_id, component="PromptEncoder")

    assert metadata.author == "N. Carion et al."
    assert metadata.license == "SAM License"
    assert metadata.model_description.endswith(" — PromptEncoder component.")


def test_build_aimodel_metadata_unregistered_model():
    """Verify fallback behavior for unregistered models leaves fields empty and sets creation_date."""
    unregistered_id = "unknown-org/non-existent-model-xyz"
    metadata = build_aimodel_metadata(unregistered_id)

    assert metadata.author is None or metadata.author == ""
    assert metadata.license is None or metadata.license == ""
    assert metadata.model_description is None or metadata.model_description == ""
    assert isinstance(metadata.creation_date, (int, float))
    assert metadata.creation_date > 0
