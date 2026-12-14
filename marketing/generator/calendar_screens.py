"""Calendar: Month, Week, Event detail and the event editor (apps/mobile/src/features/calendar)."""

from __future__ import annotations

import math

from components import (
    X0,
    X1,
    CONTENT_W,
    TEXT_X,
    card,
    chevron,
    chip,
    ctext,
    hairline,
    home_indicator,
    large_header,
    list_group,
    pill_button,
    section_header,
    segmented,
    status_bar,
    tab_bar,
    toggle,
)
from family import (
    FAMILY,
    KID_1,
    KID_2,
    MONTH_DOTS,
    NOW_HOURS,
    PARTNER,
    SELECTED,
    SELECTED_EVENTS,
    STATUS_TIME,
    TODAY,
    WEEK_EVENTS,
    YOU,
    Event,
    block_time,
)
from screens import EVENT_INSET, event_row
from svg import EVERYONE, Member, Theme, circle, icon, rect, text_width, truncate, wrap

VIEWS = ("Month", "Week", "3 Day")
DOT_MEMBERS = {"y": YOU, "p": PARTNER, "k1": KID_1, "k2": KID_2, "e": EVERYONE}
HOUR, FIRST_HOUR, LAST_HOUR = 36, 8, 21
TIME_LINE_MIN_HEIGHT = 52  # a Week block this tall gets its time under the title
WEEK_FIRST_DAY = 15  # Sunday, November 15


def controls(t: Theme, y: float, active: int) -> tuple[str, float]:
    svg = segmented(t, X0, y, VIEWS, active) + pill_button(t, X1, y + 22, "Today", size=14)
    return svg, y + 44


def color_of(t: Theme, ev: Event) -> Member:
    """A block takes its first member's color, in household order; Everyone is gray."""
    return ev.members[0] if ev.members else EVERYONE


# ---------- Month ----------


def legend(t: Theme, y: float) -> tuple[str, float]:
    out, x = [], TEXT_X
    for member in (*FAMILY, EVERYONE):
        out.append(circle(x + 4, y + 9, 4, member.solid))
        out.append(ctext(x + 14, y + 9, member.name, 13, 500, t.c["textTertiary"]))
        x += 14 + text_width(member.name, 13, 500) + 14
    return "".join(out), y + 18


def day_cell(t: Theme, cx: float, top: float, day: int, outside: bool) -> str:
    c = t.c
    is_today, is_selected = not outside and day == TODAY, not outside and day == SELECTED
    out = []
    if is_today or is_selected:
        out.append(circle(cx, top + 16, 16, c["textPrimary"] if is_selected else c["fillTonal"]))
    color = c["onPrimary"] if is_selected else c["textPlaceholder"] if outside else c["textPrimary"]
    weight = 700 if is_today or is_selected else 400 if outside else 500
    out.append(ctext(cx, top + 16, str(day), 15, weight, color, anchor="middle"))
    dots = () if outside else MONTH_DOTS.get(day, ())
    start = cx - (len(dots) * 6 + (len(dots) - 1) * 3) / 2
    for i, key in enumerate(dots):
        out.append(circle(start + 3 + i * 9, top + 37, 3, DOT_MEMBERS[key].solid))
    return "".join(out)


def month_grid(t: Theme, y: float) -> tuple[str, float]:
    h = 10 + 20 + 3 + 5 * 46 + 4 * 3 + 10
    col = (CONTENT_W - 12) / 7
    out = [card(t, y, h, r=18)]
    for i, letter in enumerate("SMTWTFS"):
        out.append(ctext(22 + col * (i + 0.5), y + 20, letter, 12, 600, t.c["textSecondary"], anchor="middle"))
    for week in range(5):
        top = y + 33 + week * 49
        for d in range(7):
            n = week * 7 + d + 1  # November 1, 2026 is a Sunday
            day, outside = (n, False) if n <= 30 else (n - 30, True)
            out.append(day_cell(t, 22 + col * (d + 0.5), top, day, outside))
    return "".join(out), y + h


def calendar_month(t: Theme) -> str:
    """Calendar · Month (canvas: Calendar): one dot per person, and the picked day's events."""
    out = [status_bar(t, STATUS_TIME)]
    svg, y = large_header(t, "November", suffix="2026", add=True)
    out.append(svg)
    for build in (lambda y: controls(t, y, 0), lambda y: legend(t, y), lambda y: month_grid(t, y)):
        svg, y = build(y + 16)
        out.append(svg)
    out.append(ctext(TEXT_X, y + 27, "Thursday, November 19", 17, 600, t.c["textPrimary"]))
    out.append(ctext(X1 - 4, y + 27, "3 events", 13, 400, t.c["textSecondary"], anchor="end"))
    out.append(list_group(t, y + 54, [event_row(t, e) for e in SELECTED_EVENTS], EVENT_INSET, r=18)[0])
    out += [tab_bar(t, 1), home_indicator(t)]
    return "".join(out)


