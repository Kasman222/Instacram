
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import html
import json
import os
import urllib.parse

# ============================================================
# SETTINGS - HIER KANNST DU ALLES ANPASSEN
# ============================================================

SETTINGS = {
    # Website
    "PAGE_TITLE": "Social | Messages",
    "HEADLINE": "Share something.",
    "SUBTITLE": "A simple place to send a message.",

    # Eingabefelder
    "USERNAME_LABEL": "Your name",
    "USERNAME_PLACEHOLDER": "Enter your name",
    "MESSAGE_LABEL": "Your message",
    "MESSAGE_PLACEHOLDER": "Write something...",

    # Buttons
    "SEND_BUTTON": "Send message",
    "SENDING_BUTTON": "Sending...",
    "SEND_ANOTHER_BUTTON": "Send another message",

    # Meldungen
    "SUCCESS_TITLE": "Message sent!",
    "SUCCESS_TEXT": "Your message was successfully submitted.",
    "ERROR_TEXT": "Something went wrong. Please try again.",

    # Footer
    "FOOTER": "Independent social experience | Powered by Python",

    # Zeichenbegrenzung
    "MAX_USERNAME_LENGTH": 60,
    "MAX_MESSAGE_LENGTH": 300,

    # Farben
    "BACKGROUND_COLOR": "#FAFAFA",
    "BUTTON_COLOR": "#0095F6",
}

S = SETTINGS


# ============================================================
# WEBSITE DESIGN
# ============================================================

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">

<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#ffffff">

<title>%%PAGE_TITLE%%</title>

<style>

/* ==========================================================
   GENERAL
========================================================== */

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI",
                 Roboto, Helvetica, Arial, sans-serif;

    background: %%BACKGROUND_COLOR%%;
    color: #262626;

    min-height: 100vh;
    -webkit-font-smoothing: antialiased;
}

/* ==========================================================
   NAVIGATION
========================================================== */

.navbar {
    height: 66px;

    background: #ffffff;
    border-bottom: 1px solid #dbdbdb;

    display: flex;
    align-items: center;
    justify-content: space-between;

    padding: 0 7%;

    position: sticky;
    top: 0;
    z-index: 10;
}

.logo {
    display: flex;
    align-items: center;
    gap: 10px;

    font-size: 25px;
    font-weight: 800;
    letter-spacing: -1px;
}

.logo-icon {
    width: 32px;
    height: 32px;

    border-radius: 10px;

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
    font-size: 23px;
}

.nav-right {
    color: #737373;
    font-size: 13px;
    font-weight: 650;
    letter-spacing: 1px;
}

/* ==========================================================
   MAIN LAYOUT
========================================================== */

.container {
    max-width: 1000px;

    margin: 55px auto;
    padding: 0 20px;

    display: grid;
    grid-template-columns: 1fr 420px;

    gap: 75px;
    align-items: center;
}

/* ==========================================================
   LEFT SECTION
========================================================== */

.hero {
    padding: 25px;
}

.hero-label {
    display: inline-block;

    color: #0095f6;
    background: #eaf5ff;

    border-radius: 30px;

    padding: 8px 14px;

    font-size: 12px;
    font-weight: 700;

    margin-bottom: 22px;
}

.hero h1 {
    font-size: clamp(38px, 5vw, 58px);

    line-height: 1.08;
    letter-spacing: -2.5px;

    margin-bottom: 18px;
}

.hero p {
    color: #737373;

    font-size: 16px;
    line-height: 1.8;

    max-width: 390px;
}

/* PROFILE */

.profile-card {
    margin-top: 35px;

    display: flex;
    align-items: center;
    gap: 14px;
}

.avatar {
    width: 58px;
    height: 58px;

    border-radius: 50%;
    padding: 3px;

    background: linear-gradient(
        45deg,
        #feda75,
        #fa7e1e,
        #d62976,
        #962fbf,
        #4f5bd5
    );
}

.avatar-inner {
    width: 100%;
    height: 100%;

    border: 3px solid white;
    border-radius: 50%;

    background: #eeeeee;

    display: grid;
    place-items: center;

    font-size: 24px;
}

