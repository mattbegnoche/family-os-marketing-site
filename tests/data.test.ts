import { describe, expect, it } from "vite-plus/test";
import { SCREENS, type ScreenId } from "@/data/screens.ts";
import { FEATURES } from "@/data/features.ts";
import { MEMBERS, MEMBER_COLORS } from "@/data/members.ts";
import { DOES, DOESNT } from "@/data/facts.ts";
import { FAQS } from "@/data/faq.ts";

const MIN_ALT_LENGTH = 20;

const featureScreens = (): ScreenId[] =>
  FEATURES.flatMap(({ visual }) =>
    visual.variant === "single" ? [visual.screen] : [...visual.screens],
  );

describe("screens", () => {
  it.each(Object.entries(SCREENS))("%s has descriptive alt text", (_, screen) => {
    expect(screen.alt.trim().length).toBeGreaterThanOrEqual(MIN_ALT_LENGTH);
  });

  it.each(Object.entries(SCREENS))("%s is a framed phone image", (_, screen) => {
    expect(screen.src.width).toBeGreaterThan(0);
    expect(screen.src.height).toBeGreaterThan(screen.src.width);
  });
});

describe("features", () => {
  it("tells the eight features in the site's order", () => {
    expect(FEATURES.map(({ id }) => id)).toEqual([
      "today",
      "calendar",
      "repeats",
      "tasks",
      "groceries",
      "offline",
      "family",
      "dark-mode",
    ]);
  });

  it("only shows screens that exist", () => {
    for (const id of featureScreens()) expect(SCREENS).toHaveProperty(id);
  });

  it("shows every screen at least once", () => {
    expect(new Set(featureScreens())).toEqual(new Set(Object.keys(SCREENS)));
  });

  it("uses member colors only", () => {
    for (const { color } of FEATURES) expect(MEMBER_COLORS).toContain(color);
  });

  it("has copy for every field", () => {
    for (const feature of FEATURES) {
      for (const field of [feature.name, feature.headline, feature.text, feature.summary]) {
        expect(field.trim()).not.toBe("");
      }
    }
  });
});

describe("members", () => {
  it("matches the made-up household in the screenshots", () => {
    expect(MEMBERS.map(({ name, color }) => `${name}:${color}`)).toEqual([
      "Dan:blue",
      "Maya:purple",
      "Lily:green",
      "Theo:orange",
      "Everyone:gray",
    ]);
  });
});

describe("facts the site must keep straight", () => {
  const doesnt = DOESNT.join(" ");

  it.each([
    ["the App Store", /App Store.*TestFlight/],
    ["Android", /No Android/],
    ["push notifications", /No push notifications/],
    ["Google Calendar", /No Google Calendar sync/],
    ["Walmart and Aldi", /No Walmart or Aldi integration/],
  ])("says plainly there's no %s", (_, pattern) => {
    expect(doesnt).toMatch(pattern);
  });

  it("never claims a missing capability", () => {
    const claims = [...DOES, ...FEATURES.flatMap((f) => [f.headline, f.text, f.summary])].join(" ");
    expect(claims).not.toMatch(/App Store|Android|push notification|Google Calendar|Walmart|Aldi/i);
  });
});

describe("copy reads as product marketing", () => {
  const copy = [
    ...FAQS.flatMap(({ question, answer }) => [question, answer]),
    ...FEATURES.flatMap(({ headline, text, summary }) => [headline, text, summary]),
    ...DOES,
    ...DOESNT,
  ].join(" ");

  it("never mentions how the app was made", () => {
    expect(copy).not.toMatch(/claude|coding agent|\bAI\b|pull request|code review/i);
  });

  it("never speaks in the developer's first person", () => {
    const voice = copy.replace(/[^.?!]*\?/g, "");
    expect(voice).not.toMatch(/\b(I|my|me)\b/);
  });
});