# ---------- Week ----------


def week_block(t: Theme, ev: Event, x: float, y: float, w: float, h: float, clip_id: str) -> str:
    member = color_of(t, ev)
    inner = w - 6
    show_time = h >= TIME_LINE_MIN_HEIGHT
    max_lines = max(1, math.floor((h - 6) / 12.5) - (1 if show_time else 0))
    # The block clips its text, so a word a hair too wide shows whole rather than with an ellipsis.
    fit = inner + 1.5
    lines = [truncate(line, 10.5, 700, fit) for line in wrap(ev.short or ev.title, 10.5, 700, fit)[:max_lines]]
    out = [
        f'<clipPath id="{clip_id}">{rect(x, y, w, h, "#000", r=6)}</clipPath>',
        rect(x, y, w, h, t.bg(member), r=6),
        f'<g clip-path="url(#{clip_id})">',
    ]
    for i, line in enumerate(lines):
        out.append(ctext(x + 3, y + 3 + 6.25 + i * 12.5, line, 10.5, 700, t.fg(member)))
    if show_time:
        out.append(ctext(x + 3, y + 3 + 6.25 + len(lines) * 12.5, block_time(ev), 10, 500, t.fg(member)))
    out.append("</g>")
    return "".join(out)


def week_header(t: Theme, y: float, col_x: float, col_w: float) -> str:
    c = t.c
    out = []
    for d, letter in enumerate("SMTWTFS"):
        cx = col_x + col_w * (d + 0.5)
        day = WEEK_FIRST_DAY + d
        out.append(ctext(cx, y + 16, letter, 11, 600, c["textSecondary"], anchor="middle"))
        if day == TODAY:
            out.append(circle(cx, y + 42, 14, c["fillTonal"]))
        out.append(ctext(cx, y + 42, str(day), 15, 700 if day == TODAY else 500, c["textPrimary"], anchor="middle"))
    return "".join(out)


def hour_label(hour: int) -> str:
    if hour == 12:
        return "Noon"
    shown = (hour - 1) % 12 + 1
    return f"{shown} {'AM' if hour < 12 else 'PM'}" if hour in (FIRST_HOUR, 13) else str(shown)


def time_grid(t: Theme, y: float, sid: str) -> str:
    """Week (canvas: CalendarWeek): 36 pt an hour, 8 AM to 9 PM, today tinted, a line at now."""
    c = t.c
    col_x, col_w = 44, (376 - 44) / 7
    today_x = col_x + (TODAY - WEEK_FIRST_DAY) * col_w
    out = [rect(10, y, 370, 800 - y, c["bgCard"], r=18), rect(today_x, y + 8, col_w, 800 - y, c["calendarToday"])]
    out.append(week_header(t, y, col_x, col_w))
    all_day_y = y + 62
    out.append(ctext(41, all_day_y + 11, "all-day", 10, 500, c["textSecondary"], anchor="end"))
    out.append(hairline(t, 14, all_day_y + 28, 376))
    grid_top = all_day_y + 40
    for hour in range(FIRST_HOUR, LAST_HOUR + 1):
        line_y = grid_top + (hour - FIRST_HOUR) * HOUR
        out.append(rect(col_x, line_y - 0.5, 376 - col_x, 1, c["separator"]))
        out.append(ctext(41, line_y, hour_label(hour), 10, 500, c["textSecondary"], anchor="end"))
    for i, ev in enumerate(WEEK_EVENTS):
        bx = col_x + (ev.day - WEEK_FIRST_DAY) * col_w + 2
        if ev.all_day:
            out.append(week_block(t, ev, bx, all_day_y, col_w - 4, 22, f"{sid}-b{i}"))
            continue
        assert ev.start is not None and ev.end is not None
        by = grid_top + (ev.start - FIRST_HOUR) * HOUR
        out.append(week_block(t, ev, bx, by, col_w - 4, (ev.end - ev.start) * HOUR - 1, f"{sid}-b{i}"))
    now_y = grid_top + (NOW_HOURS - FIRST_HOUR) * HOUR
    out.append(rect(today_x - 3, now_y - 1, col_w + 3, 2, c["textPrimary"]))
    out.append(circle(today_x - 3, now_y, 4, c["textPrimary"]))
    return "".join(out)


