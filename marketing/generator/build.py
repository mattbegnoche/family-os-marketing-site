"""Writes the FamilyOS marketing mockups. Run: python3 docs/marketing/generator/build.py [--png]"""

from __future__ import annotations

import json
import subprocess
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from calendar_screens import calendar_month, calendar_week, event_detail, event_editor
from screens import family, groceries, groceries_offline, sign_in, tasks, today
from svg import DARK, LIGHT, SCREEN_H, SCREEN_W, Theme, circle, document, filters, n, rect

OUT = Path(__file__).resolve().parent.parent
CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
BEZEL, BUTTON = 14, 3
FRAME_W, FRAME_H = SCREEN_W + 2 * BEZEL, SCREEN_H + 2 * BEZEL
FRAMED_W = FRAME_W + 2 * BUTTON
ICON_SIZE, ICON_RADIUS = 1024, 229  # iOS rounds icons by about 22.4%
HERO_SIDE_MARGIN = 30  # side phones tuck behind the center one by just their bezel


@dataclass(frozen=True)
class Shot:
    id: str
    draw: Callable[[Theme], str]
    theme: Theme
    screen: str
    headline: str
    caption: str
    alt: str


SHOTS = (
    Shot("01-today", today, LIGHT, "Today", "Your family's day at a glance",
         "Today's events with who each one is for, the tasks due (overdue ones flagged), a look at tomorrow, "
         "and what's left on the grocery list.",
         "FamilyOS Today screen for Wednesday, November 18: Story time marked NOW, swim lessons and dinner at "
         "Grandma's; three tasks due, one overdue; three events tomorrow; and 7 groceries to buy."),
    Shot("02-calendar-month", calendar_month, LIGHT, "Calendar · Month", "Color-coded by who it's for",
         "Everyone in the family has a color. Dots under each day show who has something on; tap a day to see "
         "its events.",
         "FamilyOS month calendar for November 2026 with colored dots per family member, and Thursday the 19th's "
         "three events: daycare closed, the dentist and date night."),
    Shot("03-calendar-week", calendar_week, LIGHT, "Calendar · Week", "The whole week, hour by hour",
         "Week and 3-day time grids, built from scratch. Tap empty time to add an event; a line marks now.",
         "FamilyOS week view for November 15 to 21: color-coded event blocks on an hourly grid, with today's "
         "column tinted and a line at the current time."),
    Shot("04-event-detail", event_detail, LIGHT, "Event detail", "Repeats and reminders on home time",
         "Times stay in the family's own time zone, so a 4:30 swim lesson stays at 4:30 through daylight "
         "saving. Reminders arrive as notifications on the phone.",
         "FamilyOS event detail for Swim lessons: Wednesday 4:30 to 5:15 PM, for Lily, at the city pool, "
         "repeating every Wednesday with a reminder 30 minutes before."),
    Shot("05-event-editor", event_editor, LIGHT, "New event", "Add an event in seconds",
         "Pick who it's for, the day and time, how it repeats (even chosen weekdays, like a Monday-to-Thursday "
         "school week) and when to be reminded.",
         "FamilyOS new event sheet: Piano lesson at the music studio, Friday November 20, 5:00 to 5:45 PM, "
         "repeating every Friday, for Theo."),
    Shot("06-tasks", tasks, LIGHT, "Tasks", "Chores and errands, assigned",
         "Give a task to a parent, a kid or Anyone. Tasks group by when they're due, overdue ones stand out, "
         "and repeats are built in.",
         "FamilyOS Tasks: filter chips for each family member, and tasks grouped into Today, This week and "
         "Later, each with who it's assigned to."),
    Shot("07-groceries", groceries, LIGHT, "Groceries", "One list, sorted by store and aisle",
         "Both parents add to the same list. Items group by store, then by aisle, and the family's usual "
         "items are one tap away.",
         "FamilyOS grocery list with 7 items to buy, grouped by store (Walmart, Aldi, Not categorized) and "
         "then by aisle section."),
    Shot("08-groceries-offline", groceries_offline, LIGHT, "Groceries · Offline", "Works in the store with no signal",
         "Check items off with no connection. Changes wait in order on the phone and sync when it reconnects.",
         "FamilyOS grocery list offline: a banner says 3 changes are waiting to sync, and the checked-off items "
         "in the cart are marked Not synced."),
    Shot("09-family", family, LIGHT, "Family", "Kids don't need logins",
         "Kids are profiles you assign events and tasks to. The other parent joins with a 6-character invite "
         "code that expires in 24 hours.",
         "FamilyOS Family screen: two parents and two kids' profiles, each with a color, an invite code for "
         "the other parent, and the household's time zone and stores."),
    Shot("10-today-dark", today, DARK, "Today · Dark", "Dark mode that follows your iPhone",
         "Every color has a light and a dark value, and an automated test checks each text color against WCAG "
         "AA contrast in both.",
         "The FamilyOS Today screen in dark mode."),
    Shot("11-sign-in", sign_in, LIGHT, "Sign in", "One tap to get started",
         "Sign in with Google, then create a household or join one with an invite code.",
         "FamilyOS sign-in screen: the four-dot logo, the line 'One calendar and one grocery list for the "
         "whole family', and a Continue with Google button."),
)


