"""Basic smoke tests for the project."""

from agent_engineer import __version__


def test_package_version() -> None:
    assert __version__ == "0.1.0"


def test_package_version_is_string() -> None:
    assert isinstance(__version__, str)
