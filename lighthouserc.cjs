// The assertions live in lighthouserc.stacki.json, which Stacki's Audits panel
// edits. This file only makes per-page exemptions:
// - /404 is noindex on purpose, so it skips the two audits about being indexed.
const { assertions } = require("./lighthouserc.stacki.json").ci.assert;

const without = (...audits) =>
  Object.fromEntries(
    Object.entries(assertions).filter(([audit]) => !audits.includes(audit)),
  );

// /404 is exempt at any depth, for sites with one per language.
const notFound = "/404(\\.html|/(index\\.html)?)?$";

// Every matching entry applies, so each URL must match exactly one.
const others = `^(?!.*${notFound.slice(1)}).*$`;

module.exports = {
  ci: {
    assert: {
      assertMatrix: [
        { matchingUrlPattern: others, assertions },
        {
          matchingUrlPattern: notFound,
          assertions: without("categories:seo", "is-crawlable"),
        },
      ],
    },
  },
};
