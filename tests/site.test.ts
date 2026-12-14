import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vite-plus/test";

const FEATURE_IDS = [
  "today",
  "calendar",
  "repeats",
  "tasks",
  "groceries",
  "offline",
  "family",
  "dark-mode",
] as const;

const DIST = path.resolve("dist");

const htmlFiles = (dir: string): string[] =>
  readdirSync(dir).flatMap((name) => {
    const full = path.join(dir, name);
    if (statSync(full).isDirectory()) return htmlFiles(full);
    return name.endsWith(".html") ? [full] : [];
  });

const resolvesInDist = (href: string): boolean => {
  const pathname = decodeURI(href.split(/[?#]/)[0]);
  const target = path.join(DIST, pathname);
  return (
    existsSync(path.join(target, "index.html")) ||
    existsSync(`${target.replace(/\/$/, "")}.html`) ||
    (existsSync(target) && statSync(target).isFile())
  );
};

if (!existsSync(DIST)) {
  throw new Error("[site.test] No dist/ folder. Run `pnpm build` before the tests.");
}

const pages = htmlFiles(DIST).map((file) => ({
  name: path.relative(DIST, file),
  html: readFileSync(file, "utf8"),
}));

describe.each(pages)("$name", ({ html }) => {
  it("has exactly one h1", () => {
    expect(html.match(/<h1[\s>]/g) ?? []).toHaveLength(1);
  });

  it("gives every image an alt attribute, empty when decorative", () => {
    const missing = (html.match(/<img\b[^>]*>/g) ?? []).filter(
      (tag) => !/\salt(=|\s|>)/.test(tag),
    );
    expect(missing).toEqual([]);
  });

  it("links only to pages and files that exist", () => {
    const hrefs = [...html.matchAll(/\shref="(\/[^"]*)"/g)].map(([, href]) => href);
    const broken = hrefs.filter((href) => !href.startsWith("//") && !resolvesInDist(href));
    expect(broken).toEqual([]);
  });

  it("only links to anchors on the page", () => {
    const ids = new Set([...html.matchAll(/\sid="([^"]+)"/g)].map(([, id]) => id));
    const anchors = [...html.matchAll(/\shref="#([^"]+)"/g)].map(([, id]) => id);
    expect(anchors.filter((id) => !ids.has(id))).toEqual([]);
  });

  it("never talks about how the app was made", () => {
    expect(html).not.toMatch(
      /claude|coding agent|hand[- ](coded|written|crafted)|pull requests?|automated tests|design decisions|how it was built|behind the build/i,
    );
    expect(html).not.toMatch(/\bAI\b/);
  });

  it("never says how long the app took to design or build", () => {
    expect(html).not.toMatch(
      /\b(\d+|one|two|three|four|five|six|seven|eight|nine|ten|a few|several)[\s-]+(weeks?|months?)\b|design doc/i,
    );
  });

  it("never claims who or how many use it", () => {
    expect(html).not.toMatch(/\bin (daily )?use by\b|\bused by\b|\bhouseholds\b/i);
  });
});

describe("features page", () => {
  const features = pages.find(({ name }) => name === "features/index.html");

  it("is built", () => {
    expect(features).toBeDefined();
  });

  it.each(FEATURE_IDS)("has a section for %s", (id) => {
    expect(features?.html).toMatch(new RegExp(`<section[^>]*\\sid="${id}"`));
  });
});
