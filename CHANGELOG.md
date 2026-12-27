# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/), the versions follow
[Semantic Versioning](https://semver.org/). Only a major version changes what the
[public interface](https://github.com/Uno-Takashi/sqladmin-beercss/blob/main/specs/001-beercss-theme/contracts/public-api.md) promises.

## 1.0.0 (2026-12-27)

- The links and buttons on the page of a record can be clicked. A closed dialog was above them, so only the keyboard worked
- Light and Dark work in a browser that refuses to store the choice
- A page to which one goes back has the colour scheme and the menu that were chosen since. The buttons for the colour scheme also
  follow a choice in another window
- The menu only remembers the categories that somebody opened, not the one of the open page
- On a phone, the menu takes the focus when it opens, and it closes by a click on a link, by a click beside it and when
  the Tab key goes on to the page
- A page on paper is as wide as the paper: the menu had left an empty margin. A dark page is printed in the light colours
- With the contrast themes of Windows, switches, small arrows, the search field, the focus of a field, the
  current entry of the menu, the number of the page and what is chosen in a list or a calendar can be seen, and open menus,
  dialogs and messages have an edge
- The link to skip the navigation, the first stop of the Tab key, is no longer behind the top bar
- An own subclass of `Admin` that puts its loader for templates around that of sqladmin has the theme too. An admin without the
  templates of sqladmin is a `ThemeError`
- The page to edit a record is no longer called "New ..." when a project has a copy of `edit.html`, and an own page of a
  `ModelView` keeps its title
- In windows of 769 to about 1100 pixels, nothing above or below a list sticks out of its card or lies under the filters
- A screen reader says that "prev" and "next" are disabled when there is no such page
- The menus and dialogs of TinyMCE and the dialogs of the JSON editor have the colours of the theme, so they are dark in dark
  mode. The page behind a dialog of TinyMCE is darker, no longer white
- The title of a dialog of the JSON editor no longer covers the first line, and its close button can be seen
- The text in the search field of the JSON editor can be read in the light scheme
- The dialogs of Summernote look like the others: the main button is filled, the sign to close them is small, and there is no
  second frame
- The icons of CKEditor have their own size again, so the arrows of its lists are small
- The focus on the button that closes a dialog or a message can be seen
- The focus in the search field and in the path of the JSON editor can be seen
- Buttons of TinyMCE that cannot be used, such as "Undo" in an own toolbar, look disabled
- The text of a button under the pointer can be read well enough with every accent
- In own pages, a `badge` with `bg-success`, `bg-danger`, `text-bg-success`, `text-bg-warning` or `text-bg-danger` has the colour
  of its name, and `text-white` on a background of your own is white
- A title that is too long ends with dots, and the buttons below a form are no longer wider than a small phone
- A wrong number in a colour, a word that is no colour, `None` and other wrong types in `tokens` raise a `ThemeError`. The same
  for an accent such as `oklch(1.2.3 0.2 200)`, and a dark, strong one such as `oklch(0.1 0.4 30)` works
- The arrow between the parts of the path above a title has the same space at both sides
- An error about an option says which one it is, such as `tokens['light']['card']: 'blu' is not a CSS colour.`
- Python 3.15 is supported

## 0.1.0 (2026-12-26)

The first version.

- Theme for all pages of sqladmin 0.34 in Material Design 3, on Beer CSS 5, light and dark
- `BeerCssTheme(...).install(admin)` for one or several admins. Templates and static files of the project still win
- Both colour schemes are computed from one accent colour. More options for the base colour, the corners, single tokens and
  a fixed colour scheme
- All fields, filters, dialogs and editors, and the languages of sqladmin
- Material Symbols, also for the menu of an application
- Python 3.10 to 3.14
- Chrome, Firefox and Safari