def screen_doc(shot: Shot) -> str:
    body = rect(0, 0, SCREEN_W, SCREEN_H, shot.theme.c["bgApp"]) + shot.draw(shot.theme)
    return document(SCREEN_W, SCREEN_H, body, filters(shot.theme), f"FamilyOS · {shot.screen}", shot.alt)


def phone(shot: Shot, x: float = 0, y: float = 0, scale: float = 1) -> str:
    """The screen inside a plain, generic phone frame (not any real device's industrial design)."""
    clip = f"fos-{shot.id}-screen"  # XML ids can't start with a digit
    ox = BUTTON
    sides = [rect(0, y_, BUTTON + 2, h, "#2A2A2E", r=1.5) for y_, h in ((160, 30), (215, 56), (285, 56))]
    sides.append(rect(FRAME_W + BUTTON - 2, 245, BUTTON + 2, 90, "#2A2A2E", r=1.5))
    screen = rect(0, 0, SCREEN_W, SCREEN_H, shot.theme.c["bgApp"]) + shot.draw(shot.theme)
    return (
        f'<g transform="translate({n(x)} {n(y)}) scale({n(scale)})">'
        + "".join(sides)
        + rect(ox, 0, FRAME_W, FRAME_H, "#0E0E10", r=66)
        + rect(ox + 1, 1, FRAME_W - 2, FRAME_H - 2, "none", r=65, stroke="#3A3A3F", stroke_width=1.5)
        + f'<clipPath id="{clip}">{rect(ox + BEZEL, BEZEL, SCREEN_W, SCREEN_H, "#000", r=52)}</clipPath>'
        + f'<g clip-path="url(#{clip})"><g transform="translate({ox + BEZEL} {BEZEL})">{screen}</g></g>'
        + rect(ox + BEZEL + SCREEN_W / 2 - 62.5, BEZEL + 11, 125, 37, "#000000", r=18.5)
        + "</g>"
    )


def framed_doc(shot: Shot) -> str:
    return document(FRAMED_W, FRAME_H, phone(shot), filters(shot.theme), f"FamilyOS · {shot.screen}", shot.alt)


def hero_doc(left: Shot, center: Shot, right: Shot) -> str:
    """Three phones for a landing-page hero: the center one in front."""
    w, h, side_scale = 1200, 960, 0.86
    side_w = FRAMED_W * side_scale
    shadow = (
        '<filter id="fos-phone" x="-30%" y="-20%" width="160%" height="150%"><feDropShadow dx="0" dy="28" '
        'stdDeviation="30" flood-color="#17171A" flood-opacity="0.22"/></filter>'
    )
    body = (
        f'<g filter="url(#fos-phone)">{phone(left, HERO_SIDE_MARGIN, 130, side_scale)}</g>'
        f'<g filter="url(#fos-phone)">{phone(right, w - HERO_SIDE_MARGIN - side_w, 130, side_scale)}</g>'
        f'<g filter="url(#fos-phone)">{phone(center, (w - FRAMED_W) / 2, 40)}</g>'
    )
    alt = "Three FamilyOS screens on phones: the week calendar, Today, and the grocery list."
    return document(w, h, body, filters(LIGHT) + shadow, "FamilyOS", alt)


