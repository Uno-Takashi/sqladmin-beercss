# Implementation Plan: Beer CSS theme for sqladmin

**Spec**: [spec.md](./spec.md) | **Contract**: [public-api.md](./contracts/public-api.md)

## Technical Context

Python 3.10 to 3.14; sqladmin 0.34; Beer CSS 5 with the font Material Symbols, built with esbuild. Tests with pytest and
requests against the example; Playwright and axe in Chromium, Firefox and WebKit.

## Decisions

| Decision | Reason |
|---|---|
| `BeerCssTheme(...).install(admin)` works on a finished `Admin` | sqladmin has no interface for themes. This fits every subclass, backend and option, and each admin has its own theme |
| Own templates for the frame, the login and the error page; all others from sqladmin | One place per page to maintain |
| Templates: project, theme, sqladmin. `sqladmin_original/` leads to the theme, `sqladmin_core/` to sqladmin | The way that sqladmin documents for small changes keeps working |
| Static files: project, theme, sqladmin | A project replaces a file of the theme with one of the same path |
| `sqladmin>=0.34,<0.35` | The templates change in minor versions |
| Tabler's stylesheet is not loaded, its script is | The script only needs a few class names. Recoloured Tabler still looks like Tabler |
| Cascade layers: `beercss.settings`, `beercss.adapt`, `beercss.rest`, `theme`, `compat`, `admin` | The order decides, not the weight of selectors. The stylesheet of a project is in no layer and wins |
| Four shared files for class names and widgets | The same markup, the same rules. Only the tokens differ |
| `badge`, `page`, `row` and `tooltip` of Beer CSS get the prefix `beer-` in the build | sqladmin uses the same names for something else |
| Every Material Symbol is a class that writes its name with `::before` | sqladmin draws icons as empty `<i class="...">` |
| The names of Font Awesome that sqladmin writes get the picture of a Material Symbol in CSS | Some are written in Python, where no template reaches them |
| Colour schemes are computed in Python from one colour | Readable text for every accent, no script, no flash of other colours |

## Stylesheets

| File | Layer | Shared with |
|---|---|---|
| `vendor/beercss.min.css` | `beercss.*` | starlette-admin-beercss |
| `vendor/symbols.min.css` | `theme`; the names of Font Awesome in none | |
| `tokens.css` | `theme` | |
| `tabler-compat.css` | `compat` | all themes for sqladmin and starlette-admin |
| `sqladmin-compat.css` | `compat` | all themes for sqladmin |
| `shell.css`, `parts.css`, `fields.css` | `admin` | |
| `widgets-compat.css` | none | all themes for sqladmin and starlette-admin |
| `sqladmin-widgets.css` | none | all themes for sqladmin |
| `widgets.css` | none | |

The editors bring their stylesheets with the form, so the last three are linked once more after them.

## Structure

```text
src/sqladmin_beercss/
  theme.py              # BeerCssTheme
  installation.py       # the internals of sqladmin
  texts.py              # translations of the theme's own texts
  domain/               # colours and options; plain Python
  templates/sqladmin/          # the same names as in sqladmin
  templates/sqladmin_beercss/  # own parts
  statics/sqladmin_beercss/    # css/, fonts/, js/
  translations/
frontend/               # builds css/vendor/ and fonts/ (Node.js, development only)
example/                # every page, field and widget
scripts/                # pictures with axe, class names without a style, the static preview, the check of the wheel
tests/
```

`domain` does not import sqladmin.
