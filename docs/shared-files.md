# Shared files

Four stylesheets style the markup of sqladmin without Tabler's stylesheet. They know nothing of Beer CSS: all their
values are `--tblr-*` tokens, which `tokens.css` defines. What only Beer CSS needs is in `parts.css`, `fields.css` and `widgets.css`. Tests keep this
up: no other variable may be read, every one that is read needs a value, no colour is written down, and each class name is
in one of the two `compat` files.

| File | The same in |
|---|---|
| `sqladmin-compat.css`, `sqladmin-widgets.css` | [sqladmin-oat](https://github.com/Uno-Takashi/sqladmin-oat), [sqladmin-basecoat](https://github.com/Uno-Takashi/sqladmin-basecoat), [sqladmin-beercss](https://github.com/Uno-Takashi/sqladmin-beercss) |
| `tabler-compat.css`, `widgets-compat.css` | These three, and [starlette-admin-oat](https://github.com/Uno-Takashi/starlette-admin-oat), [starlette-admin-basecoat](https://github.com/Uno-Takashi/starlette-admin-basecoat), [starlette-admin-beercss](https://github.com/Uno-Takashi/starlette-admin-beercss) |

They have rules that only one of these needs. Whoever changes a file changes it in every repository.

## What a theme has to bring along

This is what the files expect from the library below them, and Beer CSS does not have:

| Expected | Where it is here |
|---|---|
| `button` and `input` without a style of the library | `all: revert` in `tokens.css` |
| `box-sizing: border-box` on every element, also after `revert` | `tokens.css` |
| Tables with collapsed borders, or `.table-bordered` has double lines | `parts.css` |
| `[hidden]` wins over `display` | `tokens.css` |
| No library rule that is `!important` on a part of a class name | `frontend/build.mjs` |
