import { existsSync, readFileSync } from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vite-plus/test";

const DIST = path.resolve("dist");
const MIN_ALT_LENGTH = 20;

if (!existsSync(DIST)) {
  throw new Error("[data.test] No dist/ folder. Run `pnpm build` before the tests.");
}

const read = (route: string): string => readFileSync(path.join(DIST, route), "utf8");

const home = read("index.html");
const features = read("features/index.html");

const images = [...features.matchAll(/<img\b[^>]*>/g)].map(([tag]) => ({
  src: tag.match(/\bsrc="([^"]*)"/)?.[1] ?? "",
  alt: tag.match(/\balt="([^"]*)"/)?.[1] ?? "",
  width: tag.match(/\bwidth="([^"]*)"/)?.[1],
  height: tag.match(/\bheight="([^"]*)"/)?.[1],
}));

describe("screens", () => {
  it("are all served as SVG", () => {
    const sources = [...new Set(images.map(({ src }) => src))];
    expect(sources.length).toBeGreaterThanOrEqual(10);
    expect(sources.every((src) => src.endsWith(".svg"))).toBe(true);
  });

  it("have descriptive alt text", () => {
    for (const { alt } of images) {
      expect(alt.trim().length).toBeGreaterThanOrEqual(MIN_ALT_LENGTH);
    }
  });

  it("keep their framed dimensions", () => {
    for (const { width, height } of images) {
      expect(width).toBe("424");
      expect(height).toBe("872");
    }
  });
});

describe("features", () => {
  it("tells the eight features in the site's order", () => {
    const ids = [...features.matchAll(/<section[^>]*\sid="([^"]+)"/g)].map(
      ([, id]) => id,
    );
    expect(ids).toEqual([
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

  it("has copy for every feature", () => {
    for (const heading of [
      "Everything that matters today, on one screen.",
      "See who has what at a glance.",
      "Set it once. It repeats.",
      "Chores and errands, assigned.",
      "One list, sorted by store and aisle.",
      "Works in the store with no signal.",
      "Kids don't need logins.",
      "Easy on the eyes at night.",
    ]) {
      expect(features).toContain(heading);
    }
  });
});

describe("members", () => {
  it("matches the made-up household in the screenshots", () => {
    for (const name of ["Dan", "Maya", "Lily", "Theo", "Everyone"]) {
      expect(features).toContain(name);
    }
  });
});

describe("facts the site must keep straight", () => {
  it.each([
    ["the App Store", /No App Store.*TestFlight/],
    ["Android", /No Android/],
    ["push notifications", /No push notifications/],
    ["Google Calendar", /No Google Calendar sync/],
    ["Walmart and Aldi", /No Walmart or Aldi integration/],
  ])("says plainly there's no %s", (_, pattern) => {
    expect(features).toMatch(pattern);
  });
});

describe("faq", () => {
  it("answers the first questions plainly", () => {
    for (const question of [
      "Can I download FamilyOS from the App Store?",
      "Is there an Android version?",
      "Does it send push notifications?",
      "Does it sync with Google Calendar?",
      "Does it connect to Walmart or Aldi?",
      "Are the people in the screenshots real?",
    ]) {
      expect(home).toContain(question);
    }
  });
});

describe("copy reads as product marketing", () => {
  const copy = `${home} ${features}`;

  it("never mentions how the app was made", () => {
    expect(copy).not.toMatch(/claude|coding agent|\bAI\b|pull request|code review/i);
  });

  it("never speaks in the developer's first person", () => {
    const voice = copy.replace(/[^.?!]*\?/g, "");
    expect(voice).not.toMatch(/\b(I|my|me)\b/);
  });
});
