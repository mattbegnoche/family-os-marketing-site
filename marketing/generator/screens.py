"""Today, Tasks, Groceries, Family and Sign in, as the shipped app draws them (apps/mobile/src/app)."""

from __future__ import annotations

from components import (
    X0,
    X1,
    CONTENT_W,
    TEXT_X,
    Row,
    add_bar,
    anyone_avatar,
    avatar,
    badge,
    button,
    card,
    checkbox,
    chevron,
    chip,
    ctext,
    home_indicator,
    large_header,
    heading_with_subtitle,
    list_group,
    section_header,
    status_banner,
    status_bar,
    tab_bar,
    who,
)
from family import FAMILY, KID_1, PARTNER, STATUS_TIME, STORY_TIME, TODAY_EVENTS, YOU, Event, hour_text
from svg import Member, Theme, circle, icon, rect, text_width, wrap

EVENT_INSET = 86  # hairlines start under the title, past the time column
TASK_INSET = 46
GROCERY_INSET = 48


# ---------- rows ----------


def event_row(t: Theme, ev: Event, now: bool = False) -> Row:
    c = t.c

    def draw(y: float) -> str:
        out = []
        if ev.all_day:
            out.append(ctext(32, y + 28, "All day", 13, 600, c["textSecondary"]))
        else:
            assert ev.start is not None and ev.end is not None
            out.append(ctext(32, y + 19.5, hour_text(ev.start, False), 15, 600, c["textPrimary"]))
            out.append(ctext(32, y + 38.5, hour_text(ev.end, True), 12, 400, c["textSecondary"]))
        out.append(ctext(102, y + 18.5, ev.title, 16, 600, c["textPrimary"]))
        if now:
            out.append(badge(t, 102 + text_width(ev.title, 16, 600) + 8, y + 18.5, "NOW"))
        out.append(ctext(102, y + 39.5, ev.detail, 13, 400, c["textSecondary"]))
        out.append(who(t, ev.members, X1 - 16, y + 28))
        return "".join(out)

    return 56, draw


def today_task_row(t: Theme, title: str, member: Member, overdue: bool = False) -> Row:
    def draw(y: float) -> str:
        cy = y + 22
        out = [checkbox(t, 40, cy, "square"), ctext(66, cy, title, 15, 500, t.c["textPrimary"])]
        if overdue:
            out.append(badge(t, 66 + text_width(title, 15, 500) + 8, cy, "OVERDUE"))
        out.append(avatar(t, member, 348, cy, 24))
        return "".join(out)

    return 44, draw


def task_row(
    t: Theme, title: str, meta: str, member: Member | None, *, overdue: bool = False, repeat: bool = False
) -> Row:
    c = t.c

    def draw(y: float) -> str:
        meta_cy = y + 42
        out = [checkbox(t, 40, y + 30, "square"), ctext(62, y + 20, title, 16, 400, c["textPrimary"])]
        mx = 62.0
        if repeat:
            out.append(icon("repeat", 62, meta_cy - 5.5, 11, c["textSecondary"], sw=2.8))
            mx += 15
        meta_color = c["textPrimary"] if overdue else c["textSecondary"]
        out.append(ctext(mx, meta_cy, meta, 13, 600 if overdue else 400, meta_color))
        out.append(avatar(t, member, 344, y + 30, 28) if member else anyone_avatar(t, 344, y + 30, 28))
        return "".join(out)

    return 60, draw


def grocery_row(
    t: Theme, name: str, *, note: str | None = None, qty: str | None = None, checked: bool = False
) -> Row:
    c = t.c
    h = 58 if note else 52

    def draw(y: float) -> str:
        cy = y + h / 2
        name_color = c["textSecondary"] if checked else c["textPrimary"]
        out = [checkbox(t, 42, cy, "circle", checked)]
        if note:
            out.append(ctext(64, y + 19, name, 16, 600, name_color))
            out.append(ctext(64, y + 41, note, 13, 400, c["textSecondary"]))
        else:
            out.append(ctext(64, cy, name, 16, 600, name_color))
        if qty:
            out.append(ctext(X1 - 16, cy, qty, 15, 400, c["textSecondary"], anchor="end"))
        return "".join(out)

    return h, draw


