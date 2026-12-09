'use strict';
// Thin driver around AuroraForge cak-foundry cak-reader.js (their library).
// Lists a .cak catalog: summary + every payload entry.
const { openArchive, publicSummary, searchFiles } = require(
  '/home/hatch/workspace/tekken-fetch/cak-work/af-src/all-source/cak-foundry/electron/cak-reader.js');

const target = process.argv[2];
const session = openArchive(target, {});
console.log(JSON.stringify(publicSummary(session), null, 1));
const res = searchFiles(session, { scope: 'all', pageSize: 250 });
let items = res.items;
let page = 0;
while ((page + 1) * 250 < res.total) {
  page += 1;
  items = items.concat(searchFiles(session, { scope: 'all', pageSize: 250, page }).items);
}
console.log('TOTAL LISTED:', items.length);
const byType = {};
for (const f of items) {
  byType[f.type || '(none)'] = (byType[f.type || '(none)'] || 0) + 1;
}
console.log('BY TYPE:', JSON.stringify(byType));
for (const f of items) {
  console.log([f.id, f.availability, f.type, f.storedSize, f.expandedSize, f.compressed ? 'oodle?' : 'raw', f.name].join('\t'));
}
