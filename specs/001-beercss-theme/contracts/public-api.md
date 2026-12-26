# Contract: Public Names

The names in this file only change with a new major version. All designs for sqladmin share them; only `BeerCssTheme`,
`sqladmin_beercss`, the names of the icons and the tokens are different.

## Python

```python
from sqladmin_beercss import BeerCssTheme, ThemeError, __version__

BeerCssTheme(accent="teal").install(admin)  # returns the same admin
```

All options are keywords and optional. Without any, the theme has Beer CSS's own colours.

| Option | Type | Meaning |
|---|---|---|
| `accent` | `str` | The colour that the scheme is computed from: a name of Tailwind (`"teal"`), `#0f766e`, `rgb()`, `hsl()` or `oklch()` |
| `base` | `str` | The colour that tints backgrounds, text and borders. Without it, the accent does |
| `radius` | `str` | Corners of cards as a CSS length. Those of fields, menus and dialogs follow |
| `tokens` | `{"light": {...}, "dark": {...}}` | Single tokens of Beer CSS by name, such as `{"light": {"primary": "#0f766e"}}` |
| `color_scheme` | `"auto"`, `"light"`, `"dark"` | `"auto"` lets each user choose |

- One theme can be installed on several admins. Installing on an admin that has a theme raises `ThemeError`.
- A value that cannot be used raises `ThemeError`, a `ValueError`.

## Templates

| Name | Meaning |
|---|---|
| `sqladmin/<template>` | The template that is used. A project overrides it with a file of the same name |
| `sqladmin_original/<template>` | The version without the project: that of the theme, or of sqladmin if the theme has none |
| `sqladmin_core/<template>` | sqladmin's version |
| `theme_url(path)` | Address of a file of the theme |
| `theme_text(message)` | A text of the theme in the language of the page |
| `theme_config.color_scheme`, `theme_config.css` | The options as the templates need them |

`sqladmin/layout.html` has all blocks of sqladmin's own version, and `navbar`, `brand`, `navbar_extra`, `logout`,
`sidebar`, `sidebar_menu` and `sidebar_footer`.

## Static files

`<static_files_kwargs["directory"]>/sqladmin_beercss/<path>` replaces a file of the theme, for example
`sqladmin_beercss/css/tokens.css`.

## Browser

| Name | Meaning |
|---|---|
| `<html data-theme>` | Choice: `light`, `dark` or `auto` |
| `<html data-bs-theme>`, class `dark` | What is shown: `light` or `dark` |
| `sqladmin-theme:color-scheme` | Event on `window`; `detail` is the new choice |
| `sqladmin-theme.color-scheme`, `sqladmin-theme.sidebar` | Keys in `localStorage` |
| `symbol symbol-<name>`, `symbol-fill` | Class names for the [Material Symbols](https://fonts.google.com/icons), with underscores as there |
| `--tblr-*` | Tokens for own components that fit every design |
