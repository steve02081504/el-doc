"""Derive reading routes from the authored navigation before API expansion."""

import json
from pathlib import Path


def page_url(source):
    path = Path(source)
    if path.name == "index.md":
        return "" if path.parent == Path(".") else path.parent.as_posix() + "/"
    return path.with_suffix("").as_posix() + "/"


def learning_groups(nav):
    groups = {}
    for section in nav:
        if "入门" in section:
            groups["入门"] = [page_url(path) for item in section["入门"] for path in item.values()
                            if path == "getting-started.md" or path.startswith("beginner/")]
        for item in section.get("实战", []):
            for name, entries in item.items():
                if isinstance(entries, list):
                    groups[name] = [page_url(path) for entry in entries for path in entry.values()]
    return groups


def write_page_list(docs_dir, site_dir, groups):
    root = Path(docs_dir)
    pages = sorted(page_url(path.relative_to(root)) for path in root.rglob("*.md")
                   if not path.is_relative_to(root / "stdlib/api")
                   and path.relative_to(root).as_posix() not in {
                       "404.md", "index.md", "tutorials/index.md", "stdlib/documentation-comments.md"
                   })
    assets = Path(site_dir) / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    for name, data in (("random-pages", pages), ("learning-groups", groups)):
        (assets / f"{name}.json").write_text(
            json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
