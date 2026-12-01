
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import html as html_lib
import json
import os
import urllib.parse

# ============================================================
# SETTINGS - HIER KANNST DU ALLES ÄNDERN
# ============================================================

SETTINGS = {
    # Titel und Überschriften
    "PAGE_TITLE": "Social | Messages",
    "HEADLINE": "Share something.",
    "SUBTITLE": "Send your message and stay connected.",

    # Felder
    "USERNAME_LABEL": "Name",
    "USERNAME_PLACEHOLDER": "Enter your name",
    "MESSAGE_LABEL": "Message",
    "MESSAGE_PLACEHOLDER": "Write something...",

    # Buttons
    "SEND_BUTTON": "Send message",
    "SENDING_BUTTON": "Sending...",
    "SEND_ANOTHER_BUTTON": "Send another",

    # Meldungen
    "SUCCESS_TITLE": "Sent!",
    "SUCCESS_TEXT": "✅ Your message has been received.",
    "ERROR_TEXT": "❌ Error – check your connection and try again.",

    # Sonstiges
    "FOOTER": "Powered by Python",
    "FAVICON_EMOJI": "◎",
    "MAX_USERNAME_LENGTH": 60,
    "MAX_MESSAGE_LENGTH": 300,

    # Farben
    "BACKGROUND_COLOR": "#FAFAFA",
    "BUTTON_COLOR": "#0095F6",
}

S = SETTINGS


# ============================================================
# HTML TEMPLATE - INSTAGRAM INSPIRED DESIGN
# ============================================================

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">

<head>
<meta charset="UTF-8">
<title>%%PAGE_TITLE%%</title>

<meta name="viewport"
content="width=device-width, initial-scale=1, viewport-fit=cover">

<meta name="theme-color" content="#ffffff">
<link rel="icon" href="%%FAVICON%%">

<style>

/* ============================================================
   GLOBAL
============================================================ */

:root {
    --background: %%BACKGROUND_COLOR%%;
    --blue: %%BUTTON_COLOR%%;
    --black: #262626;
    --grey: #737373;
    --border: #dbdbdb;
    --light: #fafafa;
    --white: #ffffff;
    --green: #22c55e;
    --red: #ed4956;
}

* {
    box-sizing: border-box;
    -webkit-tap-highlight-color: transparent;
}

html {
    scroll-behavior: smooth;
}

body {
    margin: 0;
    min-height: 100vh;
    background: var(--background);
    color: var(--black);

    font-family:
        -apple-system,
        BlinkMacSystemFont,
        "Segoe UI",
        Roboto,
        Helvetica,
        Arial,
        sans-serif;

    -webkit-font-smoothing: antialiased;
}

/* ============================================================
   NAVIGATION
============================================================ */

.navbar {
    height: 66px;
    background: var(--white);
    border-bottom: 1px solid var(--border);

    display: flex;
    align-items: center;
    justify-content: space-between;

    padding: 0 7%;
    position: sticky;
    top: 0;
    z-index: 20;
}

.brand {
    display: flex;
    align-items: center;
    gap: 11px;

    font-size: 25px;
    font-weight: 800;
    letter-spacing: -1px;
}

.brand-icon {
    width: 34px;
    height: 34px;

    border-radius: 11px;

    background: linear-gradient(
        45deg,
        #feda75,
        #fa7e1e,
        #d62976,
        #962fbf,
        #4f5bd5
    );

    display: grid;
    place-items: center;
    color: white;
    font-size: 25px;
}

.nav-label {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.2px;
    color: var(--grey);
}

/* ============================================================
   MAIN LAYOUT
============================================================ */

.layout {
    max-width: 1050px;
    min-height: calc(100vh - 66px);

    margin: auto;
    padding: 65px 25px;

    display: grid;
    grid-template-columns: 1fr 440px;
    gap: 85px;
    align-items: center;
}

/* ============================================================
   HERO SECTION
============================================================ */

.hero {
    animation: fadeIn .7s ease both;
}

