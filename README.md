# sqladmin-beercss

[![CI](https://github.com/Uno-Takashi/sqladmin-beercss/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Uno-Takashi/sqladmin-beercss/actions/workflows/ci.yml?query=branch%3Amain)
[![PyPI](https://img.shields.io/pypi/v/sqladmin-beercss)](https://pypi.org/project/sqladmin-beercss/)
[![Coverage](https://img.shields.io/endpoint?url=https://uno-takashi.github.io/sqladmin-beercss/coverage/badge.json)](https://uno-takashi.github.io/sqladmin-beercss/coverage/)

A theme for [sqladmin](https://github.com/smithyhq/sqladmin), the admin for SQLAlchemy models in FastAPI and Starlette
applications, in Material Design 3. It is built on [Beer CSS](https://www.beercss.com).

**Works in Chrome, Firefox and Safari.** The browser tests run in the engines of all three.

![A list with filters and a menu](docs/images/list.png)

**[Look at the preview](https://uno-takashi.github.io/sqladmin-beercss/)**: the example as static pages, in seven
languages, light and dark. Saving and running actions need a server, so they do nothing there.

- **One line.** `BeerCssTheme().install(admin)`. Views, forms, actions, login and permissions stay as they are.
- **One colour is enough.** The light and the dark scheme are computed from it, and text on them is always readable.
- **Light and dark.** The page follows the system, and each user can choose. It has its colours before it is drawn.
- **Every field and editor.** Also Select2, flatpickr, CKEditor 5, TinyMCE, Quill, Summernote and the JSON editor.
- **4266 icons.** Material Symbols by name, also for your views. Font Awesome still works.
- **Your files still win.** Templates and static files of your project replace those of the theme.
- **sqladmin only.** No other Python dependency, no Node.js, and no style or font of the theme from another server.

## Installation

```bash
pip install sqladmin-beercss
```

Install the theme on the admin:

```python
from fastapi import FastAPI
from sqladmin import Admin, ModelView

from sqladmin_beercss import BeerCssTheme

app = FastAPI()
admin = BeerCssTheme().install(Admin(app, engine, title="Bookshop"))


class BookAdmin(ModelView, model=Book):
    icon = "symbol symbol-menu_book"
    column_list = [Book.id, Book.title]


admin.add_view(BookAdmin)
```

That is all. The colours are options:

```python
theme = BeerCssTheme(accent="teal", base="slate", radius="0.5rem")
```

The 26 colours of Tailwind CSS have names, and `#0f766e`, `rgb()`, `hsl()` and `oklch()` work too.

![A form in dark mode](docs/images/form-dark.png)

![The text editors](docs/images/editors.png)

## Documentation

- [Installation](docs/installation.md): requirements, several admins, own templates and styles
- [Options](docs/options.md): colours, corners, colour scheme, icons
- [How it works](docs/stylesheets.md): the stylesheets and their order
- [Shared files](docs/shared-files.md): the four files that other themes use too
- [Limits](docs/limits.md): what looks different or is not included
- [Development](docs/development.md): the Dev Container, tests, architecture, releases
- [Changelog](CHANGELOG.md)

## Licence

MIT. Beer CSS, Material Symbols and the colour scales of Tailwind CSS are included; see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). This project is not connected with Beer CSS, Google or sqladmin.
