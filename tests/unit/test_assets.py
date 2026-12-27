"""What frontend/build.mjs puts into the package."""

import json
import re
from pathlib import Path

import sqladmin

import sqladmin_beercss

ROOT = Path(__file__).parents[2]
STATICS = Path(sqladmin_beercss.__file__).parent / "statics/sqladmin_beercss"
STYLES = sorted(STATICS.rglob("*.css"))


def read(name: str) -> str:
    return (STATICS / name).read_text(encoding="utf-8")


def names_of_core() -> dict[str, str]:
    return json.loads((ROOT / "frontend/core-icons.json").read_text(encoding="utf-8"))


def test_no_stylesheet_links_to_a_server():
    addresses = re.compile(r"url\(\s*[\"']?(?:https?:)?//")
    assert STYLES
    assert not [file.name for file in STYLES if addresses.search(file.read_text(encoding="utf-8"))]


def test_every_linked_file_exists():
    for file in STYLES:
        for address in re.findall(r"url\(\s*[\"']?(?!data:)([^\"')]+)", file.read_text(encoding="utf-8")):
            assert (file.parent / address).is_file(), f"{file.name}: {address}"


def test_every_icon_that_is_used_is_there():
    templates = (Path(sqladmin_beercss.__file__).parent / "templates").rglob("*.html")
    files = [*templates, *(ROOT / "example").glob("*.py"), ROOT / "README.md", ROOT / "docs/options.md"]
    used = {name for file in files for name in re.findall(r"symbol (symbol-\w+)", file.read_text(encoding="utf-8"))}
    assert used
    assert used <= set(re.findall(r"\.(symbol-\w+)\{--symbol:", read("css/vendor/symbols.min.css")))


def test_the_names_that_sqladmin_uses_are_free():
    """`.row` is a row of Bootstrap's grid in sqladmin, not one of Beer CSS."""
    css = read("css/vendor/beercss.min.css")
    assert ".beer-row" in css
    assert not re.findall(r"\.(?:badge|page|row|tooltip)(?![\w-])", css)


def test_every_icon_of_sqladmin_has_one_of_material_symbols():
    core = Path(sqladmin.__file__).parent
    files = [*core.rglob("*.html"), *core.rglob("*.py"), *(core / "statics/js").glob("main.js")]
    used = {name for file in files for name in re.findall(r"\bfa-[a-z][\w-]*", file.read_text(encoding="utf-8"))}
    style_size_and_examples = {"fa-solid", "fa-2x", "fa-user", "fa-chart-line"}
    assert used - style_size_and_examples == names_of_core().keys()
    written = dict(re.findall(r'\.(fa-[\w-]+)\{--symbol:"(\w+)"\}', read("css/vendor/symbols.min.css")))
    assert written == names_of_core()


def test_the_notices_name_the_versions():
    packages = json.loads((ROOT / "frontend/package.json").read_text(encoding="utf-8"))["devDependencies"]
    notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
    names = {"beercss": "Beer CSS", "@material-symbols/svg-400": "Material Symbols", "tailwindcss": "Tailwind CSS"}
    assert set(re.findall(r"^## (.+)$", notices, re.M)) == {f"{name} {packages[key]}" for key, name in names.items()}


def test_beer_css_asks_for_whole_class_names():
    """`[class*=blur]` is meant for `.small-blur`, but `modal-blur` and `ck-blurred` have it too."""
    parts = re.findall(r"\[class\*=[^\]]+\]", read("css/vendor/beercss.min.css"))
    assert set(parts) == {"[class*=fa-]"}
