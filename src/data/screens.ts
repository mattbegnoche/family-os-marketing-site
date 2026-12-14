import today from "@/assets/screens/01-today.png";
import calendarMonth from "@/assets/screens/02-calendar-month.png";
import calendarWeek from "@/assets/screens/03-calendar-week.png";
import eventDetail from "@/assets/screens/04-event-detail.png";
import eventEditor from "@/assets/screens/05-event-editor.png";
import tasks from "@/assets/screens/06-tasks.png";
import groceries from "@/assets/screens/07-groceries.png";
import groceriesOffline from "@/assets/screens/08-groceries-offline.png";
import family from "@/assets/screens/09-family.png";
import todayDark from "@/assets/screens/10-today-dark.png";

/** A framed phone mockup of one FamilyOS screen. */
export interface Screen {
  /** Framed screenshot, 424 × 872 pt rendered at 2x. */
  src: ImageMetadata;
  /** Alt text, from `marketing/manifest.json`. */
  alt: string;
  /** Whether the screen is in the app's light or dark mode. */
  theme: "light" | "dark";
}

/** Every framed screen, keyed by its id in `marketing/manifest.json`. */
export const SCREENS = {
  "01-today": {
    src: today,
    alt: "FamilyOS Today screen for Wednesday, November 18: Story time marked NOW, swim lessons and dinner at Grandma's; three tasks due, one overdue; three events tomorrow; and 7 groceries to buy.",
    theme: "light",
  },
  "02-calendar-month": {
    src: calendarMonth,
    alt: "FamilyOS month calendar for November 2026 with colored dots per family member, and Thursday the 19th's three events: daycare closed, the dentist and date night.",
    theme: "light",
  },
  "03-calendar-week": {
    src: calendarWeek,
    alt: "FamilyOS week view for November 15 to 21: color-coded event blocks on an hourly grid, with today's column tinted and a line at the current time.",
    theme: "light",
  },
  "04-event-detail": {
    src: eventDetail,
    alt: "FamilyOS event detail for Swim lessons: Wednesday 4:30 to 5:15 PM, for Lily, at the city pool, repeating every Wednesday with a reminder 30 minutes before.",
    theme: "light",
  },
  "05-event-editor": {
    src: eventEditor,
    alt: "FamilyOS new event sheet: Piano lesson at the music studio, Friday November 20, 5:00 to 5:45 PM, repeating every Friday, for Theo.",
    theme: "light",
  },
  "06-tasks": {
    src: tasks,
    alt: "FamilyOS Tasks: filter chips for each family member, and tasks grouped into Today, This week and Later, each with who it's assigned to.",
    theme: "light",
  },
  "07-groceries": {
    src: groceries,
    alt: "FamilyOS grocery list with 7 items to buy, grouped by store (Walmart, Aldi, Not categorized) and then by aisle section.",
    theme: "light",
  },
  "08-groceries-offline": {
    src: groceriesOffline,
    alt: "FamilyOS grocery list offline: a banner says 3 changes are waiting to sync, and the checked-off items in the cart are marked Not synced.",
    theme: "light",
  },
  "09-family": {
    src: family,
    alt: "FamilyOS Family screen: two parents and two kids' profiles, each with a color, an invite code for the other parent, and the household's time zone and stores.",
    theme: "light",
  },
  "10-today-dark": {
    src: todayDark,
    alt: "The FamilyOS Today screen in dark mode.",
    theme: "dark",
  },
} as const satisfies Record<string, Screen>;

/** Id of a framed screen in `SCREENS`. */
export type ScreenId = keyof typeof SCREENS;
