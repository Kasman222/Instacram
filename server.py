from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import html as html_lib
import json
import os
import urllib.parse

# =====================================================================
#  EINSTELLUNGEN - HIER KANNST DU ALLES AENDERN
#  Aendere nur den Text in Anfuehrungszeichen ("...") rechts vom Doppelpunkt.
# =====================================================================
SETTINGS = {
    # --- Titel & Ueberschriften ---
    "PAGE_TITLE": "Schreib mir",
    "HEADLINE": "Schick mir eine Nachricht",
    "SUBTITLE": "100% anonym - ich seh nicht, wer du bist",

    # --- Felder ---
    "USERNAME_LABEL": "Name",
    "USERNAME_PLACEHOLDER": "Dein Name (optional)",
    "MESSAGE_LABEL": "Nachricht",
    "MESSAGE_PLACEHOLDER": "Schreib, was du schon immer sagen wolltest ...",

    # --- Buttons ---
    "SEND_BUTTON": "Senden",
    "SENDING_BUTTON": "Wird gesendet ...",
    "SEND_ANOTHER_BUTTON": "Noch eine schicken",

    # --- Meldungen ---
    "SUCCESS_TITLE": "Gesendet!",
    "SUCCESS_TEXT": "Deine Nachricht ist angekommen.",
    "ERROR_TEXT": "Fehler - pruef deine Verbindung und versuch's nochmal.",

    # --- Sonstiges ---
    "FOOTER": "made with Python",
    "FAVICON_EMOJI": "\U0001F49C",  # lilafarbenes Herz
    "MAX_USERNAME_LENGTH": 60,
    "MAX_MESSAGE_LENGTH": 300,

    # --- Farben ---
    "BACKGROUND_COLOR": "#FAFAFA",   # Instagrams eigener App-Hintergrund
    "GRADIENT_COLORS": ["#FEDA75", "#FA7E1E", "#D62976", "#962FBF", "#4F5BD5"],
}
# =====================================================================
#  AB HIER MUSST DU NICHTS MEHR AENDERN
# =====================================================================

S = SETTINGS

