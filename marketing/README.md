# FamilyOS marketing mockups

Mockups of the FamilyOS iPhone app, for building a landing page about it. Start with `manifest.json`: every screen is listed there with a headline, a caption and alt text.

## What FamilyOS is

A private iPhone app for one household: a shared calendar, a task list and a grocery list. Both parents sign in on their own phones and see each other's changes within seconds. Kids are profiles without logins, so events and tasks can be assigned to them. It works offline and syncs when the phone reconnects. The family installs it through TestFlight.

## Files

| Path                  | What it is                                                                                       | Size        |
| --------------------- | ------------------------------------------------------------------------------------------------ | ----------- |
| `screens/*.svg`       | The bare screen, edge to edge, square corners                                                    | 390 × 844   |
| `framed/*.svg`        | The same screen in a plain, generic phone frame                                                  | 424 × 872   |
| `hero/hero-trio.svg`  | Three framed phones (Week, Today, Groceries) on a transparent background, for the hero section   | 1200 × 960  |
| `icon/app-icon-*.svg` | The app icon, light and dark; `-rounded` versions have the iOS corner radius                     | 1024 × 1024 |
| `png/`                | The same images rendered on a Mac: screens at 3x, framed and hero at 2x, transparent backgrounds |             |
| `manifest.json`       | Screen list: file paths, headline, caption, alt text, light or dark                              |             |
| `preview.html`        | Every mockup on one page, to look at them in a browser                                           |             |
| `generator/`          | The Python script that draws all of the above                                                    |             |

## Screens, in suggested page order

| File                   | Headline                            | Shows                                                                |
| ---------------------- | ----------------------------------- | -------------------------------------------------------------------- |
| `01-today`             | Your family's day at a glance       | Today's events, the tasks due, tomorrow, the grocery count           |
| `02-calendar-month`    | Color-coded by who it's for         | Month grid with a dot per person, and a picked day's events          |
| `03-calendar-week`     | The whole week, hour by hour        | Week time grid, today tinted, a line at now                          |
| `04-event-detail`      | Repeats and reminders on home time  | Who it's for, where, how it repeats, the reminder                    |
| `05-event-editor`      | Add an event in seconds             | The new-event sheet: time, repeat, who it's for                      |
| `06-tasks`             | Chores and errands, assigned        | Tasks by due date, a person filter, an overdue task                  |
| `07-groceries`         | One list, sorted by store and aisle | Items grouped by store, then aisle                                   |
| `08-groceries-offline` | Works in the store with no signal   | Offline banner, changes waiting to sync                              |
| `09-family`            | Kids don't need logins              | Members, the invite code for the other parent                        |
| `10-today-dark`        | Dark mode that follows your iPhone  | Today in dark mode                                                   |
| `11-sign-in`           | One tap to get started              | Sign in with Google (the weakest image; use it last or leave it out) |

Captions are in `manifest.json`; treat them as a starting point and rewrite as needed.

## Using them in Astro

- **Use `<img>` (or Astro's `<Image>`), not inline SVG.** Every file uses the same filter and gradient ids (`fos-tab`, `fos-fade`, …). If several SVGs are inlined on one page, those ids collide, and the dark screen picks up the light screen's colors.
- **The text is live text in the system font.** On a Mac or iPhone it renders in San Francisco, as in the app. Elsewhere it falls back to Inter, Segoe UI or Roboto, which run slightly wider. If the page has to look the same everywhere, use the PNGs in `png/` instead.
- Always give `width`, `height` and the `alt` from the manifest.
- The framed and hero images have transparent backgrounds. They look best on the app's background (`#F2F2F4`) or on white.

## The app's look, for styling the page

- **Neutrals:**
  - background `#F2F2F4`, cards `#FFFFFF`
  - text `#17171A` / `#626269`, separators `#E6E6EA`
  - dark mode: `#000000` / `#1C1C1E` / `#F5F5F7`
- **Primary buttons** are near-black pills (`#17171A`) with white text. Tonal buttons are `#ECECEF`.
- **Member colors**, which are the brand (the icon is these four dots):
  - blue `#1D4ED8`, purple `#A855F7`, green `#059669`, orange `#EA580C`
  - gray `#8A8A93` means Everyone
  - each color pairs with a light background (`#DBE6FE`, `#F1E4FE`, `#D5F5E8`, `#FFE8D6`)
- **Type:**
  - the system font stack (`-apple-system, …, Inter, sans-serif`)
  - large titles 34/700 with −0.02em tracking
  - small uppercase section headers 13/600
- **Shape:** cards round at 16–18 px, buttons and chips are fully round pills, and the look is flat, with almost no shadows.

## Accuracy: what the page may and may not say

The app is real and in use. Keep the claims true:

- **Say:** iPhone app; shared calendar, tasks and groceries; live sync between phones; works offline; kids as profiles without logins; invite codes; dark mode; Sign in with Google; reminders as notifications.
- **Don't say:**
  - It isn't on the App Store. It reaches the family through TestFlight.
  - There's no Android version.
  - There's no Walmart cart integration yet; it's planned, not built. Walmart and Aldi in the mockups are just store names the family typed in, with no affiliation.
  - There are no push notifications; reminders are scheduled on the phone.
  - There's no Google Calendar sync.
- **The people are made up** (Dan, Maya, Lily, Theo), and so is all the data.
- **How it was built, if the page covers it:**
  - **App:** Expo / React Native and TypeScript.
  - **API:** ASP.NET Core on .NET 10, PostgreSQL, SignalR for live sync, on Google Cloud Run.
  - **Tests and CI:** about 440 automated tests, run in GitHub Actions CI.
  - **Credit:** the developer designed it and directed the build; Claude Code (an AI coding agent) wrote the code. Say so plainly rather than implying it was hand-written.

## Regenerating

Change names, events or copy in `generator/family.py`, `generator/screens.py` or `generator/build.py`, then run:

```sh
python3 docs/marketing/generator/build.py --png
```

It needs a Mac (it measures text with the system's San Francisco font), Python with Pillow, and Google Chrome for the PNGs. Leave off `--png` to write only the SVGs.