def calendar_week(t: Theme, sid: str = "week") -> str:
    out = [status_bar(t, STATUS_TIME)]
    svg, y = large_header(t, "Nov 15–21", add=True)
    out.append(svg)
    svg, y = controls(t, y + 16, 1)
    out += [svg, time_grid(t, y + 16, sid), tab_bar(t, 1), home_indicator(t)]
    return "".join(out)


# ---------- Event detail ----------


def detail_row(t: Theme, icon_name: str, label: str, value: str, h: float) -> tuple[float, object]:
    c = t.c

    def draw(y: float) -> str:
        cy = y + h / 2
        return (
            icon(icon_name, 32, cy - 10, 20, c["textSecondary"])
            + ctext(64, cy, label, 15, 400, c["textSecondary"])
            + ctext(140, cy, value, 16, 500, c["textPrimary"])
        )

    return h, draw


def member_pill(t: Theme, member: Member, x: float, cy: float) -> str:
    w = 4 + 24 + 6 + text_width(member.name, 15, 600) + 12
    return (
        rect(x, cy - 16, w, 32, t.bg(member), r=16)
        + circle(x + 16, cy, 12, t.c["bgCard"])
        + ctext(x + 16, cy, member.initial, 11, 700, t.fg(member), anchor="middle")
        + ctext(x + 34, cy, member.name, 15, 600, t.fg(member))
    )


def event_detail(t: Theme) -> str:
    """Event detail (canvas: EventDetail): who it's for, where, how it repeats, the reminder."""
    c = t.c
    out = [status_bar(t, STATUS_TIME)]
    out.append(circle(38, 84, 22, c["bgCard"], stroke=c["fillTrack"], stroke_width=1))
    out.append(icon("chevron-left", 28, 74, 20, c["textPrimary"], sw=2.4))
    out.append(pill_button(t, X1, 84, "Edit", dark=True))
    out.append(circle(27, 139, 7, KID_1.solid))
    out.append(ctext(44, 139, "Swim lessons", 28, 700, c["textPrimary"], ls=-0.56))
    out.append(ctext(TEXT_X, 173, "Wednesday, November 18", 17, 600, c["textPrimary"]))
    out.append(ctext(TEXT_X, 201, "4:30 – 5:15 PM", 16, 400, c["textSecondary"]))

    def for_row(y: float) -> str:
        return (
            icon("person", 32, y + 18, 20, c["textSecondary"])
            + ctext(64, y + 28, "For", 15, 400, c["textSecondary"])
            + member_pill(t, KID_1, 140, y + 28)
        )

    def where_row(y: float) -> str:
        pill_w = 24 + text_width("Directions", 14, 600)
        return detail_row(t, "pin", "Where", "City pool", 52)[1](y) + rect(
            358 - pill_w, y + 11, pill_w, 30, c["fillTonal"], r=15
        ) + ctext(358 - pill_w / 2, y + 26, "Directions", 14, 600, c["textPrimary"], anchor="middle")

    rows = [
        (56, for_row),
        (52, where_row),
        detail_row(t, "repeat", "Repeats", "Every Wednesday", 52),
        detail_row(t, "bell", "Reminder", "30 min before", 52),
    ]
    svg, y = list_group(t, 228, rows, 48)
    out.append(svg)
    out.append(_notes_card(t, y + 16, "Bring goggles and a towel. Pickup is at the side door."))
    out.append(ctext(TEXT_X, 572, f"Added by {PARTNER.name} · Nov 2", 13, 400, c["textSecondary"]))
    out.append(card(t, 597, 52))
    out.append(ctext(195, 623, "Delete event", 16, 600, c["destructive"], anchor="middle"))
    out += [tab_bar(t, 1), home_indicator(t)]
    return "".join(out)


def _notes_card(t: Theme, y: float, notes: str) -> str:
    c = t.c
    lines = wrap(notes, 16, 400, CONTENT_W - 32)
    out = [card(t, y, 12 + 17 + 4 + 22 * len(lines) + 14), ctext(32, y + 20.5, "Notes", 13, 500, c["textSecondary"])]
    for i, line in enumerate(lines):
        out.append(ctext(32, y + 33 + 11 + i * 22, line, 16, 400, c["textPrimary"]))
    return "".join(out)


# ---------- Event editor ----------