def value_row(
    t: Theme,
    title: str,
    *,
    subtitle: str | None = None,
    value: str | None = None,
    lead: Member | None = None,
    dot: str | None = None,
    has_chevron: bool = True,
) -> Row:
    c = t.c
    h = 58 if subtitle else 52

    def draw(y: float) -> str:
        cy = y + h / 2
        tx = 30.0
        out = []
        if lead:
            out.append(avatar(t, lead, 48, cy, 36))
            tx = 78
        if subtitle:
            out.append(ctext(tx, y + 19, title, 16, 400, c["textPrimary"]))
            out.append(ctext(tx, y + 39.5, subtitle, 13, 400, c["textSecondary"]))
        else:
            out.append(ctext(tx, cy, title, 16, 400, c["textPrimary"]))
        right = 348 if has_chevron else X1 - 12
        if has_chevron:
            out.append(chevron(t, 348, cy))
        if dot:
            out.append(circle(right - 10, cy, 7, dot))
        if value:
            out.append(ctext(right - 4, cy, value, 15, 400, c["textSecondary"], anchor="end"))
        return "".join(out)

    return h, draw


# ---------- Today ----------


def tomorrow_card(t: Theme, y: float, heading: str, titles: str) -> tuple[str, float]:
    c = t.c
    svg = (
        card(t, y, 60, r=18)
        + ctext(32, y + 20, heading, 15, 600, c["textPrimary"])
        + ctext(32, y + 41, titles, 13, 400, c["textSecondary"])
        + chevron(t, 348, y + 30)
    )
    return svg, y + 60


def grocery_card(t: Theme, y: float, title: str, action: str) -> tuple[str, float]:
    svg = (
        card(t, y, 110, r=18)
        + ctext(34, y + 29, title, 17, 600, t.c["textPrimary"])
        + button(t, 34, y + 48, CONTENT_W - 36, 44, action, "tonal")
    )
    return svg, y + 110


def today(t: Theme) -> str:
    """Today (canvas: Main): what's on, what's due, tomorrow, and the grocery list."""
    out = [status_bar(t, STATUS_TIME)]
    svg, y = large_header(t, "Today", eyebrow="Wednesday, November 18", add=True)
    out.append(svg)
    svg, y = list_group(t, y + 16, [event_row(t, e, now=e is STORY_TIME) for e in TODAY_EVENTS], EVENT_INSET, r=18)
    out.append(svg)
    svg, y = section_header(t, y + 16, "Tasks", note="3 due today")
    out.append(svg)
    rows = [
        today_task_row(t, "Sign field trip form", PARTNER, overdue=True),
        today_task_row(t, "Return library books", PARTNER),
        today_task_row(t, "Pay daycare tuition", YOU),
    ]
    svg, y = list_group(t, y, rows, TASK_INSET, r=18)
    out.append(svg)
    svg, y = tomorrow_card(t, y + 16, "Tomorrow · 3 events", "Daycare closed, Dentist, Date night")
    out.append(svg)
    svg, y = section_header(t, y + 16, "Groceries")
    out.append(svg)
    out.append(grocery_card(t, y, "7 to buy", "Open list")[0])
    out += [tab_bar(t, 0), home_indicator(t)]
    return "".join(out)


# ---------- Tasks ----------


def person_filter(t: Theme, y: float) -> str:
    cy = y + 22
    svg, w = chip(t, X0, cy, "All", dark=True)
    out, x = [svg], X0 + w + 8
    for member in FAMILY:
        svg, w = chip(t, x, cy, member.name, dot=member.solid)
        out.append(svg)
        x += w + 8
    return "".join(out)


