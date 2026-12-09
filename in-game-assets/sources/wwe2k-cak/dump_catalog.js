'use strict';
// Dump the full catalog of a .cak (all entries, not just payloads) as TSV.
const fs = require('fs');
const { openArchive } = require(
  '/home/hatch/workspace/tekken-fetch/cak-work/af-src/all-source/cak-foundry/electron/cak-reader.js');

for (const target of process.argv.slice(2)) {
  const session = openArchive(target, {});
  const out = target.replace(/\.cak$/, '-catalog.tsv');
  const lines = ['id\tname\tavailability\ttype\tstored\t expanded\texpanded\tcompressed\text_hash'.replace('\t expanded', '\texpanded')];
  lines[0] = 'id\tname\tavailability\ttype\tstored_size\texpanded_size\tcompressed\thash';
  for (const f of session.files) {
    lines.push([f.id, f.name, f.availability, f.type, f.storedSize, f.expandedSize, f.compressed ? 1 : 0, f.hash || ''].join('\t'));
  }
  fs.writeFileSync(out, lines.join('\n') + '\n');
  console.log(out, session.files.length, 'entries');
}
