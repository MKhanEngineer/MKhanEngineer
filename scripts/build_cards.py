#!/usr/bin/env python3
"""Build the light and dark learning module cards from data/learning.json."""

import html
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "learning.json"
OUTPUT = ROOT / "assets" / "cards"

THEMES = {
    "light": {
        "background": "#F7F4EC",
        "text": "#174B49",
        "track": "#D8DFDC",
        "done": "#0D5B57",
        "amber": "#A65E00",
        "silver": "#65736F",
    },
    "dark": {
        "background": "#173B38",
        "text": "#F7F4EC",
        "track": "#52716D",
        "done": "#8FC4B7",
        "amber": "#F2B45A",
        "silver": "#A9B6B2",
    },
}


def card_svg(module, theme_name, status_label, status_color):
    theme = THEMES[theme_name]
    module_number = module["id"].removeprefix("module-")
    title = html.escape(module["short_title"])
    count = f'{module["done"]}/{module["total"]} topics'
    progress_width = 313 * module["done"] / module["total"] if module["total"] else 0
    progress = ""
    if progress_width:
        progress = (
            f'  <rect x="255" y="108" width="{progress_width:g}" height="16" '
            f'rx="8" fill="{theme["done"]}"/>\n'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 150" role="img" aria-labelledby="title desc">
  <title id="title">Module {module_number}: {title}, {html.escape(status_label.lower())}</title>
  <desc id="desc">A {theme_name} themed module card showing {module["done"]} of {module["total"]} topics complete.</desc>
  <rect width="600" height="150" rx="18" fill="{theme["background"]}"/>
  <text x="32" y="42" fill="{theme["text"]}" font-family="Arial, Helvetica, sans-serif" font-size="23" font-weight="600" letter-spacing="1">MODULE {module_number}</text>
  <text x="568" y="42" text-anchor="end" fill="{status_color}" font-family="Arial, Helvetica, sans-serif" font-size="23" font-weight="600">{html.escape(status_label)}</text>
  <text x="32" y="83" fill="{theme["text"]}" font-family="Arial, Helvetica, sans-serif" font-size="30" font-weight="600">{title}</text>
  <text x="32" y="124" fill="{theme["text"]}" font-family="Arial, Helvetica, sans-serif" font-size="23" font-weight="400">{html.escape(count)}</text>
  <rect x="255" y="108" width="313" height="16" rx="8" fill="{theme["track"]}"/>
{progress}</svg>
'''


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    modules = data["modules"]
    first_upcoming = next(
        (module["id"] for module in modules if module["status"] == "upcoming"), None
    )
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for module in modules:
        if module["status"] == "done":
            label_key, status_label = "done", "Completed"
        elif module["id"] == first_upcoming:
            label_key, status_label = "amber", "Starts next"
        else:
            label_key, status_label = "silver", "Upcoming"
        for theme_name, theme in THEMES.items():
            target = OUTPUT / f'{module["id"]}-{theme_name}.svg'
            target.write_text(
                card_svg(module, theme_name, status_label, theme[label_key]),
                encoding="utf-8",
            )
            print(target.relative_to(ROOT))


if __name__ == "__main__":
    main()
