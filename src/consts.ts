/** Site name. Appended to every page title and used as `og:site_name`. */
export const SITE_NAME = "FamilyOS";
/** Fallback meta description for pages that don't set their own. */
export const SITE_DESCRIPTION =
  "FamilyOS is an iPhone app that gives a family one shared calendar, task list and grocery list. Both parents see each other's changes within seconds, it works with no signal, and kids are on the calendar without needing a login.";
/** Canonical origin. Resolves canonical URLs, social images, and the sitemap. Set the real domain before launch. */
export const SITE_URL = "https://family-os-marketing-site.workers.dev";
/** BCP 47 locale tag used to format dates and numbers. */
export const SITE_LOCALE = "en-US";
/** Routes excluded from search and the sitemap. Surrounding slashes are ignored. */
export const NOINDEX_ROUTES: string[] = ["/404", "/example-components"];
/** Main navigation, shared by the nav and the footer. */
export const NAV_LINKS: readonly { label: string; href: string }[] = [
  { label: "Features", href: "/features" },
  { label: "How it works", href: "/#how-it-works" },
  { label: "FAQ", href: "/#faq" },
];
