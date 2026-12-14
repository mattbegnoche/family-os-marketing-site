/** One step of setting up a household. */
export interface Step {
  /** What the step does. */
  heading: string;
  /** The step, in a sentence. */
  text: string;
}

/** Getting a household set up, in order. */
export const STEPS = [
  {
    heading: "Create your household",
    text: "Sign in with Google and create your household.",
  },
  {
    heading: "Add the kids",
    text: "Add the kids as profiles and give everyone a color.",
  },
  {
    heading: "Invite the other parent",
    text: "Share the invite code with the other parent, and you're both in.",
  },
] as const satisfies readonly Step[];
