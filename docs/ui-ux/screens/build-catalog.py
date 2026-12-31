"""Build ../catalog.html from the screen files in this directory and ../SCREENS.md.

Usage: python docs/ui-ux/screens/build-catalog.py
"""
import base64, html, json, pathlib, re

SRC = pathlib.Path(__file__).resolve().parent
D = SRC.parent

css = (D / 'borrowbay.css').read_text(encoding='utf-8')
for name in ('hanken-grotesk-latin.woff2', 'hanken-grotesk-latin-ext.woff2'):
    data = base64.b64encode((D / 'fonts' / name).read_bytes()).decode()
    assert f'url("fonts/{name}")' in css
    css = css.replace(f'url("fonts/{name}")', f'url(data:font/woff2;base64,{data})')
js = (D / 'mockup.js').read_text(encoding='utf-8')
font_faces = ''.join(re.findall(r'@font-face\s*{[^}]*}', css))

# caption for each screen file, grouped by the checklist item number
SCREENS = {
    '01-reservation-review': 'Review card before Confirm',
    '02-start': 'Empty conversation',
    '03-waiting': 'Reply pending',
    '04-citations': 'Sources open and closed',
    '04b-library-citations': 'Four sources from the library',
    '05-rule-answers': 'Rule answers and no approved answer',
    '05b-checked-answer': 'Instrument rule first, removed statement, one part only',
    '06-availability': 'Free, occupied, own booking, missing time',
    '06b-missing-details': 'Missing instrument, missing instrument and time',
    '07-saved': 'Saved booking',
    '07b-confirm-again': 'Second Confirm',
    '07c-back': 'Back from the review',
    '07d-already-closed': 'Second Back, or a late Confirm',
    '08-my-bookings': 'List, lookup, no match',
    '08b-no-bookings': 'Empty list, lookup of a cancelled booking',
    '09-cancel-review': 'Which booking, then cancel review',
    '09b-cancelled': 'Cancelled, slot free again',
    '09c-cancel-back': 'Back from the cancel review',
    '09d-which-instrument': 'Which booking, different instruments',
    '10-occupied': 'Slot taken before the review',
    '10b-taken-at-confirm': 'Slot taken at Confirm',
    '10c-no-longer-active': 'Booking not active at Confirm',
    '10d-rebooked': 'Booked again after cancel',
    '10e-no-active-match': 'No active booking to cancel',
    '11-refusals': 'Requests outside the rules',
    '11b-slot-rules': 'Availability outside the rules, two reasons',
    '11c-not-run': 'Unknown instrument, two requests, no matching request',
    '12-replaced-review': 'Review closed by a new message',
    '12b-member-switch': 'Member switched',
    '12c-reset-confirm': 'Reset confirmation',
    '12d-after-reset': 'After Reset',
    '12e-chat-ended': 'Chat ended after a restart',
    '13-model-unavailable': 'Model unavailable',
    '13b-invalid-reply': 'Invalid reply',
    '13c-retrying': 'Retrying',
    '14-read-failure': 'Schedule cannot be read',
    '14b-save-failure': 'Confirm not saved, review still open',
    '14c-reset-failure': 'Reset not saved',
    '14d-no-answer-message': 'No answer to a message',
    '14e-no-answer-confirm': 'No answer to Confirm',
    '14f-no-answer-reset': 'No answer to Reset',
    '15-answer-evidence': 'Evidence closed and open',
    '15b-answer-evidence-fallback': 'Evidence with a fallback',
}
found = sorted(p.stem for p in SRC.glob('[0-1]*.html'))
assert found == sorted(SCREENS), set(found) ^ set(SCREENS)

# control -> result screen, taken from the sequences the screens already show
FLOWS = {
    '01-reservation-review': {'Confirm': '07-saved', 'Back': '07c-back'},
    '09-cancel-review': {'Confirm': '09b-cancelled', 'Back': '09c-cancel-back'},
    '12c-reset-confirm': {'Keep bookings': '07-saved', 'Reset': '12d-after-reset'},
    '13-model-unavailable': {'Retry': '13c-retrying'},
    '13b-invalid-reply': {'Retry': '13c-retrying'},
    '14-read-failure': {'Retry': '13c-retrying'},
    '14b-save-failure': {'Confirm': '07-saved', 'Back': '07c-back', 'Retry': '07-saved'},
    '14c-reset-failure': {'Keep bookings': '07-saved', 'Retry': '12d-after-reset'},
    '14e-no-answer-confirm': {'Confirm': '07-saved', 'Back': '07c-back', 'Retry': '07-saved'},
    '14f-no-answer-reset': {'Keep bookings': '07-saved', 'Retry': '12d-after-reset'},
}

