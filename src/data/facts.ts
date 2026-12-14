/** What FamilyOS does, in the words the whole site uses. */
export const DOES = [
  "A shared calendar, task list and grocery list",
  "Changes show up on the other parent's phone within seconds",
  "Works with no signal, and syncs the moment it reconnects",
  "Kids are profiles, with no phones or logins needed",
  "Reminders scheduled on the phone, five minutes to a day before",
  "Dark mode that follows your iPhone",
] as const satisfies readonly string[];

/** What FamilyOS doesn't do. Keep these true: they are the facts the site must not blur. */
export const DOESNT = [
  "No App Store listing. It's installed privately through TestFlight.",
  "No Android version. It's iPhone only.",
  "No push notifications. Reminders are scheduled on the phone.",
  "No Google Calendar sync. It keeps its own shared calendar.",
  "No Walmart or Aldi integration. Those are store names a family typed in.",
] as const satisfies readonly string[];