def tasks(t: Theme) -> str:
    """Tasks (canvas: Tasks): grouped by when they're due, with a person filter and quick add."""
    out = [status_bar(t, STATUS_TIME)]
    svg, y = large_header(t, "Tasks", pill="Done · 4")
    out += [svg, add_bar(t, y + 16, "Add a task"), person_filter(t, y + 80)]
    groups = [
        ("Today", [
            task_row(t, "Sign field trip form", "Overdue · was due Monday", PARTNER, overdue=True),
            task_row(t, "Return library books", "Due today", PARTNER),
            task_row(t, "Pay daycare tuition", "Due today", YOU),
        ]),
        ("This week", [
            task_row(t, "Take out recycling", "Thursday · every week", YOU, repeat=True),
            task_row(t, "Gift for Saturday's party", "Friday", None),
        ]),
        ("Later", [
            task_row(t, "Order Thanksgiving pies", "Tue, Nov 24", PARTNER),
            task_row(t, "Clean the hamster cage", "Sat, Nov 28 · every 2 weeks", KID_1, repeat=True),
        ]),
    ]
    y += 80 + 44
    for title, rows in groups:
        svg, y = section_header(t, y + 16, title)
        out.append(svg)
        svg, y = list_group(t, y, rows, TASK_INSET)
        out.append(svg)
    out += [tab_bar(t, 2), home_indicator(t)]
    return "".join(out)


# ---------- Groceries ----------


def store_group(t: Theme, y: float, store: str, sections: list[tuple[str, list[Row]]]) -> tuple[str, float]:
    """One store (decisions.md D20): its name and count, then its aisle sections."""
    count = sum(len(rows) for _, rows in sections)
    out = [ctext(TEXT_X, y + 8 + 11, f"{store} · {count}", 17, 600, t.c["textPrimary"])]
    y += 8 + 22
    for title, rows in sections:
        svg, y = section_header(t, y + 12, title)
        out.append(svg)
        svg, y = list_group(t, y, rows, GROCERY_INSET)
        out.append(svg)
    return "".join(out), y


def groceries(t: Theme) -> str:
    """Groceries with stores (canvas: Groceries; D20): by store, then by aisle."""
    out = [status_bar(t, STATUS_TIME)]
    svg, y = heading_with_subtitle(t, "Groceries", "7 to buy")
    out += [svg, add_bar(t, y + 16, "Add an item")]
    y += 16 + 48
    stores = [
        ("Walmart", [
            ("Produce", [grocery_row(t, "Bananas", qty="×6"), grocery_row(t, "Baby spinach")]),
            ("Dairy", [grocery_row(t, "Whole milk", qty="×2"), grocery_row(t, "Large eggs", note="18 count")]),
        ]),
        ("Aldi", [
            ("Pantry", [grocery_row(t, "Ground coffee"), grocery_row(t, "Applesauce pouches", note="For lunches")]),
        ]),
        ("Not categorized", [("Party", [grocery_row(t, "Birthday candles")])]),
    ]
    for store, sections in stores:
        svg, y = store_group(t, y + 16, store, sections)
        out.append(svg)
    out += [tab_bar(t, 3), home_indicator(t)]
    return "".join(out)


def groceries_offline(t: Theme) -> str:
    """In the store with no signal (canvas: GroceriesOffline): check-offs wait on the phone and sync later."""
    out = [status_bar(t, "5:48", bars=1, wifi=False)]
    svg, y = heading_with_subtitle(t, "Groceries", "2 to buy")
    out += [svg, add_bar(t, y + 16, "Add an item")]
    y += 16 + 48
    out.append(status_banner(t, y + 16, "wifi-slash", "Offline · 3 changes waiting to sync"))
    y += 16 + 44
    sections = [("Dairy", [grocery_row(t, "Large eggs", note="18 count"), grocery_row(t, "Shredded cheese")])]
    svg, y = store_group(t, y + 16, "Walmart", sections)
    out.append(svg)
    svg, y = section_header(t, y + 16, "In cart · 4", action="Clear")
    out.append(svg)
    you = f"by {YOU.name} · Not synced"
    cart = [
        grocery_row(t, "Bananas", note=you, qty="×6", checked=True),
        grocery_row(t, "Baby spinach", note=you, checked=True),
        grocery_row(t, "Whole milk", note=you, qty="×2", checked=True),
        grocery_row(t, "Bread", note=f"by {PARTNER.name}", checked=True),
    ]
    out.append(list_group(t, y, cart, GROCERY_INSET)[0])
    out += [tab_bar(t, 3), home_indicator(t)]
    return "".join(out)


