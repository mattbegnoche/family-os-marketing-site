"""The sample household shown in every mockup. Names are made up; change them here."""

from __future__ import annotations

from dataclasses import dataclass

from svg import BLUE, GREEN, ORANGE, PURPLE, Member

YOU = Member("Dan", *BLUE)  # the parent holding the phone
PARTNER = Member("Maya", *PURPLE)
KID_1 = Member("Lily", *GREEN)
KID_2 = Member("Theo", *ORANGE)
FAMILY = (YOU, PARTNER, KID_1, KID_2)  # household order: parents first

STATUS_TIME = "10:50"  # inside Story time, so its NOW badge is right
NOW_HOURS = 10 + 50 / 60
TODAY = 18  # Wednesday, November 18, 2026
SELECTED = 19  # the day picked in Month view


@dataclass(frozen=True)
class Event:
    title: str
    detail: str
    day: int  # day of November 2026
    start: float | None  # hours, home time; None for all-day
    end: float | None
    members: tuple[Member, ...]  # empty means Everyone
    short: str | None = None  # what a narrow Week block shows, as the canvas does

    @property
    def all_day(self) -> bool:
        return self.start is None


STORY_TIME = Event("Story time", "Public library", 18, 10, 11, (PARTNER, KID_2))
SWIM = Event("Swim lessons", "City pool", 18, 16.5, 17.25, (KID_1,), short="Swim")
DINNER = Event("Dinner at Grandma's", "Whole family", 18, 18.5, 20, (), short="Dinner")
DAYCARE = Event("Daycare closed", "Staff training day", 19, None, None, (KID_2,))
DENTIST = Event("Dentist", "Cleaning and checkup", 19, 9, 10, (PARTNER, KID_1))
DATE_NIGHT = Event("Date night", "Sitter booked", 19, 19, 21, (YOU, PARTNER))

TODAY_EVENTS = (STORY_TIME, SWIM, DINNER)
SELECTED_EVENTS = (DAYCARE, DENTIST, DATE_NIGHT)
WEEK_EVENTS = (
    Event("Park", "", 15, 14, 16, ()),
    Event("Soccer", "", 16, 17.5, 18.5, (KID_1,)),
    Event("Yoga", "", 17, 18, 19, (PARTNER,)),
    STORY_TIME,
    SWIM,
    DINNER,
    DAYCARE,
    DENTIST,
    DATE_NIGHT,
    Event("Lunch", "", 20, 12, 13, (YOU,)),
    Event("Piano lesson", "Music studio", 20, 17, 17.75, (KID_2,)),
    Event("Party", "", 21, 10, 12, (KID_1,)),
)

# One dot per member with an event that day, in household order (Everyone last).
MONTH_DOTS: dict[int, tuple[str, ...]] = {
    1: ("e",), 2: ("k1",), 3: ("p",), 4: ("k1", "k2"), 5: ("y",), 6: ("k2",), 7: ("k1",),
    9: ("k1",), 10: ("y", "p"), 11: ("k1", "k2"), 12: ("y",), 13: ("p", "k2"), 14: ("k1",),
    15: ("e",), 16: ("k1",), 17: ("p",), 18: ("p", "k1", "k2", "e"), 19: ("y", "p", "k1", "k2"),
    20: ("y", "k2"), 21: ("k1",), 23: ("k1",), 24: ("p",), 25: ("k1", "k2"), 26: ("e",),
    27: ("y",), 28: ("k1",), 30: ("k1",),
}


def hour_text(hours: float, meridiem: bool) -> str:
    """10 → "10:00", or "10:00 AM" with the meridiem."""
    h, m = int(hours), round((hours % 1) * 60)
    shown = f"{(h - 1) % 12 + 1}:{m:02d}"
    return f"{shown} {'AM' if h < 12 else 'PM'}" if meridiem else shown


def block_time(event: Event) -> str:
    """The second line of a tall Week block: "2–4" for whole hours, else the start."""
    assert event.start is not None and event.end is not None
    if event.start % 1 == 0 and event.end % 1 == 0:
        return f"{(int(event.start) - 1) % 12 + 1}–{(int(event.end) - 1) % 12 + 1}"
    return hour_text(event.start, meridiem=False)
