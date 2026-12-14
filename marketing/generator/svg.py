"""SVG primitives, text measurement and the FamilyOS tokens (apps/mobile/src/theme/tokens.ts)."""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from html import escape

from PIL import ImageFont

SCREEN_W, SCREEN_H = 390, 844
SF_PATH = "/System/Library/Fonts/SFNS.ttf"
FONT_STACK = (
    "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'SF Pro Display', Inter, "
    "'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
)
# In SF Pro the baseline sits this many font sizes below the middle of a line box.
CENTER_TO_BASELINE = 0.355
MEASURE_SCALE = 4  # measure at 4x the size, for sub-pixel widths
MIN_OPTICAL, MAX_OPTICAL = 17, 96


@dataclass(frozen=True)
class Member:
    name: str
    solid: str
    light: tuple[str, str]  # avatar and pill background: (light mode, dark mode)
    dark: tuple[str, str]  # text on that background

    @property
    def initial(self) -> str:
        return self.name[0]


@dataclass(frozen=True)
class Theme:
    mode: str  # "light" or "dark"
    c: dict[str, str]

    @property
    def index(self) -> int:
        return 0 if self.mode == "light" else 1

    def bg(self, member: Member) -> str:
        return member.light[self.index]

    def fg(self, member: Member) -> str:
        return member.dark[self.index]


_SHARED = {"onColor": "#FFFFFF"}

LIGHT = Theme(
    "light",
    {
        **_SHARED,
        "bgApp": "#F2F2F4",
        "bgCard": "#FFFFFF",
        "textPrimary": "#17171A",
        "textSecondary": "#626269",
        "textTertiary": "#4A4A50",
        "textPlaceholder": "#74747C",
        "iconMuted": "#8E8E96",
        "separator": "#E6E6EA",
        "fillTonal": "#ECECEF",
        "fillTrack": "#E3E3E7",
        "borderControl": "#D4D4D9",
        "borderInput": "#DADADF",
        "destructive": "#B91C1C",
        "onPrimary": "#FFFFFF",
        "calendarToday": "rgba(23,23,26,0.025)",
        "shadow": "#17171A",
        "tabRing": "rgba(23,23,26,0.06)",
        "grabber": "#C2C2C8",
        "backdrop": "#BDBDC4",
        "peek": "rgba(255,255,255,0.45)",
    },
)

DARK = Theme(
    "dark",
    {
        **_SHARED,
        "bgApp": "#000000",
        "bgCard": "#1C1C1E",
        "textPrimary": "#F5F5F7",
        "textSecondary": "#A1A1A8",
        "textTertiary": "#B8B8BF",
        "textPlaceholder": "#8A8A92",
        "iconMuted": "#7C7C84",
        "separator": "#2C2C30",
        "fillTonal": "#2A2A2E",
        "fillTrack": "#3A3A3E",
        "borderControl": "#48484D",
        "borderInput": "#3A3A3F",
        "destructive": "#F87171",
        "onPrimary": "#17171A",
        "calendarToday": "rgba(255,255,255,0.05)",
        "shadow": "#000000",
        "tabRing": "rgba(255,255,255,0.08)",
        "grabber": "#5A5A60",
        "backdrop": "#0B0B0C",
        "peek": "rgba(255,255,255,0.12)",
    },
)

# The four member colors on the canvas, plus Everyone's gray (MEMBER_SHADES, EVERYONE_SHADES).
BLUE = ("#1D4ED8", ("#DBE6FE", "#172554"), ("#1E3A8A", "#BFDBFE"))
PURPLE = ("#A855F7", ("#F1E4FE", "#3B0764"), ("#6B21A8", "#E9D5FF"))
GREEN = ("#059669", ("#D5F5E8", "#022C22"), ("#065F46", "#A7F3D0"))
ORANGE = ("#EA580C", ("#FFE8D6", "#431407"), ("#9A3412", "#FED7AA"))
EVERYONE = Member("Everyone", "#8A8A93", ("#E8E8EC", "#27272A"), ("#3F3F46", "#D4D4D8"))

ICONS = {
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4'
    'M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "calendar": '<rect x="3" y="4.5" width="18" height="16.5" rx="2.5"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4"/>',
    "tasks": '<rect x="3.5" y="3.5" width="17" height="17" rx="4"/><path d="M8 12.5l3 3 5-6"/>',
    "cart": '<path d="M3 4h2.2l2.2 10.3a1.2 1.2 0 0 0 1.2.9h8.6a1.2 1.2 0 0 0 1.2-.9L20.5 7.5H6"/>'
    '<circle cx="9.5" cy="19.5" r="1.4"/><circle cx="17" cy="19.5" r="1.4"/>',
    "family": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/>'
    '<circle cx="17" cy="9" r="2.5"/><path d="M16.5 14.1a5 5 0 0 1 5 5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "chevron-right": '<path d="M9 6l6 6-6 6"/>',
    "chevron-left": '<path d="M15 6l-6 6 6 6"/>',
    "person": '<circle cx="12" cy="8" r="4"/><path d="M4.5 20.5a7.5 7.5 0 0 1 15 0"/>',
    "anyone": '<circle cx="9" cy="9" r="3"/><circle cx="16.5" cy="10" r="2.4"/>'
    '<path d="M3.5 19a5.5 5.5 0 0 1 11 0M15 15.3a4.5 4.5 0 0 1 5.5 3.7"/>',
    "pin": '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/>'
    '<circle cx="12" cy="10" r="2.3"/>',
    "repeat": '<path d="M17 2.5l3 3-3 3"/><path d="M4 11.5v-1a5 5 0 0 1 5-5h11"/>'
    '<path d="M7 21.5l-3-3 3-3"/><path d="M20 12.5v1a5 5 0 0 1-5 5H4"/>',
    "bell": '<path d="M6 16v-5a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20.5a2 2 0 0 0 4 0"/>',
    "notes": '<rect x="5" y="3.5" width="14" height="17" rx="2.5"/><path d="M8.5 8.5h7M8.5 12h7M8.5 15.5h4"/>',
    "wifi-slash": '<path d="M2 8.5a15 15 0 0 1 20 0M5.5 12a10 10 0 0 1 13 0M9 15.5a5 5 0 0 1 6 0M3 3l18 18"/>'
    '<circle cx="12" cy="19" r="1" fill="{c}" stroke="none"/>',
}