def date_chips(t: Theme, right: float, cy: float, labels: tuple[str, ...]) -> str:
    out, x = [], right
    for label in reversed(labels):
        w = 24 + text_width(label, 15, 500)
        x -= w
        out.append(rect(x, cy - 22, w, 44, t.c["fillTonal"], r=10))
        out.append(ctext(x + w / 2, cy, label, 15, 500, t.c["textPrimary"], anchor="middle"))
        x -= 8
    return "".join(out)


def who_chips(t: Theme, y: float) -> tuple[str, float]:
    """Who's it for: one chip per member and Everyone, wrapping inside the card."""
    out, x, row = [], X0 + 16.0, 0
    for member in (*FAMILY, EVERYONE):
        picked = member is KID_2
        width = 28 + 16 + 6 + text_width(member.name, 15, 600) if picked else 28 + 16 + text_width(member.name, 15, 500)
        if x + width > X1 - 16:
            x, row = X0 + 16.0, row + 1
        svg, w = chip(t, x, y + 14 + 22 + row * 52, member.name, dot=member.solid, size=15, selected=member if picked else None)
        out.append(svg)
        x += w + 8
    h = 14 + 44 * (row + 1) + 8 * row + 14
    return card(t, y, h) + "".join(out), y + h


def editor_rows(t: Theme, y: float) -> tuple[str, float]:
    c = t.c
    svg, y = list_group(t, y, [
        (48, lambda ry: ctext(32, ry + 24, "Title", 15, 400, c["textSecondary"]) + ctext(116, ry + 24, "Piano lesson", 16, 600, c["textPrimary"])),
        (48, lambda ry: ctext(32, ry + 24, "Location", 15, 400, c["textSecondary"]) + ctext(116, ry + 24, "Music studio", 16, 400, c["textPrimary"])),
    ], 16)
    out = [svg]
    svg, y = list_group(t, y + 16, [
        (52, lambda ry: ctext(32, ry + 26, "All-day", 16, 400, c["textPrimary"]) + toggle(t, 358, ry + 26, False)),
        (60, lambda ry: ctext(32, ry + 30, "Starts", 16, 400, c["textPrimary"]) + date_chips(t, 358, ry + 30, ("Fri, Nov 20", "5:00 PM"))),
        (60, lambda ry: ctext(32, ry + 30, "Ends", 16, 400, c["textPrimary"]) + date_chips(t, 358, ry + 30, ("5:45 PM",))),
        (52, lambda ry: _repeat_row(t, ry)),
    ], 16)
    return "".join(out) + svg, y


def _repeat_row(t: Theme, y: float) -> str:
    c = t.c
    return (
        icon("repeat", 32, y + 17, 18, c["textPrimary"])
        + ctext(60, y + 26, "Repeat", 16, 400, c["textPrimary"])
        + ctext(344, y + 26, "Every Friday", 15, 400, c["textSecondary"], anchor="end")
        + chevron(t, 348, y + 26)
    )


def event_editor(t: Theme) -> str:
    """New event (canvas: EventEditor), as a sheet over the calendar."""
    c = t.c
    out = [rect(0, 0, 390, 844, c["backdrop"]), status_bar(t, STATUS_TIME)]
    out.append(rect(22, 44, 346, 40, c["peek"], r=12))
    out.append(rect(0, 56, 390, 810, c["bgApp"], r=22))
    out.append(rect(177, 62, 36, 5, c["grabber"], r=2.5))
    out.append(ctext(X0, 105, "Cancel", 16, 500, c["textPrimary"]))
    out.append(ctext(195, 105, "New event", 17, 600, c["textPrimary"], anchor="middle"))
    out.append(pill_button(t, X1, 105, "Add", dark=True))
    svg, y = editor_rows(t, 143)
    out.append(svg)
    svg, y = section_header(t, y + 16, "Who's it for")
    out.append(svg)
    svg, y = who_chips(t, y)
    out.append(svg)
    reminder = (52, lambda ry: icon("bell", 32, ry + 17, 18, c["textPrimary"]) + ctext(60, ry + 26, "Reminder", 16, 400, c["textPrimary"])
                + ctext(344, ry + 26, "30 min before", 15, 400, c["textSecondary"], anchor="end") + chevron(t, 348, ry + 26))
    svg, y = list_group(t, y + 16, [reminder], 16)
    out.append(svg)
    notes = (52, lambda ry: ctext(32, ry + 26, "Notes", 15, 400, c["textSecondary"]) + ctext(116, ry + 26, "Anything to remember", 16, 400, c["textPlaceholder"]))
    out.append(list_group(t, y + 16, [notes], 16)[0])
    out.append(home_indicator(t))
    return "".join(out)
