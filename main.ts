// Entry point for the news-image-20261204 poster.
// Deterministic: copies the poster shipped next to this file to
// /output/entry.png, creating the output directory first.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
mkdirSync("/output", { recursive: true });
copyFileSync(join(here, "entry.png"), "/output/entry.png");
console.log("Wrote /output/entry.png");
