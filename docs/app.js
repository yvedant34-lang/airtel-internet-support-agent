// Public web-call key: it can only start calls to this account's agents, from this site, within a daily limit.
const AGENT_ID = '7cee22a6-d677-4df4-9f49-64d67f6147b5';
const PUBLIC_KEY = 'pk_6c39b80c3e05729ebabc245d41433648';

const $ = id => document.getElementById(id);
const ui = { start: $('start'), mute: $('mute'), end: $('end'), status: $('status'), log: $('log'), clock: $('clock'), mark: $('mark'), ticket: $('ticket'), ticketId: $('ticketid'), handoff: $('handoff'), handoffText: $('handofftext'), pick: $('pick'), who: $('who'), cue: $('cue') };
const ERRORS = {
  microphone_denied: 'The microphone is blocked here. Allow it in your browser settings, or open this page in Chrome.',
  no_microphone: 'No microphone was found. Connect one, then start again.',
  other_tab: 'A call is already open in another tab. End it there first, so two voices do not overlap.',
  at_capacity: 'The call limit is reached for now. Try again in a few minutes.',
  mint_failed: 'The call could not be set up. Check your connection and try again.',
  connect_failed: 'The call could not connect. Check your connection and try again.',
  call_rejected: 'The agent did not take the call. Try again in a moment.',
  autoplay_blocked: 'Your browser blocked the sound. Press start call again.'
};
let call, timer, startedAt, failed, release;
let caller = ui.pick.querySelector('[aria-pressed=true]').dataset;

ui.pick.addEventListener('click', e => {
  const b = e.target.closest('button');
  if (!b) return;
  for (const x of ui.pick.children) x.setAttribute('aria-pressed', x === b);
  caller = b.dataset;
  ui.who.replaceChildren(`Mobile ${caller.m} `, Object.assign(document.createElement('i'), { textContent: '•' }), ` Account number, last 4: ${caller.a}`);
});

// One call at a time in this browser: two open tabs would talk over each other.
function takeLine() {
  if (!navigator.locks) return Promise.resolve(true);
  return new Promise(ok => navigator.locks.request('support-call', { ifAvailable: true }, lock => {
    if (!lock) return ok(false);
    ok(true);
    return new Promise(done => { release = done; });
  }));
}
function freeLine() { if (release) release(); release = null; }

// Tells a tester what to say next, from the agent's last words.
function cue(lines) {
  const last = lines.filter(l => l.role === 'assistant').pop();
  const t = last ? last.text : '', digits = s => s.replace(/\s/g, '').split('').join(' ');
  const c = /(could not find|no account)/i.test(t) ? `This demo only knows its test callers. Say “${digits(caller.m)}”`
    : /last (4|four) digits/i.test(t) ? `Say “${digits(caller.a)}”`
    : /is that right/i.test(t) ? 'If the number is right, say “yes”'
    : /what is wrong/i.test(t) ? `Say “${caller.p}”`
    : /mobile number/i.test(t) ? `Say “${digits(caller.m)}”` : '';
  ui.cue.hidden = !c;
  ui.cue.textContent = c;
  say(c || 'Connected. Speak normally, you can interrupt.');
}

function say(text, bad) { ui.status.textContent = text; ui.status.classList.toggle('bad', !!bad); }

function view(state) { // idle | wait | live
  document.body.classList.toggle('wait', state === 'wait');
  document.body.classList.toggle('live', state === 'live');
  ui.start.hidden = state === 'live';
  ui.start.disabled = state === 'wait';
  ui.start.textContent = state === 'wait' ? 'Connecting' : startedAt ? 'Call again' : 'Start call';
  ui.mute.hidden = state !== 'live';
  ui.end.hidden = state === 'idle';
  ui.end.textContent = state === 'wait' ? 'Cancel' : 'End call';
  if (state === 'idle') { freeLine(); ui.cue.hidden = true; }
  if (state !== 'live') { ui.mark.style.setProperty('--v', 0); clearInterval(timer); setMuted(false); }
}

function setMuted(on) {
  if (call && call.getState() === 'active') call.setMuted(on);
  ui.mute.setAttribute('aria-pressed', on);
  ui.mute.textContent = on ? 'Unmute' : 'Mute';
}