.hero-tag {
    display: inline-flex;
    align-items: center;
    gap: 7px;

    padding: 9px 15px;

    border-radius: 30px;

    background: #eaf5ff;
    color: var(--blue);

    font-size: 12px;
    font-weight: 750;

    margin-bottom: 25px;
}

.hero h1 {
    font-size: clamp(40px, 5vw, 65px);
    line-height: 1.05;

    letter-spacing: -3px;
    font-weight: 800;

    margin: 0 0 20px;
}

.hero-description {
    max-width: 410px;

    color: var(--grey);

    font-size: 16px;
    line-height: 1.8;
}

/* ============================================================
   PROFILE
============================================================ */

.profile {
    display: flex;
    align-items: center;
    gap: 13px;

    margin-top: 40px;
}

.profile-ring {
    width: 62px;
    height: 62px;

    padding: 3px;
    border-radius: 50%;

    background: linear-gradient(
        45deg,
        #feda75,
        #fa7e1e,
        #d62976,
        #962fbf,
        #4f5bd5
    );
}

.profile-picture {
    width: 100%;
    height: 100%;

    border-radius: 50%;
    border: 3px solid white;

    background: #eeeeee;

    display: grid;
    place-items: center;

    font-size: 24px;
}

.profile-information strong {
    display: block;
    font-size: 14px;
}

.profile-information span {
    display: block;
    margin-top: 5px;

    color: var(--grey);
    font-size: 12px;
}

/* ============================================================
   MESSAGE CARD
============================================================ */

.sheet {
    width: 100%;

    background: var(--white);
    border: 1px solid var(--border);
    border-radius: 15px;

    padding: 32px;

    box-shadow: 0 12px 45px rgba(0, 0, 0, .035);

    animation: slideUp .65s ease both;
}

