"""A theme for sqladmin in Material Design 3, built on Beer CSS."""

__version__ = "0.0.0"

from .domain.errors import ThemeError
from .theme import BeerCssTheme

__all__ = ["BeerCssTheme", "ThemeError", "__version__"]
