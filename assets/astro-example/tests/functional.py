"""Ejecuta la composición base y una variante dentro de una copia descartable."""

import argparse
from contextlib import contextmanager
from functools import partial
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from threading import Thread
from urllib.parse import unquote, urlsplit
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parents[1]


class Document(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.ids = []
        self.sections = []
        self.links = []
        self.assets = []
        self.tags = []
        self.styles = []
        self.noindex = False
        self.feed(html)

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        self.tags.append(tag)
        if "id" in attrs:
            self.ids.append(attrs["id"])
            if tag == "section":
                self.sections.append(attrs["id"])
        if tag == "a":
            self.links.append(attrs["href"])
        if tag == "img":
            assert all(key in attrs for key in ("alt", "width", "height"))
            self.assets.append(attrs["src"])
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.assets.append(attrs["href"])
        if tag == "meta" and attrs.get("name") == "robots":
            self.noindex = attrs.get("content") == "noindex"

    def handle_data(self, data):
        if self.tags and self.tags[-1] == "style":
            self.styles.append(data)


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


@contextmanager
def serve(directory):
    handler = partial(QuietHandler, directory=str(directory))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = Thread(target=server.serve_forever)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}"
        finally:
            server.shutdown()
            thread.join()


def request(url):
    with urlopen(url, timeout=5) as response:
        assert response.status == 200, url
        return response.read()


@contextmanager
def reader(directory, files_only):
    if files_only:
        def read_file(url):
            path = directory / unquote(urlsplit(url).path).lstrip("/")
            if path.is_dir():
                path /= "index.html"
            return path.read_bytes()
        yield read_file
    else:
        with serve(directory) as origin:
            yield lambda url: request(origin + url)


def verify_output(project, base, sections, accent, *, files_only, has_menu_route=False):
    subprocess.run(
        ["npm", "run", "build"],
        cwd=project,
        env={**os.environ, "DEMO_BASE": base, "ASTRO_TELEMETRY_DISABLED": "1"},
        check=True,
    )
    dist = project / "dist"
    files = {path.relative_to(dist): path.read_bytes() for path in dist.rglob("*") if path.is_file()}
    suffixes = {path.suffix for path in files}
    assert {".html", ".png"} <= suffixes <= {".html", ".png", ".css"}, files.keys()
    html = files[Path("index.html")]
    doc = Document(html.decode())
    assert doc.sections == sections, doc.sections
    assert len(doc.ids) == len(set(doc.ids))
    assert {"header", "nav", "main", "footer"} <= set(doc.tags)
    assert doc.tags.count("h1") == 1 and doc.noindex
    assert "script" not in doc.tags
    assert ("details" in doc.tags) == ("preguntas" in sections)
    assert all(link.startswith("#") and link[1:] in doc.ids for link in doc.links), doc.links
    assert doc.links.count("#horarios") == 2
    assert base + "muestra.png" in doc.assets

    public_root = project / "http"
    public_site = public_root / base.lstrip("/")
    public_site.parent.mkdir(exist_ok=True, parents=True)
    shutil.copytree(dist, public_site, dirs_exist_ok=True)
    with reader(public_root, files_only) as read:
        assert read(base) == html
        for asset in doc.assets:
            assert asset.startswith(base), asset
            read(asset)
        css = "".join(doc.styles) + "".join(
            read(asset).decode() for asset in doc.assets if asset.endswith(".css")
        )
        assert "--accent:" + accent in css.replace(" ", ""), css
        if has_menu_route:
            menu_html = read(base + "carta/")
            menu_doc = Document(menu_html.decode())
            assert menu_doc.sections == ["carta"] and menu_doc.noindex
            assert b"Pasta con tomate" in menu_html
    return files


def run():
    parser = argparse.ArgumentParser()
    parser.add_argument("--files-only", action="store_true", help="Comprueba archivos sin abrir un socket HTTP")
    files_only = parser.parse_args().files_only
    with TemporaryDirectory(prefix=".functional-", dir=ROOT) as directory:
        project = Path(directory)
        for name in ("src", "public"):
            shutil.copytree(ROOT / name, project / name)
        for name in ("package.json", "astro.config.mjs"):
            shutil.copy2(ROOT / name, project / name)
        (project / "node_modules").symlink_to(ROOT / "node_modules", target_is_directory=True)

        sections = ["carta", "horarios", "reservas", "preguntas"]
        baseline = verify_output(project, "/", sections, "#17446a", files_only=files_only)
        assert verify_output(project, "/", sections, "#17446a", files_only=files_only) == baseline

        page = project / "src/pages/index.astro"
        lines = page.read_text().splitlines(keepends=True)
        menu = next(index for index, line in enumerate(lines) if line.lstrip().startswith("<FoodMenu "))
        hours = next(index for index, line in enumerate(lines) if line.lstrip().startswith("<OpeningHours "))
        lines[menu], lines[hours] = lines[hours], lines[menu]
        page.write_text("".join(line for line in lines if not any(
            pattern in line for pattern in ("import Faq ", "'#preguntas'", "<Faq ")
        )).replace("import { menu, hours, questions }", "import { menu, hours }"))

        styles = project / "src/styles/identity.css"
        styles.write_text(styles.read_text().replace("#17446a", "#385285"))
        (page.parent / "carta.astro").write_text(
            """---
import SiteLayout from '../layouts/SiteLayout.astro';
import FoodMenu from '../components/FoodMenu.astro';
import { menu } from '../content/landing';
---
<SiteLayout title="Carta de muestra" description="Ruta de prueba para la carta.">
  <h1>Carta de muestra</h1>
  <FoodMenu id="carta" title="Platos" groups={menu} />
</SiteLayout>
"""
        )
        verify_output(
            project, "/demo/", ["horarios", "carta", "reservas"], "#385285", files_only=files_only, has_menu_route=True
        )
    print("Composición, recompilación, identidad y enlaces verificados.")
    print("Comprobación por archivos" if files_only else "Servicio HTTP estático verificado")


if __name__ == "__main__":
    run()
