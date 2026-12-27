# Options

```python
from sqladmin_beercss import BeerCssTheme

theme = BeerCssTheme(
    accent="teal",
    base="slate",
    radius="0.5rem",
    tokens={"light": {"primary": "#0f766e"}},
    color_scheme="auto",
)
```

| Option | Meaning |
|---|---|
| `accent` | The colour that the scheme is computed from: a name from the list below, `#0f766e`, `rgb()`, `hsl()` or `oklch()` |
| `base` | The colour that tints backgrounds, text and borders. Without it, the accent does |
| `radius` | The corners of cards, as a CSS length: `"0"`, `"6px"`, `"0.5rem"`. Those of fields, menus and dialogs follow |
| `tokens` | Single tokens for `"light"` and `"dark"`. They win over `accent` and `base` |
| `color_scheme` | `"auto"`: each user chooses between light, dark and the system. `"light"` or `"dark"`: fixed, without the menu |

Without options the theme has Beer CSS's own colours. A value that is not known, or not safe in a stylesheet, raises a
`ThemeError` when the application starts.

## Colours

The names are those of Tailwind CSS: `red`, `orange`, `amber`, `yellow`, `lime`, `green`, `emerald`, `teal`, `cyan`,
`sky`, `blue`, `indigo`, `violet`, `purple`, `fuchsia`, `pink`, `rose`, and the greys `slate`, `gray`, `zinc`,
`neutral`, `stone`, `mauve`, `olive`, `mist` and `taupe`.

An accent can also be `"#0f766e"`, `"rgb(15 118 110)"`, `"hsl(175 77% 26%)"` or `"oklch(51% 0.09 186)"`, and so can a base.

The scheme keeps the hue of the accent and changes its lightness, so a button is not exactly the colour that was given. Text
has a contrast of at least 4.5:1 on its background, and the frame of a field 3:1. For an exact colour, use `tokens`;
its contrast is then up to you.

## Tokens

The tokens are the CSS variables of Beer CSS, without the two dashes: `primary`, `on-primary`, `primary-container`,
`on-primary-container`, `inverse-primary`, `secondary`, `on-secondary`, `secondary-container`,
`on-secondary-container`, `tertiary`, `on-tertiary`, `tertiary-container`, `on-tertiary-container`, `error`,
`on-error`, `error-container`, `on-error-container`, `background`, `on-background`, `surface`, `on-surface`,
`surface-dim`, `surface-bright`, `surface-container-lowest`, `surface-container-low`, `surface-container`,
`surface-container-high`, `surface-container-highest`, `inverse-surface`, `inverse-on-surface`, `surface-variant`,
`on-surface-variant`, `outline`, `outline-variant`, and from this theme `success`, `on-success`, `success-container`,
`on-success-container`, `warning`, `on-warning`, `warning-container`, `on-warning-container`, `info`, `on-info`,
`info-container` and `on-info-container`.

A value is a CSS colour: a name such as `teal`, a hex colour, `rgb()`, `hsl()`, `hwb()`, `lab()`, `lch()`, `oklab()`, `oklch()`
or `color()` with plain numbers, or another variable such as `var(--primary)`. Everything else is a `ThemeError`, such as
`color-mix()`, `light-dark()`, `calc()` and the colours of the system.

In an own stylesheet the tokens are `var(--primary)` and so on. A name that is not in this list raises no error.

## Icons

The theme draws the icons of sqladmin with [Material Symbols](https://fonts.google.com/icons). Every one of them
has a class for your views, with underscores as in its name:

```python
class BookAdmin(ModelView, model=Book):
    icon = "symbol symbol-menu_book"
```

Add `symbol-fill` for the filled form. Font Awesome and Tabler Icons, which sqladmin brings along, still work:
`icon = "fa-solid fa-users"`. The few names of Font Awesome that sqladmin uses itself, such as `fa-trash`, have the
picture of Material Symbols too.
