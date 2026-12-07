
#!/usr/bin/env python3
"""Post-build smoke checks for the generated static site."""

from pathlib import Path
import re
import sys

site = Path("_site")
errors = []

required_files = [
    "index.html",
    "robots.txt",
    "sitemap.xml",
    "about/index.html",
    "articles/index.html",
]

for name in required_files:
    if not (site / name).is_file():
        errors.append(f"Missing generated file: {name}")

sitemap_path = site / "sitemap.xml"
xml = (
    sitemap_path.read_text(encoding="utf-8")
    if sitemap_path.exists()
    else ""
)

if "https://reasonedfaith.blog/" not in xml:
    errors.append("Sitemap does not contain the canonical site URL")

urls = re.findall(r"<loc>(.*?)</loc>", xml)

if len(urls) != len(set(urls)):
    errors.append("Duplicate URLs found in sitemap")

html_files = list(site.rglob("*.html"))

for file in html_files:
    data = file.read_text(
        encoding="utf-8",
        errors="replace"
    )

    if "<title>" not in data:
        errors.append(f"Missing title: {file}")

    if 'name="description"' not in data:
        errors.append(f"Missing meta description: {file}")

if errors:
    print("SITE CHECK FAILED")
    for error in errors:
        print("- " + error)
    sys.exit(1)

print(
    f"SITE CHECK PASSED: {len(html_files)} HTML pages; "
    f"{len(urls)} sitemap URLs"
)
