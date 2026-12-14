/** One question and its answer. */
export interface Faq {
  /** The question, as a visitor would ask it. */
  question: string;
  /** A plain, true answer. */
  answer: string;
}

/** Straight answers to what people ask first. Each one keeps a fact the site must not blur. */
export const FAQS = [
  {
    question: "Can I download FamilyOS from the App Store?",
    answer:
      "No. FamilyOS isn't on the App Store. It's distributed privately through Apple's TestFlight.",
  },
  {
    question: "Is there an Android version?",
    answer: "No. FamilyOS is iPhone only.",
  },
  {
    question: "Does it send push notifications?",
    answer:
      "No. Reminders are scheduled on the phone itself, and arrive as notifications from five minutes to a day before.",
  },
  {
    question: "Does it sync with Google Calendar?",
    answer:
      "No. You sign in with Google, but there's no Google Calendar sync. FamilyOS keeps its own shared calendar.",
  },
  {
    question: "Does it connect to Walmart or Aldi?",
    answer:
      "No. Walmart and Aldi in the screenshots are store names a family typed in. There's no integration and no affiliation.",
  },
  {
    question: "Are the people in the screenshots real?",
    answer: "No. All names and data in the screenshots are made up.",
  },
] as const satisfies readonly Faq[];
