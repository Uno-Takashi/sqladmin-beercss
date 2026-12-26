"""The example as static pages, to look at the theme without a server.

    uv run python scripts/build_preview.py build/preview [--languages en ja] [--objects 3]

Open `index.html` of the folder in a browser. It leads to the pages in your language. The pages are real answers of the
admin. What needs a server, such as saving or running an action, says so. `preview/preview.js` answers the menus of
relations from what was stored here.
"""

import argparse
import hashlib
import json
import multiprocessing
import os
import posixpath
import re
import shutil
import sys
from collections import Counter, deque
from html import escape, unescape
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlencode, urljoin, urlsplit

HERE = Path(__file__).resolve().parent
SERVER = "http://testserver"
START = "/admin/"
# sqladmin's own first page is empty.
ENTRANCE = "/admin/book/list"
LOGIN = "/admin/login"
STATICS = "/admin/statics/"
MISSING = "#static-preview"
NOT_A_PAGE = re.compile(r"/admin/(?:statics/|login|logout|.+/(?:export|action|ajax)/|.+/(?:delete|import)$)")
FILE = re.compile(r"/admin/.+/(?:download|preview)/$")
OBJECT = re.compile(r"(/admin/[^/]+/(?:details|edit))/.+")
ADDRESS = re.compile(r'(\s(?:href|src|action|data-url)=")([^"]*)"')
LINK = re.compile(r'<a\s[^>]*?href="([^"#]*)"')
LOOKUP = re.compile(r"<select[^>]*\sdata-role=\"select2-ajax\"[^>]*>")
INDEX = """<!DOCTYPE html>
<html lang="en">
<meta charset="utf-8">
<title>Preview</title>
<script>
  const languages = LANGUAGES;
  const known = (tag) => languages.find((code) => code === tag.split('-')[0]);
  const found = navigator.languages.map((tag) => known(tag.toLowerCase())).find(Boolean) ?? languages[0];
  location.replace(`${found}/ENTRANCE`);
</script>
<noscript><meta http-equiv="refresh" content="0; url=FIRST/ENTRANCE"></noscript>
<a href="FIRST/ENTRANCE">Preview</a>
"""


def page_of(address: str) -> str:
    """Path and query of a page. Each language has a folder, so `lang` is not a part of it."""
    parts = urlsplit(address)
    query = urlencode([(name, value) for name, value in parse_qsl(parts.query) if name != "lang"])
    return f"{parts.path}?{query}" if query else parts.path


def file_of(page: str) -> str:
    """`/admin/book/list?page=2` is `admin/book/list/index-3f2a81c0.html`."""
    path, _, query = page.partition("?")
    suffix = f"-{hashlib.sha256(query.encode()).hexdigest()[:8]}" if query else ""
    return posixpath.join(unquote(path).strip("/"), f"index{suffix}.html")