TEMPLATE = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<title>%%PAGE_TITLE%%</title>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="%%BACKGROUND_COLOR%%">
<meta property="og:title" content="%%PAGE_TITLE%%">
<meta property="og:description" content="%%SUBTITLE%%">
<link rel="icon" href="%%FAVICON%%">
<style>
:root{
  --bg: %%BACKGROUND_COLOR%%;
  --gradient: %%GRADIENT%%;
  --ink: #16191C;
  --muted: #8E8E93;
  --field: #F0F0F0;
  --white: #FFFFFF;
  --red: #ED4956;
  --safe-t: env(safe-area-inset-top, 0px);
  --safe-b: env(safe-area-inset-bottom, 0px);
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{height:100%}
body{
  margin:0;
  background:var(--bg);
  color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  -webkit-font-smoothing:antialiased;
  overflow-x:hidden;
}
.stage{
  min-height:100%;
  min-height:100dvh;
  display:flex;
  flex-direction:column;
  align-items:center;
  justify-content:flex-end;
  padding-top:var(--safe-t);
  position:relative;
}
.hero{
  flex:1;
  display:flex;
  flex-direction:column;
  align-items:center;
  justify-content:center;
  text-align:center;
  padding:28px 24px 20px;
}
.ring{
  width:92px;height:92px;border-radius:50%;
  padding:4px;
  background:var(--gradient);
  display:grid;place-items:center;
  box-shadow:0 12px 28px rgba(0,0,0,.12);
}
.ring-inner{
  width:100%;height:100%;border-radius:50%;
  background:var(--white);
  display:grid;place-items:center;
}
.ring-inner svg{width:36px;height:36px}
h1{
  margin:18px 0 6px;
  font-size:clamp(26px,6vw,34px);
  font-weight:800;
  letter-spacing:-0.02em;
  line-height:1.1;
}
.subtitle{
  margin:0 auto;
  font-size:15px;
  font-weight:500;
  color:var(--muted);
  max-width:300px;
  line-height:1.4;
}
.sheet{
  width:100%;
  max-width:480px;
  background:var(--white);
  border-radius:28px 28px 0 0;
  padding:28px 24px calc(20px + var(--safe-b));
  box-shadow:0 -10px 40px rgba(0,0,0,.10);
  position:relative;
  animation:rise .5s cubic-bezier(.2,.9,.25,1) both;
}
@keyframes rise{from{transform:translateY(40px);opacity:0}to{transform:none;opacity:1}}
.grab{width:40px;height:4px;border-radius:4px;background:#E5E5E5;margin:-12px auto 20px}
.field{margin-bottom:16px}
.field-head{display:flex;justify-content:space-between;align-items:baseline;margin:0 4px 7px}
.field label{
  display:block;
  font-size:13px;
  font-weight:700;
  color:var(--muted);
  margin:0 4px 7px;
}
.field-head label{margin:0}
.counter{font-size:12px;color:var(--muted)}
.field input,.field textarea{
  width:100%;
  background:var(--field);
  border:2px solid transparent;
  border-radius:16px;
  padding:14px 16px;
  font:inherit;
  font-size:16px;
  color:var(--ink);
  outline:none;
  resize:none;
  transition:border-color .15s,background .15s,box-shadow .15s;
}
.field textarea{min-height:104px;line-height:1.4}
.field input::placeholder,.field textarea::placeholder{color:#ACACAC}
.field input:focus,.field textarea:focus{
  background:var(--white);
  border-color:#D62976;
  box-shadow:0 0 0 4px rgba(214,41,118,.12);
}
.btn{
  width:100%;
  border:0;
  border-radius:999px;
  padding:16px 24px;
  background:var(--gradient);
  color:var(--white);
  font:inherit;
  font-size:16px;
  font-weight:800;
  cursor:pointer;
  display:flex;
  align-items:center;
  justify-content:center;
  gap:10px;
  transition:transform .12s,filter .15s;
  box-shadow:0 10px 24px rgba(214,41,118,.3);
}
.btn:active{transform:scale(.97)}
.btn:disabled{background:#D5D9DE;box-shadow:none;cursor:not-allowed;color:var(--white)}
.btn.ghost-btn{background:var(--field);color:var(--ink);box-shadow:none}
.spin{
  width:18px;height:18px;border-radius:50%;
  border:3px solid rgba(255,255,255,.4);
  border-top-color:#fff;
  animation:spin .7s linear infinite;
  display:none;
}
.sending .spin{display:block}
@keyframes spin{to{transform:rotate(360deg)}}
#error{min-height:18px;margin:10px 4px 0;font-size:13px;font-weight:700;color:var(--red);text-align:center}
.done{display:none;text-align:center;padding:4px 0}
.sent .done{display:block;animation:pop .4s cubic-bezier(.2,1.4,.4,1) both}
.sent form{display:none}
@keyframes pop{from{transform:scale(.85);opacity:0}to{transform:none;opacity:1}}
.check{
  width:76px;height:76px;margin:4px auto 16px;border-radius:50%;
  background:var(--gradient);
  display:grid;place-items:center;
  box-shadow:0 10px 24px rgba(214,41,118,.3);
}
.check svg{width:38px;height:38px}
.done h2{margin:0 0 6px;font-size:22px}
.done p{margin:0 0 20px;color:var(--muted);font-size:15px}
.footer{margin-top:16px;text-align:center;font-size:11px;font-weight:600;color:#C7C7C7}
@media (min-width:700px){
  .stage{justify-content:center;padding:32px}
  .hero{flex:0;padding:0 0 24px}
  .sheet{border-radius:32px;box-shadow:0 30px 70px rgba(0,0,0,.16)}
  .grab{display:none}
}
@media (prefers-reduced-motion:reduce){
  *{animation-duration:.01ms!important;animation-iteration-count:1!important;transition:none!important}
}
</style>
</head>
<body>
<main class="stage" id="stage">

  <header class="hero">
    <div class="ring">
      <div class="ring-inner">
        <svg viewBox="0 0 24 24" aria-hidden="true">
          <defs>
            <linearGradient id="grad" x1="0" y1="0" x2="1" y2="1">
              %%GRADIENT_STOPS%%
            </linearGradient>
          </defs>
          <path d="M3 11.5L21 3L13 21L11 13L3 11.5Z" fill="none" stroke="url(#grad)" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>
        </svg>
      </div>
    </div>
    <h1>%%HEADLINE%%</h1>
    <p class="subtitle">%%SUBTITLE%%</p>
  </header>

  <section class="sheet" id="sheet">
    <div class="grab" aria-hidden="true"></div>

    <form id="form" autocomplete="off" novalidate>
      <div class="field">
        <label for="name">%%USERNAME_LABEL%%</label>
        <input id="name" name="name" placeholder="%%USERNAME_PLACEHOLDER%%" maxlength="%%MAX_USERNAME_LENGTH%%" autocorrect="off">
      </div>

      <div class="field">
        <div class="field-head">
          <label for="message">%%MESSAGE_LABEL%%</label>
          <span class="counter" id="counter">0 / %%MAX_MESSAGE_LENGTH%%</span>
        </div>
        <textarea id="message" name="message" placeholder="%%MESSAGE_PLACEHOLDER%%" maxlength="%%MAX_MESSAGE_LENGTH%%"></textarea>
      </div>

      <button class="btn" id="send" type="submit" disabled>
        <span class="spin"></span>
        <span id="sendText">%%SEND_BUTTON%%</span>
      </button>
      <div id="error" role="alert"></div>
    </form>

    <div class="done" role="status" aria-live="polite">
      <div class="check">
        <svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M5 12.5l4.5 4.5L19 7.5"/>
        </svg>
      </div>
      <h2>%%SUCCESS_TITLE%%</h2>
      <p>%%SUCCESS_TEXT%%</p>
      <button class="btn ghost-btn" id="again" type="button">%%SEND_ANOTHER_BUTTON%%</button>
    </div>

    <div class="footer">%%FOOTER%%</div>
  </section>

</main>

<script>
var T = %%JS_TEXTS%%;

(function () {
  var stage = document.getElementById('stage');
  var form = document.getElementById('form');
  var nameField = document.getElementById('name');
  var messageField = document.getElementById('message');
  var send = document.getElementById('send');
  var sendText = document.getElementById('sendText');
  var error = document.getElementById('error');
  var counter = document.getElementById('counter');
  var again = document.getElementById('again');

  function updateButton() {
    send.disabled = !messageField.value.trim();
  }
  function updateCounter() {
    counter.textContent = messageField.value.length + ' / ' + T.maxMessage;
  }

  messageField.addEventListener('input', function () {
    updateButton();
    updateCounter();
  });
  nameField.addEventListener('input', updateButton);

  messageField.addEventListener('keydown', function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
      e.preventDefault();
      sendMessage();
    }
  });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    sendMessage();
  });

  function sendMessage() {
    if (send.disabled) return;
    error.textContent = '';
    send.disabled = true;
    stage.classList.add('sending');
    sendText.textContent = T.sending;

    fetch('/send', {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: 'name=' + encodeURIComponent(nameField.value.trim()) +
            '&message=' + encodeURIComponent(messageField.value.trim())
    })
      .then(function (r) {
        if (!r.ok) throw new Error('bad status');
        stage.classList.add('sent');
        nameField.value = '';
        messageField.value = '';
        updateCounter();
      })
      .catch(function () {
        error.textContent = T.error;
      })
      .then(function () {
        stage.classList.remove('sending');
        sendText.textContent = T.send;
        updateButton();
      });
  }

  again.addEventListener('click', function () {
    stage.classList.remove('sent');
    nameField.focus();
  });

  updateButton();
  updateCounter();
})();
</script>
</body>
</html>
"""


def build_page():
    page = TEMPLATE
    colors = S["GRADIENT_COLORS"]
    den = max(len(colors) - 1, 1)

    gradient_css = "linear-gradient(135deg, " + ", ".join(colors) + ")"
    gradient_stops_svg = "".join(
        f'<stop offset="{round(i / den * 100)}%" stop-color="{c}"/>'
        for i, c in enumerate(colors)
    )
    favicon_svg = (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>"
        f"<rect width='100' height='100' rx='24' fill='{colors[len(colors) // 2]}'/>"
        f"<text x='50' y='70' font-size='56' text-anchor='middle'>{S['FAVICON_EMOJI']}</text>"
        "</svg>"
    )
    favicon_uri = "data:image/svg+xml," + urllib.parse.quote(favicon_svg)

    simple_values = {k: v for k, v in S.items() if isinstance(v, (str, int))}
    simple_values["FAVICON"] = favicon_uri

    for key, value in simple_values.items():
        page = page.replace("%%" + key + "%%", html_lib.escape(str(value), quote=True))

    page = page.replace("%%GRADIENT%%", gradient_css)
    page = page.replace("%%GRADIENT_STOPS%%", gradient_stops_svg)

    js_texts = json.dumps(
        {
            "send": S["SEND_BUTTON"],
            "sending": S["SENDING_BUTTON"],
            "error": S["ERROR_TEXT"],
            "maxMessage": S["MAX_MESSAGE_LENGTH"],
        },
        ensure_ascii=False,
    ).replace("</", "<\\/")
    page = page.replace("%%JS_TEXTS%%", js_texts)

    if "%%" in page:
        raise SystemExit("Fehler: Ein Platzhalter wurde nicht ersetzt.")
    return page.encode("utf-8")


PAGE = build_page()


class Handler(BaseHTTPRequestHandler):

    def _send(self, code, body=b"", ctype="text/plain; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path
        if path in ("/", "/index.html"):
            self._send(200, PAGE, "text/html; charset=utf-8")
        elif path == "/health":
            self._send(200, b"OK")
        else:
            self._send(404, b"Not found")

    do_HEAD = do_GET

    def do_POST(self):
        path = urllib.parse.urlparse(self.path).path
        if path != "/send":
            self._send(404, b"Not found")
            return

        length = min(int(self.headers.get("Content-Length", 0)), 10000)
        raw = self.rfile.read(length).decode("utf-8", errors="replace")
        info = urllib.parse.parse_qs(raw)

        name = info.get("name", [""])[0][: int(S["MAX_USERNAME_LENGTH"])]
        message = info.get("message", [""])[0][: int(S["MAX_MESSAGE_LENGTH"])]

        if not message.strip():
            self._send(400, b"Message required")
            return

        # Erscheint im Render-"Logs"-Tab:
        print(f"NEU - {name.strip() or 'Anonym'}: {message.strip()}", flush=True)

        self._send(200, b"OK")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    print("Server laeuft auf Port", port, flush=True)
    server.serve_forever()
