# Shared files

Four stylesheets know nothing of Beer CSS. They read only variables that start with `--tblr-`, and `tokens.css` is the
only file that gives these a value.

| File | From | Also in |
|---|---|---|
| `tabler-compat.css` | [starlette-admin-oat](https://github.com/Uno-Takashi/starlette-admin-oat) | The themes for starlette-admin |
| `widgets-compat.css` | starlette-admin-oat | The themes for starlette-admin |
| `sqladmin-compat.css` | [sqladmin-oat](https://github.com/Uno-Takashi/sqladmin-oat) | The other themes for sqladmin |
| `sqladmin-widgets.css` | sqladmin-oat | The other themes for sqladmin |

Tests keep this up: no other variable may be read, every one that is read has a value, no colour is written down, and
each class name is in one of the files only.

## Changes to the shared files

None. The files are the same as in starlette-admin-oat and sqladmin-oat on 2026-12-27. What only this design needs is in
`parts.css`, `fields.css` and `widgets.css`.

## What a theme has to bring along

This is what the files expect from the library below them, and Beer CSS does not have:

| Expected | Where it is here |
|---|---|
| `button` and `input` without a style of the library | `all: revert` in `tokens.css` |
| `box-sizing: border-box` on every element, also after `revert` | `tokens.css` |
| Tables with collapsed borders, or `.table-bordered` has double lines | `parts.css` |
| `[hidden]` wins over `display` | `tokens.css` |
| No library rule that is `!important` on a part of a class name | `frontend/build.mjs` |
