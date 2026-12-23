import subprocess
import sys

import pytest

from ThunderAgent.config import Config, FeatureConfig, SystemMode, resolve_features


def test_default_preserves_original_mode():
    config = Config()
    assert config.system == SystemMode.THUNDERAGENT
    assert config.features == FeatureConfig()


def test_dynamic_preset_declares_only_baseline_extensions():
    config = Config(system=SystemMode.THUNDERAGENT_DYNAMIC)
    assert config.features == FeatureConfig(
        dynamic_workers=True, request_recovery=True
    )


def test_research_mode_not_yet_implemented():
    with pytest.raises(NotImplementedError):
        resolve_features(SystemMode.MALLESERVE)


def test_invalid_mode_rejected():
    with pytest.raises(ValueError):
        resolve_features("invalid")


def test_cli_help_lists_system_modes():
    result = subprocess.run(
        [sys.executable, "-m", "ThunderAgent", "--help"],
        capture_output=True, text=True, check=True,
    )
    assert "--system {thunderagent,thunderagent-dynamic}" in result.stdout


def test_cli_rejects_unimplemented_research_mode():
    result = subprocess.run(
        [sys.executable, "-m", "ThunderAgent", "--system", "malleserve"],
        capture_output=True, text=True,
    )
    assert result.returncode == 2
    assert "invalid choice" in result.stderr
