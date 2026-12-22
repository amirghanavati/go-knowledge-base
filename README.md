# Go Knowledge Base

Go lessons and worked exercises in English and Persian.

[English documentation](https://amirghanavati.github.io/go-knowledge-base/en/) · [مستندات فارسی](https://amirghanavati.github.io/go-knowledge-base/fa/) · [Go exercises](https://amirghanavati.github.io/go-knowledge-base/en/go-projects/) · [Central website](https://amirghanavati.github.io/)

Start with [English](docs/en/index.md) or [فارسی](docs/fa/index.md).

Add topics to the English and Persian navigation in `zensical.toml`. Writing status and learning progress use the topic path without the language prefix or Markdown extension.

## Local preview

```sh
python3 -m pip install zensical==0.1.3
zensical build --clean --strict
zensical serve
```

The documentation workflow deploys pushes to `main` through GitHub Pages.
