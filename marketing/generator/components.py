"""FamilyOS components as SVG, sized from apps/mobile/src/components and docs/screens/README.md."""

from __future__ import annotations

from collections.abc import Callable, Sequence

from svg import EVERYONE, SCREEN_H, SCREEN_W, Member, Theme, circle, ctext, icon, n, rect, text_width

X0, X1 = 16, 374  # the screen's 16 side padding
CONTENT_W = X1 - X0
TEXT_X = 20  # headers sit 4 inside the card edge
TAB_TOP, TAB_H = 754, 64
FADE_TOP = 728
INITIAL_SIZE = {18: 9, 24: 11, 26: 11, 28: 12, 36: 15, 44: 17, 52: 20, 64: 26}
TABS = (("sun", "Today"), ("calendar", "Calendar"), ("tasks", "Tasks"), ("cart", "Groceries"), ("family", "Family"))

Row = tuple[float, Callable[[float], str]]  # a list row: its height, and how to draw it at a y


# ---------- system chrome ----------


def status_bar(t: Theme, time: str = "10:24", bars: int = 4, wifi: bool = True) -> str:
    c = t.c["textPrimary"]
    cy = 30
    out = [ctext(62, cy, time, 17, 600, c, anchor="middle", ls=-0.3)]
    for i, h in enumerate((4, 6.3, 8.6, 11)):
        opacity = None if i < bars else "0.3"
        out.append(rect(294 + i * 4.6, cy + 5.5 - h, 3, h, c, r=0.8, opacity=opacity))
    if wifi:
        out.append(_wifi(c, 328, cy + 5))
    out.append(rect(342.5, cy - 6, 25, 12, "none", r=3.8, stroke=c, stroke_width=1, opacity="0.4"))
    out.append(rect(344.5, cy - 4, 18, 8, c, r=2))
    out.append(rect(368.5, cy - 2, 1.6, 4, c, r=0.8, opacity="0.45"))
    return "".join(out)


def _wifi(c: str, cx: float, by: float) -> str:
    def arc(r: float) -> str:
        dx, dy = r * 0.7071, r * 0.7071
        return f"M{n(cx - dx)} {n(by - dy)}A{n(r)} {n(r)} 0 0 1 {n(cx + dx)} {n(by - dy)}"

    paths = " ".join(arc(r) for r in (4.4, 8, 11.6))
    return (
        f'<path d="{paths}" fill="none" stroke="{c}" stroke-width="2.1" stroke-linecap="round"/>'
        + circle(cx, by - 0.6, 1.5, c)
    )


def home_indicator(t: Theme) -> str:
    return rect(128, 831, 134, 5, t.c["textPrimary"], r=2.5)


def tab_bar(t: Theme, active: int) -> str:
    c = t.c
    out = [
        rect(0, FADE_TOP, SCREEN_W, SCREEN_H - FADE_TOP, "url(#fos-fade)"),  # rows scroll under the bar
        rect(X0, TAB_TOP, CONTENT_W, TAB_H, c["bgCard"], r=32, filter="url(#fos-tab)"),
        rect(X0, TAB_TOP, CONTENT_W, TAB_H, "none", r=32, stroke=c["tabRing"], stroke_width=1),
    ]
    item_w = (CONTENT_W - 12 - 8) / len(TABS)
    for i, (name, label) in enumerate(TABS):
        ix = X0 + 6 + i * (item_w + 2)
        color = c["textPrimary"] if i == active else c["textSecondary"]
        if i == active:
            out.append(rect(ix, TAB_TOP + 6, item_w, 52, c["fillTonal"], r=26))
        out.append(icon(name, ix + item_w / 2 - 11, TAB_TOP + 13.5, 22, color))
        out.append(ctext(ix + item_w / 2, TAB_TOP + 44, label, 11, 600, color, anchor="middle"))
    return "".join(out)


# ---------- headers and sections ----------


def large_header(
    t: Theme,
    title: str,
    *,
    y: float = 62,
    eyebrow: str | None = None,
    suffix: str | None = None,
    add: bool = False,
    pill: str | None = None,
) -> tuple[str, float]:
    c = t.c
    out = []
    title_top = y
    if eyebrow:
        out.append(ctext(TEXT_X, y + 8, eyebrow.upper(), 13, 600, c["textSecondary"], ls=0.4))
        title_top = y + 18
    cy = title_top + 20
    out.append(ctext(TEXT_X, cy, title, 34, 700, c["textPrimary"], ls=-0.7))
    if suffix:
        sx = TEXT_X + text_width(f"{title} ", 34, 700, -0.7)
        out.append(ctext(sx, cy, suffix, 34, 600, c["textSecondary"], ls=-0.7))
    bottom = title_top + 40
    if add:
        out.append(circle(348, bottom - 22, 22, c["textPrimary"]))
        out.append(icon("plus", 337, bottom - 33, 22, c["onPrimary"], sw=2.2))
    if pill:
        out.append(pill_button(t, X1 - 4, cy, pill))
    return "".join(out), bottom


