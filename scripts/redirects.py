from html import escape
from pathlib import Path

site = Path("site")
base = "https://amirghanavati.github.io/go-knowledge-base/"
prefix = "en/"
lessons = ['networking-and-backend-fundamentals.md', 'project-2.md', 'data-structures-and-functions.md', 'echo.md', 'websocket.md', 'errors.md', 'gin.md', 'introduction.md', 'testing.md', 'pointers-and-structs.md', 'microservices.md', 'project-1.md', 'getting-to-know-go.md', 'databases-and-gorm.md', 'toward-larger-projects.md', 'concurrency.md']

for name in lessons + ["index.md"]:
    slug = name.removesuffix(".md") + "/"
    destination = base + (slug if name != "index.md" else "")
    old = site / prefix / (slug if name != "index.md" else "")
    old.mkdir(parents=True, exist_ok=True)
    target = escape(destination, quote=True)
    (old / "index.html").write_text(f'<!doctype html><meta charset="utf-8"><link rel="canonical" href="{target}"><meta http-equiv="refresh" content="0; url={target}"><a href="{target}">Open documentation</a><script>location.replace("{target}" + location.search + location.hash)</script>')
