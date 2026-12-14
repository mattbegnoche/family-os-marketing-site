import type { SvgComponent } from "astro/types";
import sun from "@/assets/icons/sun.svg";
import calendar from "@/assets/icons/calendar.svg";
import repeat from "@/assets/icons/repeat.svg";
import checklist from "@/assets/icons/checklist.svg";
import cart from "@/assets/icons/cart.svg";
import wifiOff from "@/assets/icons/wifi-off.svg";
import people from "@/assets/icons/people.svg";
import moon from "@/assets/icons/moon.svg";
import sync from "@/assets/icons/sync.svg";
import type { MemberColor } from "@/data/members.ts";
import type { ScreenId } from "@/data/screens.ts";

/** The phones a feature is shown with, in the shape `FeatureScreens` takes. */
export type FeatureVisual =
  | { variant: "single"; screen: ScreenId }
  | { variant: "pair"; screens: readonly [ScreenId, ScreenId] };

/** One feature of the app, with its copy and its screens. */
export interface Feature {
  /** Anchor id for the feature's section. */
  id: string;
  /** Name, for eyebrows and cards. */
  name: string;
  /** Shorter name where space is tight, such as a tab. Defaults to `name`. */
  shortName?: string;
  /** Section headline. */
  headline: string;
  /** Full section copy. */
  text: string;
  /** One-line version for cards and tabs. */
  summary: string;
  /** Glyph for the feature's icon tile. */
  icon: SvgComponent;
  /** Member color the feature's stage and icon are tinted with. */
  color: MemberColor;
  /** The screens that show it. */
  visual: FeatureVisual;
  /** Glass caption over the screens. Omit for none. */
  badge?: string;
}

/** Every feature, in the order the Features page tells them. */
export const FEATURES = [
  {
    id: "today",
    name: "Today",
    headline: "Everything that matters today, on one screen.",
    text: "Today's events, with who each one is for and a NOW badge on what's happening. The tasks due, with overdue ones flagged. A look at tomorrow, and how much is left on the grocery list.",
    summary: "Today's events, the tasks due, a look at tomorrow and the grocery count.",
    icon: sun,
    color: "blue",
    visual: { variant: "single", screen: "01-today" },
    badge: "NOW · Story time",
  },
  {
    id: "calendar",
    name: "Color-coded calendar",
    shortName: "Calendar",
    headline: "See who has what at a glance.",
    text: "Every family member has a color. Month view puts a dot under each day for everyone who has something on; Week and 3-day views lay events out hour by hour, with a line marking now. Tap any empty time to add an event.",
    summary: "Everyone has a color, so the calendar shows who has what at a glance.",
    icon: calendar,
    color: "purple",
    visual: { variant: "pair", screens: ["02-calendar-month", "03-calendar-week"] },
    badge: "Month, Week and 3-day views",
  },
  {
    id: "repeats",
    name: "Repeats",
    headline: "Set it once. It repeats.",
    text: "Swim lessons every Wednesday, school Monday to Thursday, a birthday every year. Change or cancel a single occurrence without touching the rest. Reminders arrive as notifications, from five minutes to a day before. Times stay in the family's own time zone, so a 7 PM practice stays at 7 PM when the clocks change.",
    summary: "Swim lessons every Wednesday, a birthday every year, with reminders before.",
    icon: repeat,
    color: "green",
    visual: { variant: "pair", screens: ["04-event-detail", "05-event-editor"] },
    badge: "Repeats every Wednesday",
  },
  {
    id: "tasks",
    name: "Tasks",
    headline: "Chores and errands, assigned.",
    text: "Give a task to a parent, a kid or Anyone. Tasks group into Today, This week and Later, overdue ones stand out, and recurring chores like taking out the recycling come back on their own. Add a task in one line; ideas with no date wait in a backlog.",
    summary: "Give a task to a parent, a kid or Anyone. Overdue ones stand out.",
    icon: checklist,
    color: "orange",
    visual: { variant: "single", screen: "06-tasks" },
    badge: "Overdue ones stand out",
  },
  {
    id: "groceries",
    name: "Groceries",
    headline: "One list, sorted by store and aisle.",
    text: "Both parents add to the same list. Items group by store, then by aisle (produce, dairy, pantry), so the list follows your route through the store. Start typing and past items appear; the family's usual items are one tap away.",
    summary: "One list for both parents, sorted by store, then by aisle.",
    icon: cart,
    color: "green",
    visual: { variant: "single", screen: "07-groceries" },
    badge: "Sorted by store and aisle",
  },
  {
    id: "offline",
    name: "Offline",
    headline: "Works in the store with no signal.",
    text: "Check items off in the back of the store with no bars. Every change waits on the phone, in order, and syncs the moment it reconnects. Nothing is lost and nothing doubles.",
    summary: "Every change waits on the phone and syncs the moment it reconnects.",
    icon: wifiOff,
    color: "purple",
    visual: { variant: "single", screen: "08-groceries-offline" },
    badge: "3 changes waiting to sync",
  },
  {
    id: "family",
    name: "Family",
    headline: "Kids don't need logins.",
    text: "Add the kids as profiles and they're on the calendar and the task list right away. The other parent joins with a six-character invite code that expires in 24 hours. When a kid gets their own phone, their profile can get its own login and keep its history.",
    summary: "Kids are profiles on the calendar and the task list, with no logins.",
    icon: people,
    color: "blue",
    visual: { variant: "single", screen: "09-family" },
    badge: "Invite code · expires in 24 hours",
  },
  {
    id: "dark-mode",
    name: "Dark mode",
    headline: "Easy on the eyes at night.",
    text: "FamilyOS follows the iPhone's light or dark setting automatically. Every color is tested to meet accessibility contrast standards (WCAG AA) in both modes.",
    summary: "Follows the iPhone's light or dark setting automatically.",
    icon: moon,
    color: "gray",
    visual: { variant: "single", screen: "10-today-dark" },
  },
] as const satisfies readonly Feature[];

/** Id of a feature in `FEATURES`. */
export type FeatureId = (typeof FEATURES)[number]["id"];

/** Looks a feature up by id. */
export const getFeature = (id: FeatureId): Feature => {
  const feature = FEATURES.find((entry) => entry.id === id);
  if (!feature) throw new Error(`[features] No feature with the id "${id}".`);
  return feature;
};

/** Live sync runs under every feature rather than having a section of its own. */
export const LIVE_SYNC = {
  name: "Live sync",
  summary: "An event added on one phone shows up on the other within seconds.",
  icon: sync,
  color: "blue",
} as const satisfies Pick<Feature, "name" | "summary" | "icon" | "color">;
