from importlib.metadata import version

import sqladmin_beercss


def test_the_version_is_that_of_the_package():
    assert sqladmin_beercss.__version__ == version("sqladmin-beercss")