def icon_doc(dark: bool, rounded: bool) -> str:
    """The app icon (canvas: AppIcon, AppIconDark): four dots, one per person."""
    top, bottom = ("#232327", "#0B0B0D") if dark else ("#FFFFFF", "#F0F0F3")
    dots = ("#60A5FA", "#C084FC", "#34D399", "#FB923C") if dark else ("#1D4ED8", "#A855F7", "#059669", "#EA580C")
    gradient = (
        f'<linearGradient id="fos-icon-bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
        f'<stop offset="1" stop-color="{bottom}"/></linearGradient>'
    )
    radius = ICON_RADIUS if rounded else 0
    body = rect(0, 0, ICON_SIZE, ICON_SIZE, "url(#fos-icon-bg)", r=radius) + "".join(
        circle(344 + (i % 2) * 336, 344 + (i // 2) * 336, 120, color) for i, color in enumerate(dots)
    )
    look = "dark" if dark else "light"
    alt = f"FamilyOS app icon, {look}: four colored dots in a two-by-two grid."
    return document(ICON_SIZE, ICON_SIZE, body, gradient, "FamilyOS app icon", alt)


def write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def export_png(svg: Path, png: Path, w: float, h: float, scale: int) -> None:
    """Renders an SVG with headless Chrome, so the text uses the Mac's San Francisco font."""
    png.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(CHROME), "--headless=new", "--disable-gpu", "--hide-scrollbars",
        f"--force-device-scale-factor={scale}", f"--window-size={round(w)},{round(h)}",
        "--default-background-color=00000000", f"--screenshot={png}", svg.as_uri(),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if result.returncode != 0 or not png.exists():
        raise RuntimeError(f"Chrome couldn't render {svg.name}: {result.stderr.strip()}")


def manifest() -> dict[str, object]:
    return {
        "app": "FamilyOS",
        "tagline": "One calendar, one task list and one grocery list for the whole family.",
        "note": "Sample data and made-up names. Screens are 390 x 844 pt; framed files add a generic phone frame.",
        "hero": "hero/hero-trio.svg",
        "icons": {k: f"icon/app-icon-{k}.svg" for k in ("light", "dark", "light-rounded", "dark-rounded")},
        "screens": [
            {
                "id": s.id,
                "screen": s.screen,
                "theme": s.theme.mode,
                "flat": f"screens/{s.id}.svg",
                "framed": f"framed/{s.id}.svg",
                "headline": s.headline,
                "caption": s.caption,
                "alt": s.alt,
            }
            for s in SHOTS
        ],
    }


def preview_html() -> str:
    cards = "\n".join(
        f'<figure><img src="framed/{s.id}.svg" alt="{s.alt}"><figcaption><b>{s.headline}</b>'
        f"<span>{s.caption}</span></figcaption></figure>"
        for s in SHOTS
    )
    return (
        "<!doctype html><meta charset=utf-8><title>FamilyOS mockups</title><style>"
        "body{margin:0;padding:40px;background:#F2F2F4;font:15px/1.4 -apple-system,system-ui,sans-serif;color:#17171A}"
        "main{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:40px}"
        "img{width:100%;height:auto;display:block}figure{margin:0}figcaption{margin-top:12px}"
        "b,span{display:block}span{color:#626269}.hero{max-width:1000px;margin:0 auto 48px;display:block}</style>"
        '<img class="hero" src="hero/hero-trio.svg" alt="FamilyOS">'
        f"<main>{cards}</main>"
    )


def main(with_png: bool) -> None:
    by_id = {s.id: s for s in SHOTS}
    for shot in SHOTS:
        flat = write(OUT / "screens" / f"{shot.id}.svg", screen_doc(shot))
        framed = write(OUT / "framed" / f"{shot.id}.svg", framed_doc(shot))
        if with_png:
            export_png(flat, OUT / "png" / "screens" / f"{shot.id}@3x.png", SCREEN_W, SCREEN_H, 3)
            export_png(framed, OUT / "png" / "framed" / f"{shot.id}@2x.png", FRAMED_W, FRAME_H, 2)
    hero = write(
        OUT / "hero" / "hero-trio.svg",
        hero_doc(by_id["03-calendar-week"], by_id["01-today"], by_id["07-groceries"]),
    )
    for dark in (False, True):
        for rounded in (False, True):
            name = f"app-icon-{'dark' if dark else 'light'}{'-rounded' if rounded else ''}"
            icon_svg = write(OUT / "icon" / f"{name}.svg", icon_doc(dark, rounded))
            if with_png and rounded:
                export_png(icon_svg, OUT / "png" / "icon" / f"{name}.png", ICON_SIZE, ICON_SIZE, 1)
    if with_png:
        export_png(hero, OUT / "png" / "hero" / "hero-trio@2x.png", 1200, 960, 2)
    write(OUT / "manifest.json", json.dumps(manifest(), indent=2) + "\n")
    write(OUT / "preview.html", preview_html())
    print(f"Wrote {len(SHOTS)} screens to {OUT}")


if __name__ == "__main__":
    main(with_png="--png" in sys.argv)
