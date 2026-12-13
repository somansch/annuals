import { defineCollection, z } from "astro:content";
import { glob } from "astro/loaders";

// One Markdown file per page and language: docs/<language>/<page>.md
const docs = defineCollection({
  loader: glob({ pattern: "*/*.md", base: "./src/content/docs" }),
  schema: z.object({
    title: z.string(),
    description: z.string().optional(),
  }),
});

export const collections = { docs };