def heading_with_subtitle(t: Theme, title: str, subtitle: str, y: float = 62) -> tuple[str, float]:
    c = t.c
    svg = ctext(TEXT_X, y + 20, title, 34, 700, c["textPrimary"], ls=-0.7) + ctext(
        TEXT_X, y + 56, subtitle, 15, 400, c["textSecondary"]
    )
    return svg, y + 66


def section_header(
    t: Theme, y: float, title: str, note: str | None = None, action: str | None = None
) -> tuple[str, float]:
    """A 13/600 uppercase header; returns where the content under it starts."""
    c = t.c
    out = [ctext(TEXT_X, y + 8, title.upper(), 13, 600, c["textSecondary"], ls=0.4)]
    if note:
        out.append(ctext(X1 - 4, y + 8, note, 13, 400, c["textSecondary"], anchor="end"))
    if action:
        out.append(ctext(X1 - 4, y + 8, action, 16, 600, c["textPrimary"], anchor="end"))
    return "".join(out), y + 24


# ---------- cards and lists ----------


def card(t: Theme, y: float, h: float, r: float = 16, x: float = X0, w: float = CONTENT_W) -> str:
    return rect(x, y, w, h, t.c["bgCard"], r=r)


def hairline(t: Theme, x: float, y: float, x2: float = X1) -> str:
    return rect(x, y - 0.25, x2 - x, 0.5, t.c["separator"])


def list_group(t: Theme, y: float, rows: Sequence[Row], inset: float, r: float = 16) -> tuple[str, float]:
    """A white group of rows with hairlines between them, starting `inset` in from the card edge."""
    out = [card(t, y, sum(h for h, _ in rows), r)]
    row_y = y
    for i, (h, draw) in enumerate(rows):
        if i:
            out.append(hairline(t, X0 + inset, row_y))
        out.append(draw(row_y))
        row_y += h
    return "".join(out), row_y


def chevron(t: Theme, x: float, cy: float, size: float = 14) -> str:
    return icon("chevron-right", x, cy - size / 2, size, t.c["iconMuted"], sw=2.8)


# ---------- people ----------


def avatar(t: Theme, member: Member, cx: float, cy: float, size: int, ring: bool = False) -> str:
    out = [circle(cx, cy, size / 2 + 2, t.c["bgCard"])] if ring else []
    out.append(circle(cx, cy, size / 2, t.bg(member)))
    out.append(ctext(cx, cy, member.initial, INITIAL_SIZE[size], 700, t.fg(member), anchor="middle"))
    return "".join(out)


def avatar_stack(t: Theme, members: Sequence[Member], right: float, cy: float, size: int = 26) -> str:
    step = size - 6
    left = right - size - step * (len(members) - 1)
    return "".join(
        avatar(t, m, left + size / 2 + i * step, cy, size, ring=True) for i, m in enumerate(members)
    )


def everyone_pill(t: Theme, right: float, cy: float) -> str:
    w = 18 + text_width("All", 11, 700)
    return rect(right - w, cy - 13, w, 26, t.bg(EVERYONE), r=13) + ctext(
        right - w / 2, cy, "All", 11, 700, t.fg(EVERYONE), anchor="middle"
    )


def anyone_avatar(t: Theme, cx: float, cy: float, size: int) -> str:
    glyph = size * 0.62
    return circle(cx, cy, size / 2, t.c["fillTonal"]) + icon(
        "anyone", cx - glyph / 2, cy - glyph / 2, glyph, t.c["textSecondary"], sw=2.2
    )


def who(t: Theme, members: Sequence[Member], right: float, cy: float) -> str:
    """Stacked avatars, or the gray All pill for an Everyone event."""
    return avatar_stack(t, members, right, cy) if members else everyone_pill(t, right, cy)


# ---------- controls ----------


def badge(t: Theme, x: float, cy: float, label: str) -> str:
    w = 12 + text_width(label, 11, 700, 0.44)
    return rect(x, cy - 8.5, w, 17, t.c["textPrimary"], r=6) + ctext(
        x + 6, cy, label, 11, 700, t.c["onPrimary"], ls=0.44
    )


def checkbox(t: Theme, cx: float, cy: float, shape: str, checked: bool = False) -> str:
    r = 7 if shape == "square" else 11
    if checked:
        return rect(cx - 11, cy - 11, 22, 22, t.c["textPrimary"], r=r) + icon(
            "check", cx - 7.5, cy - 7.5, 15, t.c["onPrimary"], sw=3.2
        )
    return rect(cx - 10, cy - 10, 20, 20, "none", r=r - 1, stroke=t.c["iconMuted"], stroke_width=2)


