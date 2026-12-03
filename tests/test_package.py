from importlib.metadata import version

import ludospectra


def test_package_import() -> None:
    assert ludospectra.__name__ == "ludospectra"


def test_package_version() -> None:
    assert version("ludospectra")
