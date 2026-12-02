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
    # --- Browser-Tab ---
    "PAGE_TITLE": "Schreib mir",

    # --- Kopfzeile (wie ein Instagram-DM-Chat) ---
    "NAME": "Schick mir was",
    "STATUS": "Aktiv jetzt",

    # --- Erste Nachricht im Chat (von "dir") ---
    "OPENING_MESSAGE": "Schick mir, was du schon immer sagen wolltest - komplett anonym, ich seh nicht, wer's war.",

    # --- Eingabefelder ---
    "USERNAME_PLACEHOLDER": "Dein Name (optional)",
    "MESSAGE_PLACEHOLDER": "Nachricht ...",
    "ERROR_TEXT": "Nicht gesendet - pruef deine Verbindung.",

    # --- Sonstiges ---
    "FAVICON_EMOJI": "\U0001F49C",  # lilafarbenes Herz, taucht auch im Avatar auf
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
<meta name="theme-color" content="#FFFFFF">
<meta property="og:title" content="%%NAME%%">
<meta property="og:description" content="%%OPENING_MESSAGE%%">
<link rel="icon" href="%%FAVICON%%">
<style>
:root{
  --page-bg: %%BACKGROUND_COLOR%%;
  --gradient: %%GRADIENT%%;
  --ink: #16191C;
  --muted: #8E8E93;
  --hairline: #EFEFEF;
  --bubble-in: #F0F0F0;
  --white: #FFFFFF;
  --red: #ED4956;
  --online: #3DD16A;
  --safe-t: env(safe-area-inset-top, 0px);
  --safe-b: env(safe-area-inset-bottom, 0px);
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{height:100%}
body{
  margin:0;
  background:var(--white);
  color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  -webkit-font-smoothing:antialiased;
  overflow:hidden;
}
.app{
  width:100%;
  max-width:460px;
  margin:0 auto;
  height:100dvh;
  display:flex;
  flex-direction:column;
  background:var(--white);
  animation:fadein .35s ease both;
}
@keyframes fadein{from{opacity:0}to{opacity:1}}

/* --- Kopfzeile --- */
.topbar{
  flex:0 0 auto;
  display:flex;
  align-items:center;
  gap:10px;
  padding:calc(10px + var(--safe-t)) 12px 10px;
  border-bottom:1px solid var(--hairline);
}
.back{color:var(--ink);display:flex}
.back svg{width:22px;height:22px}
.avatar-ring{
  width:38px;height:38px;border-radius:50%;padding:2.5px;
  background:var(--gradient);
  display:grid;place-items:center;flex:0 0 auto;
}
.avatar-inner{
  width:100%;height:100%;border-radius:50%;background:var(--white);
  display:grid;place-items:center;font-size:16px;
}
.who{flex:1;min-width:0}
.who-name{font-weight:700;font-size:14.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.who-status{font-size:12px;color:var(--muted);display:flex;align-items:center;gap:5px;margin-top:1px}
.dot{width:6px;height:6px;border-radius:50%;background:var(--online);flex:0 0 auto}

/* --- Chat-Verlauf --- */
.thread{
  flex:1 1 auto;
  overflow-y:auto;
  background:var(--page-bg);
  padding:16px 14px 6px;
  display:flex;
  flex-direction:column;
}
.day-divider{align-self:center;font-size:12px;color:var(--muted);margin-bottom:16px}
.bubble{
  max-width:78%;
  padding:10px 14px;
  border-radius:20px;
  font-size:15px;
  line-height:1.35;
  margin-bottom:4px;
  word-wrap:break-word;
  white-space:pre-wrap;
}
.bubble-in{
  background:var(--bubble-in);
  color:var(--ink);
  border-bottom-left-radius:6px;
  align-self:flex-start;
}
.bubble-out{
  background:var(--gradient);
  color:var(--white);
  border-bottom-right-radius:6px;
  align-self:flex-end;
}
.bubble-time{
  font-size:11px;color:var(--muted);align-self:flex-end;margin:0 4px 14px 0;
}
.typing{display:flex;gap:4px;padding:13px 16px}
.typing span{width:6px;height:6px;border-radius:50%;background:#B0B3B8;animation:bounce 1.2s infinite ease-in-out}
.typing span:nth-child(2){animation-delay:.15s}
.typing span:nth-child(3){animation-delay:.3s}
@keyframes bounce{0%,60%,100%{transform:translateY(0);opacity:.5}30%{transform:translateY(-4px);opacity:1}}
.reveal{animation:pop-in .3s cubic-bezier(.2,1.2,.4,1) both}
@keyframes pop-in{from{transform:scale(.9);opacity:0}to{transform:none;opacity:1}}

/* --- Eingabe --- */
.composer{
  flex:0 0 auto;
  background:var(--white);
  border-top:1px solid var(--hairline);
  padding:6px 12px calc(8px + var(--safe-b));
}
.name-input{
  width:100%;border:0;outline:none;background:transparent;
  font:inherit;font-size:12px;color:var(--muted);
  padding:4px 10px 2px;
}
.name-input::placeholder{color:#C7C7C7}
#error{min-height:16px;font-size:12px;font-weight:600;color:var(--red);text-align:center;padding:0 10px}
.composer-row{display:flex;align-items:flex-end;gap:8px;padding-top:2px}
.message-input{
  flex:1;
  border:1px solid #DBDBDB;
  border-radius:20px;
  padding:9px 16px;
  font:inherit;
  font-size:15px;
  color:var(--ink);
  resize:none;
  max-height:110px;
  outline:none;
  transition:border-color .15s;
}
.message-input::placeholder{color:#ACACAC}
.message-input:focus{border-color:#B0B0B0}
.send-btn{
  width:38px;height:38px;border-radius:50%;border:0;flex:0 0 auto;
  display:grid;place-items:center;cursor:pointer;
  background:var(--bubble-in);
  color:#B0B3B8;
  transition:background .15s,color .15s;
}
.send-btn.active{background:var(--gradient);color:var(--white)}
.send-btn:disabled{cursor:not-allowed}
.send-btn svg{width:17px;height:17px}
.send-btn .spin{display:none;width:16px;height:16px;border-radius:50%;border:2.5px solid rgba(255,255,255,.4);border-top-color:#fff;animation:spin .7s linear infinite}
.send-btn.sending svg{display:none}
.send-btn.sending .spin{display:block}
@keyframes spin{to{transform:rotate(360deg)}}

@media (min-width:700px){
  body{background:var(--page-bg);overflow:auto}
  .app{
    height:min(88vh,820px);
    margin-top:max(4vh, 16px);
    border-radius:26px;
    overflow:hidden;
    box-shadow:0 30px 70px rgba(0,0,0,.16);
  }
}
@media (prefers-reduced-motion:reduce){
  *{animation-duration:.01ms!important;animation-iteration-count:1!important;transition:none!important}
}
</style>
</head>
<body>
<div class="app">

  <header class="topbar">
    <span class="back" aria-hidden="true">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 18l-6-6 6-6"/></svg>
    </span>
    <span class="avatar-ring"><span class="avatar-inner">%%FAVICON_EMOJI%%</span></span>
    <div class="who">
      <div class="who-name">%%NAME%%</div>
      <div class="who-status"><span class="dot"></span>%%STATUS%%</div>
    </div>
  </header>

  <main class="thread" id="thread">
    <div class="day-divider">Heute</div>
    <div class="bubble bubble-in typing" id="typing"><span></span><span></span><span></span></div>
    <div class="bubble bubble-in" id="opener" hidden>%%OPENING_MESSAGE%%</div>
  </main>

  <form class="composer" id="form" autocomplete="off" novalidate>
    <input class="name-input" id="name" maxlength="%%MAX_USERNAME_LENGTH%%" placeholder="%%USERNAME_PLACEHOLDER%%" aria-label="Dein Name">
    <div id="error" role="alert"></div>
    <div class="composer-row">
      <textarea class="message-input" id="message" rows="1" maxlength="%%MAX_MESSAGE_LENGTH%%" placeholder="%%MESSAGE_PLACEHOLDER%%" aria-label="Nachricht"></textarea>
      <button class="send-btn" id="send" type="submit" disabled aria-label="Senden">
        <svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 11.5L21 3L13 21L11 13L3 11.5Z"/></svg>
        <span class="spin"></span>
      </button>
    </div>
  </form>

</div>

<script>
var T = %%JS_TEXTS%%;

(function () {
  var thread = document.getElementById('thread');
  var typing = document.getElementById('typing');
  var opener = document.getElementById('opener');
  var form = document.getElementById('form');
  var nameField = document.getElementById('name');
  var messageField = document.getElementById('message');
  var send = document.getElementById('send');
  var error = document.getElementById('error');

  setTimeout(function () {
    typing.remove();
    opener.hidden = false;
    opener.classList.add('reveal');
    thread.scrollTop = thread.scrollHeight;
  }, 1100);

  function updateSendState() {
    var has = !!messageField.value.trim();
    send.disabled = !has;
    send.classList.toggle('active', has);
  }

  function autoGrow() {
    messageField.style.height = 'auto';
    messageField.style.height = Math.min(messageField.scrollHeight, 110) + 'px';
  }

  messageField.addEventListener('input', function () {
    autoGrow();
    updateSendState();
  });

  messageField.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    sendMessage();
  });

  function appendBubble(text) {
    var bubble = document.createElement('div');
    bubble.className = 'bubble bubble-out reveal';
    bubble.textContent = text;
    thread.appendChild(bubble);

    var time = document.createElement('div');
    time.className = 'bubble-time';
    time.textContent = new Date().toLocaleTimeString('de-DE', {hour: '2-digit', minute: '2-digit'});
    thread.appendChild(time);

    thread.scrollTop = thread.scrollHeight;
  }

  function sendMessage() {
    var text = messageField.value.trim();
    if (!text || send.disabled) return;

    error.textContent = '';
    send.disabled = true;
    send.classList.add('sending');

    fetch('/send', {
      method: 'POST',
      headers: {'Content-Type': 'application/x-www-form-urlencoded'},
      body: 'name=' + encodeURIComponent(nameField.value.trim()) +
            '&message=' + encodeURIComponent(text)
    })
      .then(function (r) {
        if (!r.ok) throw new Error('bad status');
        appendBubble(text);
        messageField.value = '';
        autoGrow();
      })
      .catch(function () {
        error.textContent = T.error;
      })
      .then(function () {
        send.classList.remove('sending');
        updateSendState();
        messageField.focus();
      });
  }

  updateSendState();
})();
</script>
</body>
</html>
"""


def build_page():
    page = TEMPLATE
    colors = S["GRADIENT_COLORS"]
    gradient_css = "linear-gradient(135deg, " + ", ".join(colors) + ")"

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

    js_texts = json.dumps(
        {"error": S["ERROR_TEXT"], "maxMessage": S["MAX_MESSAGE_LENGTH"]},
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
