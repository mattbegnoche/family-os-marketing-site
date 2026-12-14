/** The app's member colors: the four people on the icon, and gray for Everyone. */
export const MEMBER_COLORS = ["blue", "purple", "green", "orange", "gray"] as const;

/** A member color from the app. */
export type MemberColor = (typeof MEMBER_COLORS)[number];

/** One person, or Everyone, as the app shows them. */
export interface Member {
  /** Name as it appears in the app. */
  name: string;
  /** The member's color. */
  color: MemberColor;
}

/** The made-up household in every screenshot, in the app's order: parents first, Everyone last. */
export const MEMBERS = [
  { name: "Dan", color: "blue" },
  { name: "Maya", color: "purple" },
  { name: "Lily", color: "green" },
  { name: "Theo", color: "orange" },
  { name: "Everyone", color: "gray" },
] as const satisfies readonly Member[];
