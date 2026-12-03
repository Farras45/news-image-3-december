// News-image entry: copies the rendered front page (entry.png, beside this
// file) into the output directory. Node 22, standard library only, no network.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// The grader runs it twice with /output as the target; both runs must write
// identical bytes. The output directory is shared/mounted by the grader, so
// this program never removes it — it only creates it when missing and writes
// entry.png inside it.

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const source = resolve(dirname(fileURLToPath(import.meta.url)), "entry.png");
const targetDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(targetDir, "entry.png");

const bytes = readFileSync(source);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!pngMagic.every((v, i) => bytes[i] === v)) {
  console.error("entry.png is not a PNG (bad magic bytes)");
  process.exit(1);
}
if (bytes.length > 1048576) {
  console.error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
  process.exit(1);
}

if (!existsSync(targetDir)) mkdirSync(targetDir, { recursive: true });
copyFileSync(source, target);
const written = statSync(target).size;
console.log(`copied entry.png (${written} bytes) to ${target}`);
