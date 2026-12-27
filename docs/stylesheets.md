# How it works

The pages of sqladmin are written for [Tabler](https://tabler.io/), which builds on Bootstrap. This theme does not copy
them:

- **The shell, the login and the error page** are templates of the theme.
- **All other pages** are those of sqladmin. Their markup keeps Tabler's class names.
- **Tabler's script stays.** Menus, dialogs and tooltips work as before. Its stylesheet is left out.

A new version of sqladmin therefore reaches the pages without a change here, as long as it uses class names that have a
style. A test finds new ones.

## How the files get into the admin

sqladmin has no interface for themes. `BeerCssTheme.install` changes three things of an `Admin`:

1. The Jinja environment looks for a template in the project, then in the theme, then in sqladmin.
2. The static files are searched in the same order.
3. The templates get `theme_config`, `theme_url` and `theme_text`.

`installation.py` is the only module that knows how sqladmin keeps these.

## The stylesheets

| File | What it is | Layer |
|---|---|---|
| `vendor/beercss.min.css` | Beer CSS, with a reset that leaves ordinary HTML alone | `beercss.*` |
| `tokens.css` | Beer CSS's tokens under the names of Tabler; buttons and fields as the browser draws them | `theme` |
| `tabler-compat.css` | Class names of Tabler and Bootstrap | `compat`, `compat-utilities` |
| `sqladmin-compat.css` | More of them, which only sqladmin uses | `compat`, `compat-utilities` |
| `shell.css` | The top bar, the drawer, the login and the error page | `admin` |
| `parts.css` | Buttons, cards, tables, menus, dialogs, messages in Material Design | `admin` |
| `fields.css` | Outlined text fields, checkboxes, switches | `admin` |
| `vendor/symbols.min.css` | The names of the icons | `theme`, their pictures none |
| `widgets-compat.css` | Select2, flatpickr, TinyMCE, the JSON editor | none |
| `sqladmin-widgets.css` | sqladmin's `main.css`, CKEditor 5, TinyMCE 6, Quill, Summernote | none |
| `widgets.css` | What Material Design changes in them | none |

From weak to strong the layers are `beercss`, `theme`, `compat`, `compat-utilities`, `admin`. The stylesheets of the widgets
are in no layer, so the rules for them are in none either and come last. In a form they are linked once more, after the stylesheets that
an editor brings along.

The colours of the options are a `<style>` in the page, after these files. Without options there is none.

## Beer CSS on pages that are not written for it

Beer CSS styles elements, not only classes: a `<button>` is a filled pill, and an `<input>` is styled only inside
`<div class="field">`. The pages of sqladmin and of its widgets have neither in mind.

- `frontend/src/beercss.css` puts Beer CSS into cascade layers when it is built, so that every other rule wins.
- `frontend/src/adapt.css` takes back what the reset does to links, lists and boxes.
- `frontend/build.mjs` gives `.row`, `.badge`, `.page` and `.tooltip` of Beer CSS the prefix `beer-`, because sqladmin has
  these names for something else. It also writes out selectors for parts of a name: `[class*=blur]` would reach
  `modal-blur`, and its rules are `!important`.
- `tokens.css` gives fields, and the buttons of dialogs, menus and widgets, the style of the browser again. From there on,
  the files for the class names style those with a class.

The label of a field moves onto its frame with `:has()`: only labels that belong to a field with a frame do.
