'use strict';
// Thin driver: extract RAW (uncompressed) entries from a .cak using
// AuroraForge cak-reader.js for the catalog. Compressed entries need
// oo2core_9_win64.dll (game's own Oodle lib) — not on this VM.
const fs = require('fs');
const path = require('path');
const { openArchive } = require(
  '/home/hatch/workspace/tekken-fetch/cak-work/af-src/all-source/cak-foundry/electron/cak-reader.js');

const target = process.argv[2];
const outRoot = process.argv[3];
const session = openArchive(target, {});
const fd = fs.openSync(session.archivePath, 'r');
let n = 0;
for (const f of session.files) {
  if (!f.extractable || f.compressed) continue;
  const out = path.join(outRoot, f.name);
  fs.mkdirSync(path.dirname(out), { recursive: true });
  const buf = Buffer.alloc(f.storedSize);
  fs.readSync(fd, buf, 0, f.storedSize, Number(BigInt(f.offset)));
  fs.writeFileSync(out, buf);
  console.log('extracted', f.name, f.storedSize);
  n += 1;
}
fs.closeSync(fd);
console.log('RAW EXTRACTED:', n);