function tick() {
  const s = Math.floor((Date.now() - startedAt) / 1000);
  ui.clock.textContent = `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
}

// The agent reads the ID one character at a time: "A, T, 4, 2, 9, 1, 5".
function findTicket(lines) {
  for (const l of lines) {
    if (l.role !== 'assistant' || l.interim) continue;
    const m = l.text.match(/\bA[\s,.\-]*T((?:[\s,.\-]*\d){5})(?!\d)/i);
    if (m) return 'AT-' + m[1].replace(/\D/g, '');
  }
  return '';
}

// When a caller asks for a person, the agent says a short summary and then this fixed line.
const NO_TRANSFER = /(?:I['’]m sorry,? )?I can(?:['’]t|not) connect you to a person right now|माफ़ कीजिए,? अभी किसी person से connect/i;
function findHandoff(lines) {
  for (let i = lines.length - 1; i >= 0; i--) {
    if (lines[i].role !== 'assistant' || lines[i].interim) continue;
    const at = lines[i].text.search(NO_TRANSFER);
    if (at < 0) continue;
    if (at > 0) return lines[i].text.slice(0, at).trim();
    const before = lines[i - 1];
    return before && before.role === 'assistant' ? before.text.trim() : '';
  }
  return '';
}

function draw() {
  const lines = call.getTranscript();
  const stick = ui.log.scrollHeight - ui.log.scrollTop - ui.log.clientHeight < 60;
  ui.log.replaceChildren(...lines.map(l => {
    const row = document.createElement('div'), who = document.createElement('span'), text = document.createElement('p');
    row.className = `line ${l.role}${l.interim ? ' interim' : ''}`;
    who.textContent = l.role === 'user' ? 'You' : 'Agent';
    text.textContent = l.text;
    row.append(who, text);
    return row;
  }));
  if (stick) ui.log.scrollTop = ui.log.scrollHeight;
  if (document.body.classList.contains('live')) cue(lines);
  const id = findTicket(lines);
  ui.ticket.hidden = !id;
  ui.ticketId.textContent = id;
  const note = findHandoff(lines);
  ui.handoff.hidden = !note;
  ui.handoffText.textContent = note;
}

function fail(e) {
  if (failed) return;
  failed = true;
  view('idle');
  say(ERRORS[e && e.code] || 'The call stopped. Try again.', true);
}

function create() {
  const c = new BolnaWebCall({ publicKey: PUBLIC_KEY, agentId: AGENT_ID, transcript: 'interim' });
  c.on('call-start', () => {
    startedAt = Date.now();
    document.body.classList.add('called');
    view('live'); tick();
    timer = setInterval(tick, 1000);
    say('Connected. Say your mobile number when asked.');
    if (matchMedia('(max-width:720px)').matches) document.querySelector('.talk').scrollIntoView({ block: 'start' });
  });
  c.on('volume-level', v => ui.mark.style.setProperty('--v', Math.min(1, v * 2).toFixed(2)));
  c.on('transcript', draw);
  c.on('error', fail);
  c.on('call-end', ({ reason }) => {
    if (reason === 'failed') return fail();
    if (failed) return;
    view('idle');
    say(startedAt ? 'Call ended. Thank you for trying it.' : 'Call cancelled.');
  });
  return c;
}

ui.start.addEventListener('click', async () => {
  if (!window.BolnaWebCall) return say('The call tool did not load. Refresh the page and try again.', true);
  call = call || create();
  failed = false; startedAt = 0;
  ui.ticket.hidden = ui.handoff.hidden = true;
  ui.log.replaceChildren();
  ui.clock.textContent = 'Connecting';
  view('wait');
  if (!await takeLine()) { ui.clock.textContent = 'Not started'; return fail({ code: 'other_tab' }); }
  say('Allow the microphone if your browser asks.');
  // Ask for the microphone first: a blocked one must not use up a call slot.
  let mic;
  try { mic = await navigator.mediaDevices.getUserMedia({ audio: true }); }
  catch (e) { ui.clock.textContent = 'Not started'; return fail({ code: e && e.name === 'NotFoundError' ? 'no_microphone' : 'microphone_denied' }); }
  if (!document.body.classList.contains('wait')) return mic.getTracks().forEach(t => t.stop());
  try { await call.start(); } catch (e) { if (document.body.classList.contains('wait')) fail(e); }
  mic.getTracks().forEach(t => t.stop());
  if (!startedAt) ui.clock.textContent = 'Not started';
});
ui.end.addEventListener('click', () => {
  if (!call) return;
  const idle = document.body.classList.contains('wait') && ['idle', 'ended'].includes(call.getState());
  if (idle) { view('idle'); ui.clock.textContent = 'Not started'; return say('Call cancelled.'); }
  call.stop();
});
ui.mute.addEventListener('click', () => setMuted(!call.isMuted()));
