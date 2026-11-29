import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";
import { z } from "astro/zod";

const reisen = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/reisen" }),
  schema: z.object({
    titel: z.string(),
    zeitraum: z.string(),
    art: z.string(),
    kurz: z.string(),
    kennzahlen: z.array(z.string()).default([]),
    link: z.string().url(),
    passwort: z.boolean().default(false),
    reihenfolge: z.number().default(0),
  }),
});

export const collections = { reisen };
