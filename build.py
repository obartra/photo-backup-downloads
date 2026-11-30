"""Render the five static Pages routes using only the Python standard library."""

import argparse
import html
import json
import re
from pathlib import Path
from string import Template

ROOT = Path(__file__).parent
SITE = "https://obartra.github.io/photo-backup-downloads/"
GITHUB = "https://github.com/obartra/photo-backup-downloads/releases/"
ROUTES = {"en-US": "", "ca-ES": "ca/", "es-ES": "es/", "fr-FR": "fr/", "pt-BR": "pt-br/"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the generated pages need updating.")
    args = parser.parse_args()
    template = Template((ROOT / "src/page.html").read_text(encoding="utf-8"))
    release = json.loads((ROOT / "src/release.json").read_text(encoding="utf-8"))
    version = release["version"]
    tag = release["tag"]
    if not re.fullmatch(r"\d+\.\d+\.\d+", version) or tag not in {f"v{version}", f"preview-{version}"}:
        raise ValueError("The release tag must match the configured version.")
    if release["asset"] not in {"Photo-Backup-Windows-x64.zip", f"Photo-Backup-{version}-Windows-x64.zip"} or not isinstance(release["size"], int) or release["size"] < 1:
        raise ValueError("Invalid installer name or size.")

    locales = {code: json.loads((ROOT / f"src/locales/{code}.json").read_text(encoding="utf-8")) for code in ROUTES}
    expected = set(locales["en-US"])
    alternates = "\n  ".join(
        [f'<link rel="alternate" hreflang="{code}" href="{SITE}{route}">' for code, route in ROUTES.items()]
        + [f'<link rel="alternate" hreflang="x-default" href="{SITE}">']
    )
    for code, route in ROUTES.items():
        strings = locales[code]
        if set(strings) != expected or any(not isinstance(value, str) or not value.strip() for value in strings.values()):
            raise ValueError(f"{code} is missing, adds, or empties a translation.")
        values = {key: html.escape(value) for key, value in strings.items()}
        key = "download_meta" if tag.startswith("preview-") else "stable_download_meta"
        values["download_meta"] = values[key].format(version=version, size=release["size"])
        root = "../" if route else "./"
        links = []
        for language, target in ROUTES.items():
            active = ' aria-current="page"' if language == code else ""
            links.append(
                f'<a href="{root}{target}" hreflang="{language}" lang="{language}"{active}>'
                f'{html.escape(locales[language]["native_language"])}</a>'
            )
        values.update(
            language=code, assets=root + "assets/", canonical=SITE + route, alternates=alternates,
            home="./", brand="Photo Backup", language_links="".join(links),
            download_url=f"{GITHUB}download/{tag}/{release['asset']}", release_url=f"{GITHUB}tag/{tag}",
        )
        values["album_card"] = (
            f'\n        <li><img src="{root}assets/theme-catalan-album.webp" width="467" height="305" alt="" loading="lazy">'
            f'<span>{values["theme_album"]}</span></li>' if code == "ca-ES" else ""
        )
        page = template.substitute(values)
        path = ROOT / "docs" / route / "index.html"
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != page:
                raise SystemExit(f"Run python3 build.py to regenerate {path.relative_to(ROOT)}.")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