class Builder:
    def __init__(self, out: Path, languages: list[str], objects: int) -> None:
        self.out = out
        self.languages = languages
        self.objects = objects

    def build(self) -> int:
        import sqladmin

        import sqladmin_beercss

        for package in (sqladmin, sqladmin_beercss):
            shutil.copytree(Path(package.__file__).parent / "statics", self.out / "statics", dirs_exist_ok=True)
        shutil.copytree(HERE / "preview", self.out / "statics/preview")
        self.write_index()
        with multiprocessing.get_context("spawn").Pool(min(len(self.languages), os.cpu_count() or 1, 4)) as pool:
            return sum(pool.map(self.build_language, self.languages, chunksize=1))

    def write_index(self) -> None:
        index = INDEX.replace("LANGUAGES", json.dumps(self.languages))
        index = index.replace("FIRST", self.languages[0]).replace("ENTRANCE", file_of(ENTRANCE))
        (self.out / "index.html").write_text(index, encoding="utf-8")

    def build_language(self, language: str) -> int:
        sys.path.insert(0, str(HERE.parent / "example"))
        from app import build_app
        from starlette.testclient import TestClient

        self.language = language
        self.pages: dict[str, str] = {}
        self.answers: dict[str, list[dict]] = {}
        self.client = TestClient(build_app(), base_url=SERVER, headers={"accept-language": language})
        self.pages[LOGIN] = self.client.get(LOGIN).text
        self.client.post(LOGIN, data={"username": "admin", "password": "admin"})
        self.crawl()
        for page, html in self.pages.items():
            self.write(file_of(page), self.rewrite(page, html))
        self.write("answers.js", f"window.PREVIEW = {json.dumps(self.answers, ensure_ascii=False)};\n")
        return len(self.pages)

    # Collecting

    def crawl(self) -> None:
        """Every page that can be reached, but only the first objects of each list."""
        seen: Counter[tuple[str, str]] = Counter()
        waiting = deque([START])
        known = {START}
        while waiting:
            page = waiting.popleft()
            response = self.client.get(page)
            if response.status_code != 200 or not response.headers["content-type"].startswith("text/html"):
                continue
            html = self.pages[page] = response.text
            for link in LINK.findall(html):
                target = page_of(urljoin(page, unescape(link)))
                if target not in known and self.is_wanted(target, page, seen):
                    known.add(target)
                    waiting.append(target)
            self.store_answers(html)

    def is_wanted(self, page: str, source: str, seen: Counter[tuple[str, str]]) -> bool:
        path, _, query = page.partition("?")
        if not path.startswith(START) or NOT_A_PAGE.match(path) or FILE.match(path):
            return False
        if query:  # A list that is sorted or filtered, but no combinations
            return source == path
        if found := OBJECT.match(path):
            if "?" in source:
                return False
            seen[source, found[1]] += 1
            return seen[source, found[1]] <= self.objects
        return True

    def store_answers(self, html: str) -> None:
        """All results that a single letter finds. The script searches in them."""
        for field in LOOKUP.findall(html):
            address, name = (unescape(re.search(rf'\s{key}="([^"]*)"', field)[1]) for key in ("data-url", "name"))
            key = f"{urlsplit(address).path}?name={name}"
            if key in self.answers:
                continue
            found: dict[str, dict] = {}
            for letter in "aeiou":
                results = self.client.get(address, params={"name": name, "term": letter}).json()["results"]
                found |= {result["id"]: result for result in results}
            self.answers[key] = list(found.values())

    # Writing

    def rewrite(self, page: str, html: str) -> str:
        """Relative addresses of files."""
        html = ADDRESS.sub(lambda match: f'{match[1]}{escape(self.target(page, unescape(match[2])))}"', html)
        return html.replace("</head>", f"{self.scripts(page)}\n</head>", 1)

    def target(self, source: str, address: str) -> str:
        if address.startswith(("#", "data:")):
            return address
        whole = urljoin(f"{SERVER}{source}", address)
        if not whole.startswith(f"{SERVER}/"):
            return address
        parts = urlsplit(whole)
        if parts.path.startswith(STATICS):
            return self.relative(source, f"../statics/{parts.path.removeprefix(STATICS)}")
        if parts.path.endswith("/ajax/lookup"):
            return parts.path
        if FILE.match(parts.path):
            return self.relative(source, self.copy_file(parts.path))
        language = dict(parse_qsl(parts.query)).get("lang")
        if language and language not in self.languages:
            return MISSING
        # Signing in and out are links between pages. The script stops every other form.
        page = {"/admin/logout": LOGIN, LOGIN: START}.get(parts.path, page_of(whole))
        if page not in self.pages:
            return MISSING
        folder = f"../{language}/" if language else ""
        return self.relative(source, f"{folder}{file_of(page)}")

    def copy_file(self, path: str) -> str:
        """The file of an object, under its own name."""
        response = self.client.get(path)
        name = re.search(r'filename="?([^";]+)', response.headers.get("content-disposition", "")) or [None, "file"]
        file = posixpath.join(path.strip("/"), name[1])
        target = self.out / self.language / file
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(response.content)
        return file

    def scripts(self, source: str) -> str:
        folder = self.relative(source, "../statics/preview")
        return (
            f'<link rel="stylesheet" href="{folder}/preview.css">\n'
            f'<script src="{self.relative(source, "answers.js")}"></script>\n'
            f'<script src="{folder}/preview.js"></script>'
        )

    @staticmethod
    def relative(source: str, target: str) -> str:
        return posixpath.relpath(target, posixpath.dirname(file_of(source)))

    def write(self, name: str, text: str) -> None:
        file = self.out / self.language / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8")


def main() -> None:
    from sqladmin.i18n import SUPPORTED_LOCALES

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out", type=Path)
    parser.add_argument("--languages", nargs="+", default=SUPPORTED_LOCALES, help="otherwise all of the example")
    parser.add_argument("--objects", type=int, default=3, help="how many objects of each list get their pages")
    options = parser.parse_args()
    out = options.out.resolve()
    if out.exists() and any(out.iterdir()) and not (out / "statics/preview").is_dir():
        parser.error(f"{out} is not empty, and not an earlier preview.")
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    count = Builder(out, options.languages, options.objects).build()
    print(f"{count} pages in {out}")


if __name__ == "__main__":
    main()
