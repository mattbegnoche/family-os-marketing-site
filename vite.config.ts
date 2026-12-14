import { getViteConfig } from "astro/config";

type AstroViteConfig = Parameters<typeof getViteConfig>[0];

const config: AstroViteConfig & { test: { include: string[] } } = {
  test: {
    include: ["tests/**/*.test.ts"],
  },
};

export default getViteConfig(config);
