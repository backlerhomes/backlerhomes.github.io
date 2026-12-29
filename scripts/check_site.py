"""Check the generated preview using only the Python standard library."""
from html.parser import HTMLParser
from hashlib import sha256
from pathlib import Path
import re

root = Path("public")
html = (root / "index.html").read_text()
assert not (root / "CNAME").exists()
assert "Backler Homes" in html and "var(--siding" in html
stylesheet = re.search(r'href="?/([^" >]+[.]css)', html)[1]
css = (root / stylesheet).read_text()
assert "#draft:checked" in css
paints = re.findall(r'id="?paint-(\d+)', html)
assert len(paints) >= 2
for paint in paints:
    assert f"#paint-{paint}:checked" in html
print(f"Checked preview and {len(paints)} siding choices")
assert "Transform Your Space Today" in html
assert "https://backlerhomes.com/#" in html
assert "#classic:checked" in css
for asset in ["images/interior.jpg", "fonts/montserrat.woff2",
              "fonts/playfair-display.woff2", "fonts/source-sans-pro.woff2"]:
    source = Path("assets") / asset
    name, extension = asset.rsplit(".", 1)
    data = source.read_bytes()
    path = f"{name}.{sha256(data).hexdigest()}.{extension}"
    assert f"/{path}" in css and (root / path).read_bytes() == data, asset


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = set()
        self.ids = set()
        self.posts = []
        self.dates = []
        self.quotes = 0
        self.photos = 0
        self.originals = 0
        self.sliders = []
        self.anchors = set()
        self.noindex = False
        markup = path.read_text()
        assert "ZgotmplZ" not in markup, path
        self.feed(markup)
        self.close()
        assert self.noindex, path
        assert self.anchors <= self.ids, (path, self.anchors - self.ids)
        if self.sliders:
            assert all(note in self.ids for note in self.sliders), path
            assert any(link.startswith("/comparisons.") and link.endswith(".js")
                       for link in self.links), path

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        url = attrs.get("src") or attrs.get("href", "")
        if "id" in attrs:
            assert attrs["id"] not in self.ids, attrs["id"]
            self.ids.add(attrs["id"])
        if tag == "meta" and attrs.get("name") == "robots":
            self.noindex = "noindex" in attrs["content"].split(",")
        if tag == "input" and attrs.get("type") == "range":
            self.sliders.append(attrs["aria-describedby"])
        if tag == "a" and url.startswith("#"):
            self.anchors.add(url[1:])
        if "#photo-" in url:
            self.posts.append(url)
        if tag == "time":
            self.dates.append(attrs["datetime"])
        if tag == "blockquote":
            self.quotes += 1
        if url.startswith("/"):
            self.links.add(url.partition("#")[0])
        if tag == "img" and url:
            assert attrs.get("alt"), url
        if tag == "a" and url.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            self.originals += 1
        if tag == "figure":
            self.photos += 1


pages = {}
for path in root.rglob("index.html"):
    url = "/" + path.relative_to(root).as_posix().removesuffix("index.html")
    pages[url] = Page(path)
    for link in pages[url].links:
        target = root / link.lstrip("/")
        if link.endswith("/"):
            target /= "index.html"
        assert target.is_file(), (url, link)

projects = {url for url in pages if re.fullmatch("/projects/[^/]+/", url)}
rooms = {url for url in pages if re.fullmatch("/renovations/[^/]+/", url)}
assert projects and projects <= pages["/projects/"].links
assert rooms and all(room in pages["/renovations/"].links for room in rooms if pages[room].links & projects)
for project in projects:
    page = pages[project]
    assert page.photos and page.photos == page.originals, project
    assert page.links & rooms, project
    assert page.links & rooms == {room for room in rooms if project in pages[room].links}, project
print(f"Checked {len(pages)} pages, {len(projects)} projects and {len(rooms)} renovation categories")

home = pages["/"]
assert home.posts and home.quotes
for url, page in pages.items():
    if page.posts:
        assert len(page.dates) == len(page.posts)
        assert page.dates == sorted(page.dates, reverse=True)
        for post in page.posts:
            project, anchor = post.split("#")
            assert project in projects and anchor in pages[project].ids, post
    if url in projects:
        assert page.posts == [link for link in home.posts if link.startswith(url)], url
assert sum(pages[p].quotes for p in projects) == home.quotes
assert "Fictional testimonials" in html and "Simulated social feed" in html
print(f"Checked {home.quotes} sample testimonials and {len(home.posts)} photo links")

for project in projects:
    if pages[project].sliders:
        markup = (root / project.lstrip("/") / "index.html").read_text()
        assert "Enlarge after photo" in markup, project
        if "Example design study" in markup:
            assert "AI-generated before view" in markup, project

slides = re.findall(r'<article class="?comparison-slide"?>(.*?)</article>', html, re.S)
compared = set()
for slide in slides:
    assert re.search(r'type="?range', slide)
    project = re.search(r'href="?(/projects/[^/]+/)"?>View project gallery', slide)[1]
    assert project in projects and project not in compared
    assert any(link.startswith("/comparisons/") and link in slide for link in pages[project].links)
    compared.add(project)
assert compared == {url for url in projects if pages[url].sliders}
assert len(home.sliders) == len(compared) > 0
print(f"Checked {len(slides)} homepage comparisons")
