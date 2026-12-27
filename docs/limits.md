# Limits

## What still looks different from Material Design

| | Why |
|---|---|
| Switches, tables of permissions and the JSON editor have their label above, not on a frame | They have no frame, or a dark bar |
| The names of a relation with several values are in brackets, without a comma | The markup of sqladmin |
| Icons of Font Awesome, which a view can still use, are filled, and Material Symbols are lines | Two sets of icons |
| The bar of the JSON editor is dark in light mode | Its icons are white pictures |
| Tooltips and calendars open without the motion of Material Design | They belong to Tabler and flatpickr |
| The chosen lines in a field with several choices are grey in Safari | It does not let a page change them |

## What is not included

| Not included | Instead |
|---|---|
| Class names of Tabler and Bootstrap that sqladmin does not use itself | Classes of Beer CSS, or an own stylesheet |
| A colour for every name of Tabler on a `badge` | `bg-primary`, `bg-success`, `bg-danger`, `text-bg-primary`, `text-bg-success`, `text-bg-warning` and `text-bg-danger` have one. The others, such as `bg-green`, are shown as a grey badge |
| Languages that are written from right to left | sqladmin has none and never sets `dir`. Not tested |
| A strict Content Security Policy | sqladmin itself has scripts and styles in its pages |

The font of the icons has 464 kB. Browsers load it once and keep it.

## What comes from sqladmin

These are the same with its own look:

- **Several admins in one application.** The links inside the pages of the second admin lead to the first one
  ([smithyhq/sqladmin#738](https://github.com/smithyhq/sqladmin/issues/738)). Each admin has its own theme, and the files
  of the theme come from the right one.
- The page says `lang="en"` in every language. The theme corrects this with a script.
- Some texts have no translation, such as those of the filters with an operation.
- The editors are loaded from a CDN, and TinyMCE wants a key.
- The fields for a date with a time show a single digit for the seconds.
- axe finds faults in the markup of lists, forms and widgets, such as buttons and fields without a name. The tests make
  sure that the theme adds none. What sqladmin's own look adds to them, such as weak contrasts, is gone.

Browsers older than those in [Installation](installation.md#requirements) are not supported.