def pill_button(t: Theme, right: float, cy: float, label: str, size: float = 16, dark: bool = False) -> str:
    pad = 20 if dark else 16
    w = pad * 2 + text_width(label, size, 600)
    fill = t.c["textPrimary"] if dark else t.c["bgCard"]
    stroke = None if dark else t.c["borderControl"]
    label_color = t.c["onPrimary"] if dark else t.c["textPrimary"]
    return rect(right - w, cy - 22, w, 44, fill, r=22, stroke=stroke, stroke_width=1 if stroke else None) + ctext(
        right - w / 2, cy, label, size, 600, label_color, anchor="middle"
    )


def button(t: Theme, x: float, y: float, w: float, h: float, label: str, variant: str = "primary") -> str:
    c = t.c
    fills = {"primary": c["textPrimary"], "tonal": c["fillTonal"], "outline": c["bgCard"]}
    label_color = c["onPrimary"] if variant == "primary" else c["textPrimary"]
    stroke = c["borderControl"] if variant == "outline" else None
    shape = rect(x, y, w, h, fills[variant], r=h / 2, stroke=stroke, stroke_width=1 if stroke else None)
    return shape + ctext(x + w / 2, y + h / 2, label, 16, 600, label_color, anchor="middle")


def segmented(t: Theme, x: float, y: float, options: Sequence[str], active: int) -> str:
    c = t.c
    out = [rect(x, y, 240, 44, c["fillTrack"], r=22)]
    seg_w = (240 - 6 - 2 * (len(options) - 1)) / len(options)
    for i, label in enumerate(options):
        sx = x + 3 + i * (seg_w + 2)
        if i == active:
            out.append(rect(sx, y + 3, seg_w, 38, c["bgCard"], r=19, filter="url(#fos-thumb)"))
        color = c["textPrimary"] if i == active else c["textTertiary"]
        out.append(ctext(sx + seg_w / 2, y + 22, label, 14, 600, color, anchor="middle"))
    return "".join(out)


def chip(
    t: Theme,
    x: float,
    cy: float,
    label: str,
    *,
    dot: str | None = None,
    dark: bool = False,
    size: float = 14,
    selected: Member | None = None,
) -> tuple[str, float]:
    """A 44-high chip; returns it and its width. size 14 is the filter chip, 15 the editor's."""
    c = t.c
    if selected:
        w = 28 + 16 + 6 + text_width(label, size, 600)
        shape = rect(x, cy - 22, w, 44, t.bg(selected), r=22, stroke=selected.solid, stroke_width=1.5)
        mark = icon("check", x + 14, cy - 8, 16, t.fg(selected), sw=3)
        return shape + mark + ctext(x + 36, cy, label, size, 600, t.fg(selected)), w
    weight = 600 if dark else 500
    pad = (12 if size == 14 else 14) if dot else 14
    gap = 6 if size == 14 else 8
    w = pad * 2 + text_width(label, size, weight) + (8 + gap if dot else 0)
    fill = c["textPrimary"] if dark else c["bgCard"]
    out = [rect(x, cy - 22, w, 44, fill, r=22, stroke=None if dark else c["borderControl"], stroke_width=None if dark else 1)]
    lx = x + pad
    if dot:
        out.append(circle(lx + 4, cy, 4, dot))
        lx += 8 + gap
    out.append(ctext(lx, cy, label, size, weight, c["onPrimary"] if dark else c["textPrimary"]))
    return "".join(out), w


def add_bar(t: Theme, y: float, placeholder: str) -> str:
    c = t.c
    return (
        rect(X0, y, CONTENT_W, 48, c["bgCard"], r=24, stroke=c["borderInput"], stroke_width=1)
        + icon("plus", 31, y + 15, 18, c["textPrimary"], sw=2.4)
        + ctext(57, y + 24, placeholder, 16, 400, c["textPlaceholder"])
    )


def status_banner(t: Theme, y: float, icon_name: str, message: str) -> str:
    c = t.c
    return (
        rect(X0, y, CONTENT_W, 44, c["fillTonal"], r=14)
        + icon(icon_name, 28, y + 14, 16, c["textSecondary"], sw=2.2)
        + ctext(52, y + 22, message, 14, 400, c["textTertiary"])
    )


def toggle(t: Theme, right: float, cy: float, on: bool) -> str:
    c = t.c
    x = right - 51
    track = rect(x, cy - 15.5, 51, 31, c["textPrimary"] if on else c["fillTrack"], r=15.5)
    knob_cx = x + (51 - 15.5) if on else x + 15.5
    return track + circle(knob_cx, cy, 13.5, c["onColor"], filter="url(#fos-knob)")