def n(value: float) -> str:
    """A coordinate, without trailing zeros."""
    return f"{round(value, 2):g}"


@lru_cache(maxsize=None)
def _font(size: float, weight: int) -> ImageFont.FreeTypeFont:
    font = ImageFont.truetype(SF_PATH, size=round(size * MEASURE_SCALE))
    optical = min(max(size, MIN_OPTICAL), MAX_OPTICAL)
    font.set_variation_by_axes([100, optical, 400, weight])
    return font


def text_width(s: str, size: float, weight: int = 400, ls: float = 0) -> float:
    return _font(size, weight).getlength(s) / MEASURE_SCALE + ls * max(len(s) - 1, 0)


def wrap(s: str, size: float, weight: int, max_width: float) -> list[str]:
    lines: list[str] = []
    line = ""
    for word in s.split():
        candidate = f"{line} {word}".strip()
        if line and text_width(candidate, size, weight) > max_width:
            lines.append(line)
            line = word
        else:
            line = candidate
    return [*lines, line] if line else lines


def truncate(s: str, size: float, weight: int, max_width: float) -> str:
    if text_width(s, size, weight) <= max_width:
        return s
    while s and text_width(s + "…", size, weight) > max_width:
        s = s[:-1]
    return s.rstrip() + "…"


def _attrs(**kw: object) -> str:
    parts = []
    for key, value in kw.items():
        if value is None:
            continue
        shown = n(value) if isinstance(value, float) else value
        parts.append(f'{key.rstrip("_").replace("_", "-")}="{shown}"')
    return " ".join(parts)


def rect(x: float, y: float, w: float, h: float, fill: str, r: float = 0, **kw: object) -> str:
    rx = f' rx="{n(r)}"' if r else ""
    return (
        f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"{rx} fill="{fill}" '
        f"{_attrs(**kw)}/>"
    )


def circle(cx: float, cy: float, r: float, fill: str, **kw: object) -> str:
    return f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}" fill="{fill}" {_attrs(**kw)}/>'


def text(
    x: float,
    baseline: float,
    s: str,
    size: float,
    weight: int,
    fill: str,
    anchor: str = "start",
    ls: float = 0,
) -> str:
    extra = f' letter-spacing="{n(ls)}"' if ls else ""
    anchor_attr = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return (
        f'<text x="{n(x)}" y="{n(baseline)}" font-size="{n(size)}" font-weight="{weight}" '
        f'fill="{fill}"{anchor_attr}{extra}>{escape(s)}</text>'
    )


def ctext(
    x: float,
    cy: float,
    s: str,
    size: float,
    weight: int,
    fill: str,
    anchor: str = "start",
    ls: float = 0,
) -> str:
    """Text centered vertically on cy, the way a React Native line box centers it."""
    return text(x, cy + CENTER_TO_BASELINE * size, s, size, weight, fill, anchor, ls)


def icon(name: str, x: float, y: float, size: float, color: str, sw: float = 2) -> str:
    """A 24-unit stroke icon scaled into a size × size box at (x, y)."""
    return (
        f'<g transform="translate({n(x)} {n(y)}) scale({n(size / 24)})" fill="none" stroke="{color}" '
        f'stroke-width="{n(sw)}" stroke-linecap="round" stroke-linejoin="round">'
        f"{ICONS[name].format(c=color)}</g>"
    )


def filters(theme: Theme) -> str:
    """The drop shadows from docs/screens/README.md, darker on black."""
    color = theme.c["shadow"]
    boost = 2.5 if theme.mode == "dark" else 1

    def shadow(fid: str, dy: float, blur: float, opacity: float) -> str:
        return (
            f'<filter id="{fid}" x="-30%" y="-50%" width="160%" height="220%">'
            f'<feDropShadow dx="0" dy="{n(dy)}" stdDeviation="{n(blur)}" flood-color="{color}" '
            f'flood-opacity="{n(min(opacity * boost, 0.6))}"/></filter>'
        )

    bg = theme.c["bgApp"]
    fade = (
        f'<linearGradient id="fos-fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{bg}" '
        f'stop-opacity="0"/><stop offset="0.35" stop-color="{bg}"/></linearGradient>'
    )
    return fade + "".join(
        [
            shadow("fos-tab", 8, 12, 0.10),
            shadow("fos-thumb", 1, 1.5, 0.12),
            shadow("fos-knob", 1, 1.5, 0.25),
            shadow("fos-tile", 6, 4.5, 0.10),
        ]
    )


def document(w: float, h: float, body: str, defs: str, title: str, desc: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{n(w)}" height="{n(h)}" '
        f'viewBox="0 0 {n(w)} {n(h)}" role="img" aria-labelledby="title desc">\n'
        f"<title id=\"title\">{escape(title)}</title>\n<desc id=\"desc\">{escape(desc)}</desc>\n"
        f"<defs>{defs}</defs>\n"
        f'<g font-family="{FONT_STACK}">{body}</g>\n</svg>\n'
    )
