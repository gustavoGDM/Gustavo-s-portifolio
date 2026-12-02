"""Build, validate and preview the project using only Python's standard library."""
import argparse
import functools
import shutil
from render import render
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[1]
BASE = "/Gustavo-s-portifolio/"
ADDRESS = "https://gustavogdm.github.io" + BASE
OUTPUT = ROOT / "dist" / BASE.strip("/")
FILES = ("index.html", "style.css", "assets/relief.webp", "assets/project-experience.pdf",
         "assets/share.png", "assets/icon.png", "filter.js")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            target = attrs["id"]
            if target in self.targets:
                raise ValueError(f"Duplicate id: {target}")
            self.targets.add(target)
        self.links.extend(attrs[key] for key in ("href", "src") if key in attrs)


def validate():
    page = Page()
    page.feed((OUTPUT / "index.html").read_text(encoding="utf-8"))
    for link in page.links:
        if link.startswith("#"):
            if link[1:] not in page.targets:
                raise ValueError(f"Missing section: {link}")
        elif not urlsplit(link).scheme:
            resolved = urlsplit(urljoin(ADDRESS, link)).path
            if link.startswith("/") or not resolved.startswith(BASE) or resolved[len(BASE):] not in FILES:
                raise ValueError(f"Broken project-relative URL: {link}")
    required = {ADDRESS, "mailto:gustavodiasmiguel@gmail.com",
                "https://www.linkedin.com/in/gustavo-dias-miguel/",
                "./assets/project-experience.pdf"}
    if required.difference(page.links):
        raise ValueError(f"Missing expected links: {required.difference(page.links)}")
    if not (OUTPUT / "assets/project-experience.pdf").read_bytes().startswith(b"%PDF-"):
        raise ValueError("Invalid PDF header")


def build():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    extras = [p for p in OUTPUT.rglob("*") if p.is_file() and p.relative_to(OUTPUT).as_posix() not in FILES]
    if extras:
        raise ValueError(f"Remove unexpected output files before building: {extras}")
    for name in FILES:
        target = OUTPUT / name
        target.parent.mkdir(parents=True, exist_ok=True)
        source = ROOT / "site" / name
        if name == "index.html":
            target.write_text(render(source.read_text(encoding="utf-8")), encoding="utf-8")
        else:
            shutil.copyfile(source, target)
    validate()
    print(f"Verified {len(FILES)} production files in {OUTPUT}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["build", "preview"])
    parser.add_argument("--port", type=int, default=8176)
    args = parser.parse_args()
    build()
    if args.command == "preview":
        handler = functools.partial(SimpleHTTPRequestHandler, directory=ROOT / "dist")
        with ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
            print(f"http://127.0.0.1:{args.port}{BASE}", flush=True)
            server.serve_forever()