.profile-info strong {
    display: block;
    font-size: 14px;
}

.profile-info span {
    display: block;

    color: #8e8e8e;
    font-size: 12px;

    margin-top: 4px;
}

/* ==========================================================
   MESSAGE CARD
========================================================== */

.card {
    background: #ffffff;

    border: 1px solid #dbdbdb;
    border-radius: 16px;

    padding: 30px;

    box-shadow: 0 15px 50px rgba(0,0,0,.045);

    animation: appear .6s ease both;
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(20px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* CARD HEADER */

.card-header {
    display: flex;
    align-items: center;
    gap: 12px;

    margin-bottom: 28px;
}

.card-icon {
    width: 43px;
    height: 43px;

    border-radius: 12px;

    background: #f3f8ff;
    color: #0095f6;

    display: grid;
    place-items: center;

    font-size: 21px;
}

.card-header h2 {
    font-size: 17px;
    font-weight: 750;
}

.card-header p {
    font-size: 12px;
    color: #8e8e8e;

    margin-top: 4px;
}

/* ==========================================================
   INPUT FIELDS
========================================================== */

.field {
    margin-bottom: 19px;
}

.field label {
    display: block;

    font-size: 13px;
    font-weight: 650;

    margin: 0 0 8px 2px;
}

.field input,
.field textarea {
    width: 100%;

    border: 1px solid #dbdbdb;
    background: #fafafa;

    border-radius: 10px;

    padding: 14px 15px;

    font-family: inherit;
    font-size: 14px;

    outline: none;

    transition: .2s ease;
}

.field textarea {
    min-height: 125px;

    resize: vertical;
    line-height: 1.6;
}

.field input:focus,
.field textarea:focus {
    border-color: #0095f6;
    background: #ffffff;

    box-shadow: 0 0 0 3px rgba(0,149,246,.09);
}

.field input::placeholder,
.field textarea::placeholder {
    color: #a8a8a8;
}

/* ==========================================================
   BUTTON
========================================================== */

.btn {
    width: 100%;

    border: none;
    border-radius: 9px;

    padding: 14px;

    background: %%BUTTON_COLOR%%;
    color: white;

    font-size: 14px;
    font-weight: 750;

    cursor: pointer;

    transition: .2s;
}

.btn:hover {
    filter: brightness(.94);
    transform: translateY(-1px);
}

.btn:active {
    transform: scale(.98);
}

.btn:disabled {
    opacity: .5;
    cursor: not-allowed;
    transform: none;
}

/* ==========================================================
   ERROR MESSAGE
========================================================== */

.error {
    color: #ed4956;

    font-size: 13px;
    text-align: center;

    margin-top: 13px;
    min-height: 18px;
}

/* ==========================================================
   SUCCESS SCREEN
========================================================== */

.success {
    display: none;
    text-align: center;

    padding: 25px 0;
}

.success-icon {
    width: 65px;
    height: 65px;

    background: #e7f8ed;
    color: #20a65a;

    border-radius: 50%;

    display: grid;
    place-items: center;

    font-size: 30px;

    margin: 0 auto 20px;
}

.success h2 {
    font-size: 23px;
    margin-bottom: 10px;
}

.success p {
    color: #737373;

    font-size: 14px;
    line-height: 1.6;

    margin-bottom: 23px;
}

/* ==========================================================
   FOOTER
========================================================== */

.footer {
    text-align: center;

    color: #a8a8a8;
    font-size: 11px;

    margin-top: 22px;

    line-height: 1.6;
}

/* ==========================================================
   TABLET
========================================================== */

@media (max-width: 800px) {

    .container {
        grid-template-columns: 1fr;

        max-width: 480px;

        gap: 30px;
        margin: 30px auto;
    }

    .hero {
        text-align: center;
        padding: 10px;
    }

    .hero p {
        margin: auto;
    }

    .profile-card {
        justify-content: center;
    }

    .hero h1 {
        font-size: 39px;
    }

}

/* ==========================================================
   MOBILE
========================================================== */

@media (max-width: 480px) {

    .navbar {
        padding: 0 18px;
    }

    .container {
        margin: 20px auto;
        padding: 0 13px;
    }

    .card {
        padding: 23px 19px;
    }

    .nav-right {
        font-size: 11px;
    }

}

/* REDUCED MOTION */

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

<!-- ========================================================
     NAVIGATION
======================================================== -->

<nav class="navbar">

    <div class="logo">

        <div class="logo-icon">◎</div>

        <span>Social</span>

    </div>

    <div class="nav-right">
        MESSAGE CENTER
    </div>

</nav>


<!-- ========================================================
     MAIN CONTENT
======================================================== -->

<main class="container">


    <!-- LEFT SIDE -->

    <section class="hero">

        <span class="hero-label">
            ✦ YOUR SOCIAL SPACE
        </span>

        <h1>%%HEADLINE%%</h1>

        <p>%%SUBTITLE%%</p>


        <!-- PROFILE -->

        <div class="profile-card">

            <div class="avatar">

                <div class="avatar-inner">
                    👤
                </div>

            </div>

            <div class="profile-info">

                <strong>Community</strong>

                <span>
                    Independent social experience
                </span>

            </div>

        </div>

    </section>



    <!-- RIGHT SIDE -->

    <section class="card">


        <!-- FORM -->

        <div id="formArea">

            <div class="card-header">

                <div class="card-icon">
                    ✉
                </div>

                <div>

                    <h2>New message</h2>

                    <p>
                        Send your message below
                    </p>

                </div>

            </div>


            <form id="messageForm" autocomplete="off">


                <!-- USERNAME -->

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
                        autocomplete="name"
                        required
                    >

                </div>


                <!-- MESSAGE -->

                <div class="field">

                    <label for="message">
                        %%MESSAGE_LABEL%%
                    </label>

                    <textarea
                        id="message"
                        name="word"
                        placeholder="%%MESSAGE_PLACEHOLDER%%"
                        maxlength="%%MAX_MESSAGE_LENGTH%%"
                        required
                    ></textarea>

                </div>


                <!-- SEND BUTTON -->

                <button
                    class="btn"
                    id="send"
                    type="submit"
                >
                    %%SEND_BUTTON%%
                </button>

                <div
                    class="error"
                    id="error"
                    role="alert"
                ></div>

            </form>

        </div>



        <!-- SUCCESS MESSAGE -->

        <div
            class="success"
            id="success"
            role="status"
            aria-live="polite"
        >

            <div class="success-icon">
                ✓
            </div>

            <h2>%%SUCCESS_TITLE%%</h2>

            <p>%%SUCCESS_TEXT%%</p>

            <button
                class="btn"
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



<!-- ========================================================
     JAVASCRIPT
======================================================== -->

<script>

const TEXTS = %%JS_TEXTS%%;

const form = document.getElementById("messageForm");

const send = document.getElementById("send");

const error = document.getElementById("error");

const formArea = document.getElementById("formArea");

const success = document.getElementById("success");


// SEND MESSAGE

form.addEventListener("submit", async function(e) {

    e.preventDefault();

    if (!form.reportValidity()) {
        return;
    }

    const username = document
        .getElementById("user")
        .value
        .trim();

    const message = document
        .getElementById("message")
        .value
        .trim();


    if (!username || !message) {
        return;
    }


    // Loading state

    send.disabled = true;

    send.textContent = TEXTS.sending;

    error.textContent = "";


    try {

        const response = await fetch("/message", {

            method: "POST",

            headers: {
                "Content-Type":
                    "application/x-www-form-urlencoded"
            },

            body: new URLSearchParams({

                user: username,

                word: message

            })

        });


        if (!response.ok) {

            throw new Error("Request failed");

        }


        // Show success screen

        formArea.style.display = "none";

        success.style.display = "block";

        form.reset();


    } catch (err) {

        error.textContent = TEXTS.error;

        send.disabled = false;

        send.textContent = TEXTS.send;

    }

});


// SEND ANOTHER MESSAGE

document
    .getElementById("again")
    .addEventListener("click", function() {

        success.style.display = "none";

        formArea.style.display = "block";

        send.disabled = false;

        send.textContent = TEXTS.send;

        document.getElementById("user").focus();

    });

</script>

</body>
</html>
"""


# ============================================================
# BUILD WEBSITE
# ============================================================

def build_page():

    page = TEMPLATE

    values = dict(S)

    js_texts = json.dumps(
        {
            "send": S["SEND_BUTTON"],
            "sending": S["SENDING_BUTTON"],
            "error": S["ERROR_TEXT"]
        },
        ensure_ascii=False
    )

    # Prevent HTML script-tag injection in JavaScript strings
    js_texts = (
        js_texts
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )

    # Replace HTML placeholders

    for key, value in values.items():

        placeholder = "%%" + key + "%%"

        page = page.replace(
            placeholder,
            html.escape(str(value), quote=True)
        )

    # Replace JavaScript texts

    page = page.replace(
        "%%JS_TEXTS%%",
        js_texts
    )

    # Check for missing placeholders

    if "%%" in page:

        raise RuntimeError(
            "Error: A placeholder was not replaced."
        )

    return page.encode("utf-8")


PAGE = build_page()


# ============================================================
# PYTHON HTTP SERVER
# ============================================================

class Handler(BaseHTTPRequestHandler):

    server_version = "SocialServer/1.0"


    # --------------------------------------------------------
    # RESPONSE
    # --------------------------------------------------------

    def _send(
        self,
        code,
        body=b"",
        content_type="text/plain; charset=utf-8"
    ):

        self.send_response(code)

        self.send_header(
            "Content-Type",
            content_type
        )

        self.send_header(
            "Content-Length",
            str(len(body))
        )

        self.send_header(
            "X-Content-Type-Options",
            "nosniff"
        )

        self.send_header(
            "Referrer-Policy",
            "strict-origin-when-cross-origin"
        )

        self.end_headers()

        if self.command != "HEAD":

            self.wfile.write(body)


    # --------------------------------------------------------
    # GET REQUEST
    # --------------------------------------------------------

    def do_GET(self):

        path = urllib.parse.urlparse(
            self.path
        ).path

        if path in ("/", "/index.html"):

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


    # --------------------------------------------------------
    # HEAD REQUEST
    # --------------------------------------------------------

    def do_HEAD(self):

        path = urllib.parse.urlparse(
            self.path
        ).path

        if path in ("/", "/index.html"):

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


    # --------------------------------------------------------
    # POST REQUEST - RECEIVE MESSAGE
    # --------------------------------------------------------

    def do_POST(self):

        path = urllib.parse.urlparse(
            self.path
        ).path

        if path != "/message":

            self._send(
                404,
                b"Not found"
            )

            return


        try:

            length = int(
                self.headers.get(
                    "Content-Length",
                    0
                )
            )

            if length <= 0 or length > 10000:

                self._send(
                    413,
                    b"Invalid request size"
                )

                return


            data = self.rfile.read(
                length
            ).decode(
                "utf-8"
            )


            info = urllib.parse.parse_qs(
                data
            )


            username = info.get(
                "user",
                [""]
            )[0].strip()


            message = info.get(
                "word",
                [""]
            )[0].strip()


            # Character limits

            username = username[
                :int(S["MAX_USERNAME_LENGTH"])
            ]

            message = message[
                :int(S["MAX_MESSAGE_LENGTH"])
            ]


            # Empty input protection

            if not username or not message:

                self._send(
                    400,
                    b"Missing fields"
                )

                return


            # Show message in Render logs

            print(
                "\n"
                "====================================\n"
                "           NEW MESSAGE\n"
                "====================================\n"
                f"Name: {username}\n"
                f"Message: {message}\n"
                "====================================\n",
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


    # --------------------------------------------------------
    # SERVER LOGGING
    # --------------------------------------------------------

    def log_message(self, format, *args):

        print(
            "[SERVER]",
            format % args,
            flush=True
        )


# ============================================================
# START SERVER - RENDER COMPATIBLE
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
print(f"Server port: {port}")
print("Status: Online")
print("====================================")


try:

    server.serve_forever()

except KeyboardInterrupt:

    print("\nServer shutting down...")

finally:

    server.server_close()