# ---------- Family ----------


def invite_card(t: Theme, y: float, code: str) -> tuple[str, float]:
    c = t.c
    lines = wrap(
        "For another parent: sign in with Google on their iPhone, then Join with an invite code.",
        14, 400, CONTENT_W - 32,
    )
    out = [ctext(32, y + 16 + 17, code, 28, 700, c["textPrimary"], ls=2.2)]
    out.append(ctext(X1 - 16, y + 16 + 20, "Expires in 23 hours", 13, 400, c["textSecondary"], anchor="end"))
    text_top = y + 16 + 34 + 12
    for i, line in enumerate(lines):
        out.append(ctext(32, text_top + 10 + i * 20, line, 14, 400, c["textSecondary"]))
    buttons_y = text_top + len(lines) * 20 + 12
    half = (CONTENT_W - 32 - 10) / 2
    out.append(button(t, 32, buttons_y, half, 44, "Share code"))
    out.append(button(t, 32 + half + 10, buttons_y, half, 44, "Copy", "tonal"))
    h = buttons_y + 44 + 16 - y
    return card(t, y, h, r=18) + "".join(out), y + h


def family(t: Theme) -> str:
    """Family (canvas: Family): the members, the invite code for the other parent, and household settings."""
    out = [status_bar(t, STATUS_TIME)]
    svg, y = large_header(t, "Family")
    out.append(svg)
    svg, y = section_header(t, y + 16, "Members")
    out.append(svg)
    subtitles = ("Parent · You", "Parent", "Profile, no login", "Profile, no login")
    rows = [value_row(t, m.name, subtitle=s, lead=m, dot=m.solid) for m, s in zip(FAMILY, subtitles)]
    rows.append(_add_profile_row(t))
    svg, y = list_group(t, y, rows, 62)
    out.append(svg)
    svg, y = section_header(t, y + 16, "Household")
    out.append(svg)
    svg, y = invite_card(t, y, "4KQ-7MD")
    out.append(svg)
    rows = [value_row(t, "Time zone", value="Chicago", has_chevron=False), value_row(t, "Stores", value="Walmart, Aldi")]
    out.append(list_group(t, y + 8, rows, 16)[0])
    out += [tab_bar(t, 4), home_indicator(t)]
    return "".join(out)


def _add_profile_row(t: Theme) -> Row:
    def draw(y: float) -> str:
        cy = y + 26
        return (
            circle(48, cy, 18, t.c["fillTonal"])
            + icon("plus", 39, cy - 9, 18, t.c["textPrimary"], sw=2.4)
            + ctext(78, cy, "Add a profile", 16, 400, t.c["textPrimary"])
        )

    return 52, draw


# ---------- Sign in ----------


def four_dots(t: Theme, x: float, y: float) -> str:
    """The FamilyOS mark: one dot for each of the four of you."""
    out = [rect(x, y, 64, 64, t.c["bgCard"], r=18, filter="url(#fos-tile)")]
    for i, member in enumerate(FAMILY):
        out.append(circle(x + 21.5 + (i % 2) * 21, y + 21.5 + (i // 2) * 21, 7.5, member.solid))
    return "".join(out)


def sign_in(t: Theme) -> str:
    """Sign in (D8): Google is the only way in."""
    c = t.c
    out = [status_bar(t, STATUS_TIME), four_dots(t, X0, 78)]
    out.append(ctext(TEXT_X, 176, "FamilyOS", 26, 700, c["textPrimary"], ls=-0.5))
    lines = wrap("One calendar and one grocery list for the whole family.", 15, 400, CONTENT_W - 8)
    for i, line in enumerate(lines):
        out.append(ctext(TEXT_X, 208 + i * 20, line, 15, 400, c["textSecondary"]))
    out.append(button(t, X0, 734, CONTENT_W, 52, "Continue with Google", "outline"))
    out.append(home_indicator(t))
    return "".join(out)
