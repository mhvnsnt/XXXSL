// Siren League — team pick page (league_core NUI)
// Data comes from the client Lua (server -> client -> here): the real team
// list with colours/fonts from TEAM_IDENTITY.md and the real roster rows.

const app = document.getElementById('app');
const teamsEl = document.getElementById('teams');
const rosterEl = document.getElementById('roster');
const rosterTitle = document.getElementById('rosterTitle');
const teamNote = document.getElementById('teamNote');
const pickSummary = document.getElementById('pickSummary');
const confirmBtn = document.getElementById('confirmBtn');
const venueName = document.getElementById('venueName');

let DATA = null;
let selectedTeam = null;
let selectedGirl = null;

function post(event, payload) {
  return fetch(`https://${GetParentResourceName()}/${event}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json; charset=UTF-8' },
    body: JSON.stringify(payload || {}),
  }).catch(() => {});
}

function swatches(team) {
  const wrap = document.createElement('div');
  wrap.className = 'swatches';
  ['home', 'away', 'alt'].forEach((k) => {
    const c = team.colors[k];
    const s = document.createElement('span');
    s.className = 'sw';
    s.style.background = c.jersey;
    s.title = `${k}: jersey ${c.jersey}, trim ${c.trim}, numbers ${c.numbers}`;
    const dot = document.createElement('i');
    dot.style.background = c.trim;
    s.appendChild(dot);
    wrap.appendChild(s);
  });
  return wrap;
}

function renderTeams() {
  teamsEl.innerHTML = '';
  DATA.teams.forEach((team) => {
    const btn = document.createElement('button');
    btn.className = 'teamCard' + (selectedTeam && selectedTeam.id === team.id ? ' selected' : '');
    const name = document.createElement('div');
    name.className = 'tname';
    name.textContent = team.name;
    name.style.fontFamily = `'${team.fonts.wordmark}', sans-serif`;
    const meta = document.createElement('div');
    meta.className = 'meta';
    const badge = document.createElement('span');
    badge.className = 'badge' + (team.forming ? ' forming' : '');
    const rows = team.rosterName ? (DATA.rosterByTeam[team.rosterName] || []) : [];
    const named = rows.filter((r) => r.status !== 'GAP').length;
    badge.textContent = team.forming ? 'FORMING' : `${named} PLAYERS`;
    meta.appendChild(badge);
    meta.appendChild(swatches(team));
    btn.appendChild(name);
    btn.appendChild(meta);
    btn.addEventListener('click', () => {
      selectedTeam = team;
      selectedGirl = null;
      renderTeams();
      renderRoster();
      updateSummary();
    });
    teamsEl.appendChild(btn);
  });
}

function renderRoster() {
  rosterEl.innerHTML = '';
  if (!selectedTeam) {
    rosterTitle.textContent = 'Choose a team';
    teamNote.textContent = '';
    return;
  }
  rosterTitle.textContent = selectedTeam.name;
  rosterTitle.style.fontFamily = `'${selectedTeam.fonts.wordmark}', sans-serif`;
  teamNote.textContent = selectedTeam.note || '';
  if (selectedTeam.forming || !selectedTeam.rosterName) {
    const p = document.createElement('p');
    p.className = 'empty';
    p.textContent = 'This team is still forming — its identity is set, but no girls are rostered to it yet. Signings come from the unassigned pool in MASTER_REGISTRY.md.';
    rosterEl.appendChild(p);
    return;
  }
  const rows = DATA.rosterByTeam[selectedTeam.rosterName] || [];
  rows.forEach((row) => {
    const isGap = row.status === 'GAP';
    const btn = document.createElement('button');
    btn.className = 'girl' + (isGap ? ' gap' : '') + (selectedGirl === row.girl ? ' selected' : '');
    const left = document.createElement('span');
    const gname = document.createElement('span');
    gname.className = 'gname';
    gname.textContent = isGap ? row.girl.replace(/^GAP — /, 'Open slot — ') : row.girl;
    const pos = document.createElement('span');
    pos.className = 'pos';
    pos.textContent = `  ·  BB ${row.basketball_position}  ·  FB ${row.football_position}`;
    left.appendChild(gname);
    left.appendChild(pos);
    const status = document.createElement('span');
    status.className = 'status';
    status.textContent = isGap ? 'OPEN SLOT' : row.status;
    btn.appendChild(left);
    btn.appendChild(status);
    if (!isGap) {
      btn.addEventListener('click', () => {
        selectedGirl = row.girl;
        renderRoster();
        updateSummary();
      });
    }
    rosterEl.appendChild(btn);
  });
}

function updateSummary() {
  if (selectedTeam && selectedGirl) {
    pickSummary.textContent = `${selectedGirl} — ${selectedTeam.name}`;
    confirmBtn.disabled = false;
  } else if (selectedTeam) {
    pickSummary.textContent = `${selectedTeam.name} — now pick your girl.`;
    confirmBtn.disabled = true;
  } else {
    pickSummary.textContent = 'No pick yet.';
    confirmBtn.disabled = true;
  }
}

confirmBtn.addEventListener('click', () => {
  if (!selectedTeam || !selectedGirl) return;
  post('confirmPick', { teamId: selectedTeam.id, girl: selectedGirl });
});
document.getElementById('closeBtn').addEventListener('click', () => post('close'));
window.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') post('close');
});

window.addEventListener('message', (event) => {
  const msg = event.data || {};
  if (msg.action === 'open') {
    DATA = msg.data;
    venueName.textContent = DATA.venueName || 'the league venue';
    selectedTeam = null;
    selectedGirl = null;
    renderTeams();
    renderRoster();
    updateSummary();
    app.classList.remove('hidden');
  } else if (msg.action === 'close') {
    app.classList.add('hidden');
  }
});