@keyframes slideUp {
    from {
        opacity: 0;
        transform: translateY(20px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes fadeIn {
    from {
        opacity: 0;
    }

    to {
        opacity: 1;
    }
}

/* ============================================================
   CARD HEADER
============================================================ */

.card-header {
    display: flex;
    align-items: center;
    gap: 13px;

    margin-bottom: 30px;
}

.card-header-icon {
    width: 45px;
    height: 45px;

    display: grid;
    place-items: center;

    background: #f0f7ff;
    color: var(--blue);

    border-radius: 13px;
    font-size: 22px;
}

.card-header h2 {
    margin: 0;
    font-size: 17px;
    font-weight: 750;
}

.card-header p {
    margin: 5px 0 0;
    color: var(--grey);
    font-size: 12px;
}

/* ============================================================
   INPUTS
============================================================ */

.field {
    margin-bottom: 20px;
}

.field label {
    display: block;

    margin: 0 0 8px 2px;

    font-size: 13px;
    font-weight: 650;
}

.field input,
.field textarea {
    width: 100%;
    display: block;

    background: #fafafa;
    border: 1px solid var(--border);

    border-radius: 10px;

    padding: 15px 16px;

    font-family: inherit;
    font-size: 14px;

    color: var(--black);
    outline: none;

    transition:
        border-color .2s,
        background .2s,
        box-shadow .2s;
}

.field textarea {
    min-height: 125px;
    resize: vertical;
    line-height: 1.6;
}

.field input::placeholder,
.field textarea::placeholder {
    color: #a8a8a8;
}

.field input:focus,
.field textarea:focus {
    background: white;
    border-color: var(--blue);

    box-shadow: 0 0 0 3px rgba(0,149,246,.09);
}

/* ============================================================
   SEND BUTTON
============================================================ */

.btn {
    width: 100%;

    border: none;
    border-radius: 9px;

    padding: 15px 20px;

    background: var(--blue);
    color: white;

    font-family: inherit;
    font-size: 14px;
    font-weight: 750;

    cursor: pointer;

    transition:
        transform .15s,
        filter .2s,
        opacity .2s;
}

.btn:hover {
    filter: brightness(.94);
    transform: translateY(-1px);
}

.btn:active {
    transform: scale(.98);
}

.btn:disabled {
    opacity: .55;
    cursor: not-allowed;
    transform: none;
}

.ghost-btn {
    background: #efefef;
    color: var(--black);
}

.ghost-btn:hover {
    background: #e5e5e5;
    filter: none;
}

/* ============================================================
   LOADING
============================================================ */

.spin {
    width: 17px;
    height: 17px;

    border: 2px solid rgba(255,255,255,.4);
    border-top-color: white;

    border-radius: 50%;

    animation: rotate .7s linear infinite;
    display: none;
}

.sending .spin {
    display: inline-block;
}

.sending .btn-content {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
}

@keyframes rotate {
    to {
        transform: rotate(360deg);
    }
}

/* ============================================================
   STATUS
============================================================ */

#error {
    min-height: 20px;

    margin-top: 13px;

    color: var(--red);
    font-size: 13px;
    font-weight: 600;

    text-align: center;
}

.done {
    display: none;
    text-align: center;
    padding: 15px 0 5px;
}

.sent .done {
    display: block;
    animation: fadeIn .4s ease both;
}

.sent form,
.sent .card-header {
    display: none;
}

.check {
    width: 72px;
    height: 72px;

    background: #e8f8ee;
    color: var(--green);

    border-radius: 50%;

    display: grid;
    place-items: center;

    font-size: 32px;

    margin: 0 auto 20px;
}

.done h2 {
    font-size: 23px;
    margin: 0 0 10px;
}

.done p {
    font-size: 14px;
    color: var(--grey);
    line-height: 1.6;

    margin: 0 0 25px;
}

/* ============================================================
   FOOTER
============================================================ */

.footer {
    margin-top: 25px;

    color: #a8a8a8;
    font-size: 11px;
    font-weight: 600;

    text-align: center;
}

/* ============================================================
   TABLET
============================================================ */

@media (max-width: 850px) {

    .layout {
        grid-template-columns: 1fr;
        max-width: 520px;

        gap: 35px;
        padding: 40px 20px;
    }

    .hero {
        text-align: center;
    }

    .hero-description {
        margin: auto;
    }

    .profile {
        justify-content: center;
    }

    .hero h1 {
        font-size: 43px;
    }

}

/* ============================================================
   MOBILE
============================================================ */

@media (max-width: 480px) {

    .navbar {
        height: 60px;
        padding: 0 18px;
    }

    .brand {
        font-size: 22px;
    }

    .nav-label {
        font-size: 10px;
    }

    .layout {
        padding: 30px 14px;
        gap: 30px;
    }

    .hero h1 {
        font-size: 39px;
        letter-spacing: -2px;
    }

    .hero-description {
        font-size: 14px;
    }

    .sheet {
        padding: 24px 19px;
    }

}

/* ============================================================
   ACCESSIBILITY
============================================================ */

@media (prefers-reduced-motion: reduce) {

    *,
    *::before,
    *::after {
        animation: none !important;
        transition: none !important;
    }

}

</style>
</head>


<body>

<!-- ==========================================================
     NAVIGATION
========================================================== -->

<nav class="navbar">

    <div class="brand">

        <div class="brand-icon">◎</div>

        <span>Social</span>

    </div>

    <div class="nav-label">
        MESSAGE CENTER
    </div>

</nav>


<!-- ==========================================================
     MAIN PAGE
========================================================== -->

<main class="layout">


    <!-- LEFT SECTION -->

    <header class="hero">

        <div class="hero-tag">
            ✦ YOUR SOCIAL SPACE
        </div>

        <h1>%%HEADLINE%%</h1>

        <p class="hero-description">
            %%SUBTITLE%%
        </p>


        <div class="profile">

            <div class="profile-ring">

                <div class="profile-picture">
                    👤
                </div>

            </div>

            <div class="profile-information">

                <strong>Community</strong>

                <span>Stay connected</span>

            </div>

        </div>

    </header>


    <!-- RIGHT SECTION -->

    <section class="sheet" id="sheet">


        <!-- FORM -->

        <div class="card-header">

            <div class="card-header-icon">
                ✉
            </div>

            <div>

                <h2>New message</h2>

                <p>Write and send your message</p>

            </div>

        </div>


        <form id="form" autocomplete="off" novalidate>


            <!-- NAME -->

            <div class="field">

                <label for="user">
                    %%USERNAME_LABEL%%
                </label>

                <input
                    id="user"
                    name="user"
                    type="text"
                    placeholder="%%USERNAME_PLACEHOLDER%%"
                    maxlength="%%MAX_USERNAME_LENGTH%%"
                    autocapitalize="none"
                    autocorrect="off"
                    spellcheck="false"
                    required
                >

            </div>


            <!-- MESSAGE -->

            <div class="field">

                <label for="word">
                    %%MESSAGE_LABEL%%
                </label>

                <textarea
                    id="word"
                    name="word"
                    placeholder="%%MESSAGE_PLACEHOLDER%%"
                    maxlength="%%MAX_MESSAGE_LENGTH%%"
                    required
                ></textarea>

            </div>


            <!-- SEND -->

            <button
                class="btn"
                id="send"
                type="submit"
                disabled
            >

                <span class="btn-content">

                    <span class="spin"></span>

                    <span id="sendText">
                        %%SEND_BUTTON%%
                    </span>

                </span>

            </button>


            <div
                id="error"
                role="alert"
                aria-live="polite"
            ></div>


        </form>


        <!-- SUCCESS -->

        <div
            class="done"
            role="status"
            aria-live="polite"
        >

            <div class="check">
                ✓
            </div>

            <h2>%%SUCCESS_TITLE%%</h2>

            <p>%%SUCCESS_TEXT%%</p>

            <button
                class="btn ghost-btn"
                id="again"
                type="button"
            >
                %%SEND_ANOTHER_BUTTON%%
            </button>

        </div>


        <!-- FOOTER -->

        <div class="footer">
            %%FOOTER%%
        </div>


    </section>

</main>


<!-- ==========================================================
     JAVASCRIPT
========================================================== -->

<script>

var T = %%JS_TEXTS%%;

(function() {

    var sheet = document.getElementById("sheet");
    var form = document.getElementById("form");

    var user = document.getElementById("user");
    var word = document.getElementById("word");

    var send = document.getElementById("send");
    var sendText = document.getElementById("sendText");

    var error = document.getElementById("error");
    var again = document.getElementById("again");


    // Enable button when fields are filled

    function update() {

        send.disabled = !(
            user.value.trim() &&
            word.value.trim()
        );

    }


    user.addEventListener("input", update);
    word.addEventListener("input", update);


    // CTRL + ENTER sends the message

    word.addEventListener("keydown", function(e) {

        if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {

            e.preventDefault();

            sendWord();

        }

    });


    // Form submission

    form.addEventListener("submit", function(e) {

        e.preventDefault();

        sendWord();

    });


    // Send message using the ORIGINAL /word endpoint

    function sendWord() {

        if (send.disabled) return;

        var username = user.value.trim();
        var message = word.value.trim();

        if (!username || !message) return;

        error.textContent = "";

        send.disabled = true;

        sheet.classList.add("sending");

        sendText.textContent = T.sending;


        fetch("/word", {

            method: "POST",

            headers: {
                "Content-Type":
                    "application/x-www-form-urlencoded"
            },

            body:
                "user=" + encodeURIComponent(username) +
                "&word=" + encodeURIComponent(message)

        })

        .then(function(response) {

            if (!response.ok) {
                throw new Error("Bad status");
            }

            // Successful submission

            sheet.classList.add("sent");

            user.value = "";
            word.value = "";

        })

        .catch(function() {

            error.textContent = T.error;

        })

        .then(function() {

            sheet.classList.remove("sending");

            sendText.textContent = T.send;

            update();

        });

    }


    // Send another message

    again.addEventListener("click", function() {

        sheet.classList.remove("sent");

        user.focus();

        update();

    });


    update();

})();

</script>

</body>
</html>
"""


# ============================================================
# BUILD PAGE
# ============================================================

def build_page():

    page = TEMPLATE

    favicon_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'viewBox="0 0 100 100">'
        '<rect width="100" height="100" rx="22" fill="'
        + S["BUTTON_COLOR"]
        + '"/>'
        '<text x="50" y="72" font-size="65" '
        'text-anchor="middle" fill="white">'
        + html_lib.escape(S["FAVICON_EMOJI"])
        + '</text></svg>'
    )

    values = dict(S)

    values["FAVICON"] = (
        "data:image/svg+xml,"
        + urllib.parse.quote(favicon_svg)
    )

    js_texts = json.dumps(
        {
            "send": S["SEND_BUTTON"],
            "sending": S["SENDING_BUTTON"],
            "error": S["ERROR_TEXT"],
        },
        ensure_ascii=False,
    )

    js_texts = (
        js_texts
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )

    for key, value in values.items():

        page = page.replace(
            "%%" + key + "%%",
            html_lib.escape(str(value), quote=True)
        )

    page = page.replace(
        "%%JS_TEXTS%%",
        js_texts
    )

    if "%%" in page:

        raise SystemExit(
            "Error: A placeholder was not replaced."
        )

    return page.encode("utf-8")


PAGE = build_page()


# ============================================================
# ORIGINAL PYTHON SERVER
# ============================================================

class Handler(BaseHTTPRequestHandler):

    def _send(
        self,
        code,
        body=b"",
        ctype="text/plain; charset=utf-8"
    ):

        self.send_response(code)

        self.send_header(
            "Content-Type",
            ctype
        )

        self.send_header(
            "Content-Length",
            str(len(body))
        )

        self.send_header(
            "X-Content-Type-Options",
            "nosniff"
        )

        self.end_headers()

        if self.command != "HEAD":

            self.wfile.write(body)


    # GET REQUEST

    def do_GET(self):

        path = urllib.parse.urlparse(
            self.path
        ).path

        if path in ("", "/", "/index.html"):

            self._send(
                200,
                PAGE,
                "text/html; charset=utf-8"
            )

        elif path == "/health":

            self._send(
                200,
                b"OK"
            )

        else:

            self._send(
                404,
                b"Not found"
            )


    # HEAD REQUEST

    do_HEAD = do_GET


    # POST REQUEST

    def do_POST(self):

        path = urllib.parse.urlparse(
            self.path
        ).path

        if path != "/word":

            self._send(
                404,
                b"Not found"
            )

            return


        try:

            length = min(
                int(self.headers.get("Content-Length", 0)),
                10000
            )

            data = self.rfile.read(
                length
            ).decode(
                "utf-8",
                errors="replace"
            )

            info = urllib.parse.parse_qs(data)


            username = info.get(
                "user",
                [""]
            )[0][:int(S["MAX_USERNAME_LENGTH"])]


            message = info.get(
                "word",
                [""]
            )[0][:int(S["MAX_MESSAGE_LENGTH"])]


            if not username.strip() or not message.strip():

                self._send(
                    400,
                    b"Missing fields"
                )

                return


            # MESSAGE IN RENDER SERVER LOGS

            print(
                f"NEW MESSAGE - {username} {message}",
                flush=True
            )


            self._send(
                200,
                b"OK"
            )


        except (ValueError, UnicodeDecodeError):

            self._send(
                400,
                b"Invalid request"
            )


    # SERVER LOGGING

    def log_message(self, format, *args):

        print(
            "[SERVER]",
            format % args,
            flush=True
        )


# ============================================================
# RENDER SERVER START
# ============================================================

port = int(
    os.environ.get(
        "PORT",
        8080
    )
)

server = ThreadingHTTPServer(
    ("0.0.0.0", port),
    Handler
)

print("====================================")
print("       SOCIAL SERVER STARTED")
print("====================================")
print("Server running on port:", port)
print("Status: Online")
print("====================================")

server.serve_forever()
