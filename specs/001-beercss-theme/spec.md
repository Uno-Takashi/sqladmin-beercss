# Feature Specification: Beer CSS theme for sqladmin

**Created**: 2026-12-27 | **Status**: Accepted

sqladmin draws its pages for Tabler. This package gives them the look of Material Design 3 with Beer CSS. It is switched
on like [sqladmin-oat](https://github.com/Uno-Takashi/sqladmin-oat) and looks like
[starlette-admin-beercss](https://github.com/Uno-Takashi/starlette-admin-beercss).

## User Scenarios

### 1. The new look with one line (P1)

A developer installs the theme on the `Admin`, and every page has the new look.

1. **Given** an application with an `Admin`, **When** the theme is installed on it, **Then** login, index, list, details,
   create, edit, own views and error pages have the new look and keep working.
2. **Given** a subclass of `Admin`, an authentication or authorization backend, a `base_url`, languages, or several
   admins, **When** the theme is installed, **Then** all of them work as before, and each admin can have its own options
   or no theme.
3. **Given** a project that overrides templates or static files of sqladmin, **When** the theme is installed, **Then** the
   files of the project still win.
4. **Given** an admin that has a theme, also one of another design, **When** a theme is installed, **Then** an error says
   so.

### 2. Every page and field, light and dark (P1)

1. **Given** a system in dark mode, **When** a page opens, **Then** it is dark from the first paint. A choice in the menu
   wins over the system and is remembered.
2. **Given** any form field, dialog, filter, action or editor of sqladmin, **When** it is used in Chromium, Firefox or
   WebKit, **Then** it works and can be read in both modes.
3. **Given** a phone, **When** a page opens, **Then** the menu is behind a button, and only tables scroll sideways.

### 3. Own colours (P2)

1. **Given** one accent colour, **When** a page opens, **Then** the light and the dark scheme follow from it and all text
   is readable.
2. **Given** a value that is no colour, **When** the theme is made, **Then** an error names it.

### 4. Icons (P2)

1. **Given** a view with `icon = "symbol symbol-book"`, **When** the menu shows, **Then** it has that Material Symbol.
2. **Given** a view that names an icon of Font Awesome, **When** the menu shows, **Then** it still has that icon.
3. **Given** the icons that sqladmin writes itself, **When** a page opens, **Then** they are Material Symbols.

## Success Criteria

- Switching on needs no more than two changed lines.
- Every page, field, dialog and editor of sqladmin 0.34 was looked at in light and dark mode in Chromium, Firefox and
  WebKit.
- axe reports no rule that it does not also report for sqladmin's own look.
- Every class name in sqladmin's templates and Python code has a style or is known to need none.
- The wheel works in an empty project without Node.js.

## Out of Scope

New features for sqladmin, right-to-left languages (sqladmin has none), and sqladmin's links when one application has
several admins.
