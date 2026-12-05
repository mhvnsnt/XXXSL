// Route Battle HUD — pure display. All state comes from the server via
// the client Lua (league_routebattle:state / repStart / celebrate).

const hud = document.getElementById('hud');
const banner = document.getElementById('banner');
const toast = document.getElementById('toast');
const el = (id) => document.getElementById(id);

let bannerTimer = null;
let toastTimer = null;
let hitForceTimer = null;

// SLF shows a hit force meter on hits (0.1.2): flash the winning margin
// of the contact under the scorebar, then let it fade.
function showHitForce(force, outcome) {
  el('hitForceLabel').textContent = outcome === 'broken' ? 'BREAK FORCE' : 'HIT FORCE';
  el('hitForceVal').textContent = force;
  const box = el('hitForce');
  box.classList.remove('hidden');
  clearTimeout(hitForceTimer);
  hitForceTimer = setTimeout(() => box.classList.add('hidden'), 2600);
}

function showBanner(girl, move, sub, ms) {
  el('bannerGirl').textContent = girl || '';
  el('bannerMove').textContent = move || '';
  el('bannerSub').textContent = sub || '';
  banner.classList.remove('hidden');
  clearTimeout(bannerTimer);
  bannerTimer = setTimeout(() => banner.classList.add('hidden'), ms || 4200);
}

function showToast(text, ms) {
  toast.textContent = text;
  toast.classList.remove('hidden');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.add('hidden'), ms || 4500);
}

function renderState(st) {
  if (!st || st.phase === 'idle') {
    hud.classList.add('hidden');
    return;
  }
  hud.classList.remove('hidden');
  el('p1girl').textContent = st.p1 ? st.p1.girl : '—';
  el('p2girl').textContent = st.p2 ? st.p2.girl : '—';
  el('p1score').textContent = st.p1 ? st.p1.score : 0;
  el('p2score').textContent = st.p2 ? st.p2.score : 0;

  if (st.phase === 'lobby') {
    el('repLabel').textContent = 'ROUTE BATTLE';
    el('phaseLabel').textContent = st.p1 && st.p2 ? 'ready — /rbstart' : 'waiting for players';
    el('atkLabel').textContent = '';
  } else if (st.phase === 'live') {
    el('repLabel').textContent = st.overtime
      ? `JUMP BALL ${(st.otRep || 0) + 1} / ${st.maxOtReps || 5}`
      : `REP ${st.rep} / ${st.maxReps}`;
    el('phaseLabel').textContent = st.overtime ? 'sudden death' : `first to ${st.target}`;
    const atk = st.attackerSlot === 1 ? st.p1 : st.p2;
    const def = st.attackerSlot === 1 ? st.p2 : st.p1;
    el('atkLabel').textContent = atk && def ? `ON OFFENSE: ${atk.girl}  ·  DEFENDING: ${def.girl}` : '';
  } else if (st.phase === 'finished') {
    el('repLabel').textContent = 'FULL TIME';
    el('phaseLabel').textContent = st.draw
      ? `DRAW — ${st.winReason || 'no winner'}`
      : (st.winner ? `${st.winner.girl} wins — ${st.winner.reason}` : '');
    el('atkLabel').textContent = '/rbreset for a rematch';
  }
}

window.addEventListener('message', (event) => {
  const msg = event.data || {};
  if (msg.action === 'state') {
    renderState(msg.state);
  } else if (msg.action === 'repStart') {
    const i = msg.info;
    if (i.overtime) {
      showToast(`JUMP BALL ${(i.otRep || 0) + 1} / ${i.maxOtReps || 5} — ${i.attackerGirl} vs ${i.defenderGirl}. Winner takes the match.`, 3000);
    } else {
      showToast(`Rep ${i.rep}: ${i.attackerGirl} on offense vs ${i.defenderGirl}`, 3000);
    }
  } else if (msg.action === 'hitForce') {
    showHitForce(msg.force, msg.outcome);
  } else if (msg.action === 'celebrate') {
    if (msg.kind === 'match') {
      showBanner(msg.girl, msg.moveName, msg.nickname ? `"${msg.nickname}" — MATCH WINNER` : 'MATCH WINNER', 6000);
    } else {
      showBanner(msg.girl, msg.moveName, msg.nickname ? `"${msg.nickname}"` : '', 3500);
    }
  } else if (msg.action === 'toast') {
    showToast(msg.text, 4500);
  }
});
