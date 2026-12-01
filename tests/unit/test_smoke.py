from importlib.metadata import version

import passmanago


def test_smoke() -> None:
    assert version("passmanago") == "0.1.0"
    assert passmanago.__name__ == "passmanago"
    assert "src" in passmanago.__file__