screens = {}
for key, caption in SCREENS.items():
    src = (SRC / f'{key}.html').read_text(encoding='utf-8')
    body = re.search(r'<body[^>]*>(.*)</body>', src, re.S).group(1)
    screens[key] = {
        'caption': caption,
        'title': html.unescape(re.search(r'<title>(.*?)</title>', src).group(1)).replace(' · BorrowBay', ''),
        # autofocus would pull the catalog's scroll position to this frame
        'body': body.replace(' autofocus', ''),
        'flows': FLOWS.get(key, {}),
    }

md = (D / 'SCREENS.md').read_text(encoding='utf-8')

def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    return re.sub(r'`(.+?)`', r'<code>\1</code>', text)

groups = []
for num, name, rest in re.findall(r'^- \[x\] \*\*(\d+)\. (.+?)\.\*\* (.*?) Files?: ', md, re.M):
    keys = [k for k in SCREENS if int(k[:2]) == int(num)]
    groups.append({'n': int(num), 'name': name, 'note': rest, 'keys': keys})
assert [g['n'] for g in groups] == list(range(1, 16))

def section(title):
    return re.search(rf'^## {title}\n(.*?)(?=^## |\Z)', md, re.M | re.S).group(1).strip()

def render(block):
    out, rows, items = [], [], []
    for line in block.splitlines() + ['']:
        if line.startswith('|'):
            rows.append([c.strip() for c in line.strip('|').split('|')])
            continue
        if line.startswith('- '):
            items.append(line[2:])
            continue
        if rows:
            head, body = rows[0], rows[2:]
            out.append('<table><thead><tr>' + ''.join(f'<th scope="col">{inline(c)}</th>' for c in head) + '</tr></thead><tbody>'
                       + ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in body) + '</tbody></table>')
            rows = []
        if items:
            out.append('<ul>' + ''.join(f'<li>{inline(i)}</li>' for i in items) + '</ul>')
            items = []
        if line:
            out.append(f'<p>{inline(line)}</p>')
    return ''.join(out)

notes = ''.join(f'<h3>{t}</h3>{render(section(t))}' for t in (
    'Design defaults for points that the sources leave open', 'Requirements for the build', 'Content that the sources do not give'))

nav = ''.join(f'<li><a href="#item-{g["n"]}">{g["n"]}. {html.escape(g["name"])}</a></li>' for g in groups)

def card(key):
    s = screens[key]
    goes = ''.join(f'<li>{html.escape(label)}: <button type="button" class="link" data-open="{to}">{to}</button></li>' for label, to in s['flows'].items())
    goes = f'<ul class="goes">{goes}</ul>' if goes else ''
    return (f'<article class="card" id="{key}"><header><h3>{html.escape(s["caption"])}</h3>'
            f'<p><code>screens/{key}.html</code></p><button type="button" class="btn" data-open="{key}">Open<span class="sr"> {html.escape(s["caption"])}</span></button></header>'
            f'<div class="shot"><iframe data-key="{key}" title="Screen {key}: {html.escape(s["caption"])}"></iframe></div>{goes}</article>')

sections = ''.join(
    f'<section id="item-{g["n"]}" aria-labelledby="h-{g["n"]}"><h2 id="h-{g["n"]}">{g["n"]}. {html.escape(g["name"])}</h2>'
    f'<p class="note">{inline(g["note"])}</p><div class="cards">{"".join(card(k) for k in g["keys"])}</div></section>' for g in groups)

def js_json(value):
    return json.dumps(value).replace('</', '<\\/')

page = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BorrowBay screen catalog</title>
<style>
@@FONTS@@
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font: 1rem/1.5 "Hanken Grotesk", system-ui, sans-serif; background: #f5f6f8; color: #101014; }
.top { background: #1d2fb8; color: #fff; padding: 1.25rem clamp(1rem, 3vw, 2.5rem); }
.top h1 { font-size: 2.25rem; font-weight: 800; line-height: 1.1; }
.bar { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-top: 0.75rem; align-items: center; }
.top nav ul { list-style: none; display: flex; flex-wrap: wrap; gap: 0.25rem 1.25rem; margin-top: 1rem; }
.top a { color: #fff; }
.btn { font: inherit; font-weight: 700; min-height: 2.75rem; padding: 0.4rem 1rem; border: 2px solid currentColor; background: transparent; color: inherit; cursor: pointer; }
.link { font: inherit; border: 0; background: none; color: #1d2fb8; text-decoration: underline; cursor: pointer; }
:focus-visible { outline: 3px solid #101014; outline-offset: 3px; }
.top :focus-visible { outline-color: #fff; }
main { padding: 0 clamp(1rem, 3vw, 2.5rem) 3rem; }
section { padding-top: 2.5rem; }
h2 { font-size: 1.75rem; font-weight: 800; line-height: 1.2; }
.note { color: #474a5c; max-width: 75ch; }
.cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(36rem, 100%), 1fr)); gap: 1.5rem; margin-top: 1rem; align-items: start; }
.card header { display: grid; grid-template-columns: 1fr auto; align-items: center; gap: 0 1rem; margin-bottom: 0.5rem; }
.card h3 { font-size: 1.125rem; font-weight: 800; }
.card header p { grid-column: 1; color: #474a5c; }
.card header .btn { grid-column: 2; grid-row: 1 / span 2; }
.shot { border: 1px solid #5a5d70; overflow: hidden; background: #fff; }
iframe { display: block; border: 0; transform-origin: 0 0; }
.goes { list-style: none; display: flex; flex-wrap: wrap; gap: 0.25rem 1.5rem; margin-top: 0.5rem; }
.notes h3 { margin: 1.5rem 0 0.5rem; font-size: 1.125rem; }
.notes table { border-collapse: collapse; background: #fff; max-width: 70rem; }
.notes th, .notes td { text-align: start; vertical-align: top; padding: 0.5rem 0.875rem; border-bottom: 2px solid #f5f6f8; }
.notes ul { padding-inline-start: 1.25rem; max-width: 75ch; }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
#player { width: 100vw; height: 100dvh; max-width: none; max-height: none; border: 0; background: #101014; color: #fff; }
#player[open] { display: flex; flex-direction: column; }
#player .bar { margin: 0; padding: 0.5rem 1rem; }
#player h2 { font-size: 1.125rem; margin-inline-end: auto; }
#player :focus-visible { outline-color: #fff; }
.stage { flex: 1; min-height: 0; display: flex; justify-content: center; overflow: auto; }
.stage .shot { border: 0; flex: none; align-self: flex-start; }
.hint { padding: 0.5rem 1rem; }
</style>
</head>
<body>
<header class="top">
  <h1>BorrowBay screen catalog</h1>
  <p>@@COUNT@@ screens in 15 groups. Sample data. Each frame is live: open sources, type, and use the buttons listed under a screen.</p>
  <div class="bar">
    <button type="button" class="btn" data-open="01-reservation-review">Start the reservation flow</button>
    <button type="button" class="btn" data-open="09-cancel-review">Start the cancel flow</button>
  </div>
  <nav aria-label="Screen groups"><ul>@@NAV@@<li><a href="#notes">Decisions and open points</a></li></ul></nav>
</header>
<main>
@@SECTIONS@@
<section class="notes" id="notes" aria-labelledby="h-notes">
  <h2 id="h-notes">Decisions and open points</h2>
  <p>Buttons that change screens in this catalog: Confirm and Back on screens 1, 9, 14b and 14e, Retry on 13 and 14, the Reset dialog, and on every screen Reset and the member selector. Send has no result screen. Second Confirm, the conflicts, the refusals and the other variants have no control that leads to them.</p>
  @@NOTES@@
</section>
</main>
<dialog id="player" aria-labelledby="player-title">
  <div class="bar">
    <h2 id="player-title" aria-live="polite"></h2>
    <button type="button" class="btn" data-step="-1">Previous</button>
    <button type="button" class="btn" data-step="1">Next</button>
    <button type="button" class="btn" id="close">Close</button>
  </div>
  <p class="hint" id="hint"></p>
  <div class="stage"><div class="shot"><iframe data-player></iframe></div></div>
</dialog>
<script type="application/json" id="css">@@CSS@@</script>
<script type="application/json" id="js">@@JS@@</script>
<script type="application/json" id="screens">@@DATA@@</script>
<script>
const CSS = JSON.parse(document.getElementById('css').textContent);
const JS = JSON.parse(document.getElementById('js').textContent);
const SCREENS = JSON.parse(document.getElementById('screens').textContent);
const KEYS = Object.keys(SCREENS);
const SIZE = [1440, 900]; // desktop window
const player = document.getElementById('player');
const stageFrame = player.querySelector('iframe');
let current = KEYS[0];

function documentFor(key) {
  return '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><base href="about:srcdoc">' +
    '<meta name="viewport" content="width=device-width, initial-scale=1"><style>' + CSS + '</style></head><body>' +
    SCREENS[key].body + '<script>{' + JS + '}<\\/script></body></html>';
}

/* Size the frame to the screen's full height, then scale it to the space. */
function fit(frame) {
  const doc = frame.contentDocument;
  if (!doc || !doc.body) return;
  const [w, h] = SIZE;
  const box = frame.parentElement;
  frame.style.width = w + 'px';
  frame.style.height = h + 'px';
  const full = Math.max(h, doc.documentElement.scrollHeight);
  frame.style.height = full + 'px';
  const room = frame === stageFrame ? box.parentElement.clientWidth : box.closest('.card').clientWidth - 2;
  const scale = Math.min(1, room / w);
  frame.style.transform = 'scale(' + scale + ')';
  box.style.width = w * scale + (frame === stageFrame ? 0 : 2) + 'px';
  box.style.height = full * scale + (frame === stageFrame ? 0 : 2) + 'px';
}

function wire(frame) {
  const doc = frame.contentDocument;
  const key = frame.dataset.key;
  if (!doc || !key) return;
  doc.addEventListener('click', (event) => {
    const button = event.target.closest('button');
    if (!button) return;
    const label = button.textContent.trim();
    if (button.classList.contains('reset')) open('12c-reset-confirm');
    else if (SCREENS[key].flows[label]) open(SCREENS[key].flows[label]);
  });
  const member = doc.getElementById('member');
  if (member) member.addEventListener('change', () => {
    const to = member.value === 'Leo' ? '12b-member-switch' : '02-start';
    member.value = [...member.options].find((o) => o.defaultSelected)?.value ?? 'Maya';
    open(to);
  });
  doc.addEventListener('toggle', () => fit(frame), true);
  doc.fonts.ready.then(() => fit(frame));
}

function load(frame, key) {
  frame.dataset.key = key;
  frame.onload = () => {
    wire(frame);
    fit(frame);
    /* An open dialog in a card must not take the focus of the catalog. */
    if (frame !== stageFrame && document.activeElement === frame) frame.blur();
  };
  frame.srcdoc = documentFor(key);
}

function open(key) {
  current = key;
  const screen = SCREENS[key];
  document.getElementById('player-title').textContent = key + ': ' + screen.caption;
  const flows = Object.keys(screen.flows);
  document.getElementById('hint').textContent =
    (flows.length ? 'Buttons with a result: ' + flows.join(', ') + '. ' : '') + 'Reset and the member selector also work.';
  if (!player.open) player.showModal();
  stageFrame.title = 'Screen ' + key;
  load(stageFrame, key);
}

function refit() {
  for (const frame of document.querySelectorAll('iframe[data-key]')) fit(frame);
}

document.addEventListener('click', (event) => {
  const el = event.target.closest('button');
  if (!el) return;
  if (el.dataset.open) open(el.dataset.open);
  else if (el.dataset.step) open(KEYS[(KEYS.indexOf(current) + Number(el.dataset.step) + KEYS.length) % KEYS.length]);
  else if (el.id === 'close') player.close();
});
let timer;
addEventListener('resize', () => { clearTimeout(timer); timer = setTimeout(refit, 150); });
for (const frame of document.querySelectorAll('.card iframe')) load(frame, frame.dataset.key);
</script>
</body>
</html>
'''
for token, value in {'@@FONTS@@': font_faces, '@@COUNT@@': str(len(screens)), '@@NAV@@': nav, '@@SECTIONS@@': sections,
                     '@@NOTES@@': notes, '@@CSS@@': js_json(css), '@@JS@@': js_json(js), '@@DATA@@': js_json(screens)}.items():
    assert token in page, token
    page = page.replace(token, value)
(D / 'catalog.html').write_text(page, encoding='utf-8', newline='\n')
print(len(screens), 'screens,', len(groups), 'groups,', (D / 'catalog.html').stat().st_size, 'bytes')
