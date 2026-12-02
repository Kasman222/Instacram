                            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="4" width="18" height="16" rx="3"></rect><circle cx="8.5" cy="9" r="1.5"></circle><path d="m21 15-5-5L5 20"></path></svg>
                            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 21s-8-4.4-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 6.6-8 11-8 11Z"></path></svg>
                        </span>
                    </div>

                    <button class="btn" id="send" type="submit" disabled>
                        <span class="btn-content">
                            <span class="spin"></span>
                            <span id="sendText">%%SEND_BUTTON%%</span>
                        </span>
                    </button>
                    <div id="error" role="alert" aria-live="polite"></div>
                </form>
            </div>

            <div class="post-actions" aria-hidden="true">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1.1-1.1a5.5 5.5 0 0 0-7.8 7.8l1.1 1.1L12 21l7.8-7.5 1.1-1.1a5.5 5.5 0 0 0-.1-7.8Z"></path></svg>
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.4 8.4 0 0 1-3.8-.9L3 21l1.9-5.7a8.4 8.4 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.4 8.4 0 0 1 3.8-.9h.5a8.5 8.5 0 0 1 8 8v.5Z"></path></svg>
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m21 3-7.5 18-3.8-7.7L2 9.5 21 3Z"></path><path d="M9.7 13.3 21 3"></path></svg>
            </div>
            <div class="post-caption"><strong>social.community</strong> A little space to share what's on your mind.</div>

            <div class="done" role="status" aria-live="polite">
                <div class="success-ring"><div class="success-inner">✓</div></div>
                <h2>%%SUCCESS_TITLE%%</h2>
                <p>%%SUCCESS_TEXT%%</p>
                <button class="btn ghost-btn" id="again" type="button">%%SEND_ANOTHER_BUTTON%%</button>
            </div>

            <div class="footer">%%FOOTER%%</div>
        </article>
    </section>

    <aside class="right-sidebar">
        <div class="account-row">
            <div class="account-avatar">S</div>
            <div class="account-data"><strong>social.community</strong><span>Welcome to Social</span></div>
            <a class="switch-link" href="#">You</a>
        </div>
        <div class="suggestions-head"><strong>Suggestions for you</strong><a href="#">See all</a></div>
        <div class="suggestion"><div class="suggestion-avatar">A</div><div class="suggestion-info"><strong>alex.design</strong><span>Suggested for you</span></div><a class="switch-link" href="#">Follow</a></div>
        <div class="suggestion"><div class="suggestion-avatar">M</div><div class="suggestion-info"><strong>mia.daily</strong><span>New to Social</span></div><a class="switch-link" href="#">Follow</a></div>
        <div class="suggestion"><div class="suggestion-avatar">J</div><div class="suggestion-info"><strong>jaycreates</strong><span>Suggested for you</span></div><a class="switch-link" href="#">Follow</a></div>
        <div class="right-note">About · Help · Press · API · Jobs<br>Privacy · Terms · Locations · Language<br><br>© 2026 SOCIAL</div>
    </aside>
</main>

<nav class="mobile-nav" aria-hidden="true">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1V10Z"></path></svg>
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"><rect x="3" y="3" width="18" height="18" rx="5"></rect><path d="M8 3v18M3 12h18"></path></svg>
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><rect x="3" y="3" width="18" height="18" rx="5"></rect><path d="M12 8v8M8 12h8"></path></svg>
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M21 11.5a8.4 8.4 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.4 8.4 0 0 1-3.8-.9L3 21l1.9-5.7a8.4 8.4 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.4 8.4 0 0 1 3.8-.9h.5a8.5 8.5 0 0 1 8 8v.5Z"></path></svg>
    <div class="mini-avatar">S</div>
</nav>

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

    function update() {
        send.disabled = !(user.value.trim() && word.value.trim());
    }

    user.addEventListener("input", update);
    word.addEventListener("input", update);

    word.addEventListener("keydown", function(e) {
        if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
            e.preventDefault();
            sendWord();
        }
    });

    form.addEventListener("submit", function(e) {
        e.preventDefault();
        sendWord();
    });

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
            headers: { "Content-Type": "application/x-www-form-urlencoded" },
            body: "user=" + encodeURIComponent(username) +
                  "&word=" + encodeURIComponent(message)
        })
        .then(function(response) {
            if (!response.ok) throw new Error("Bad status");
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
'''


# ============================================================
# BUILD PAGE
# ============================================================

def build_page():
    page = TEMPLATE

    favicon_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
        '<rect width="100" height="100" rx="22" fill="'
        + S["BUTTON_COLOR"]
        + '"/>'
        '<text x="50" y="72" font-size="65" text-anchor="middle" fill="white">'
        + html_lib.escape(S["FAVICON_EMOJI"])
        + '</text></svg>'
    )

    values = dict(S)
    values["FAVICON"] = "data:image/svg+xml," + urllib.parse.quote(favicon_svg)

    js_texts = json.dumps(
        {
            "send": S["SEND_BUTTON"],
            "sending": S["SENDING_BUTTON"],
            "error": S["ERROR_TEXT"],
        },
        ensure_ascii=False,
    ).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")

    for key, value in values.items():
        page = page.replace(
            "%%" + key + "%%",
            html_lib.escape(str(value), quote=True),
        )

    page = page.replace("%%JS_TEXTS%%", js_texts)

    if "%%" in page:
        raise RuntimeError("Error: A placeholder was not replaced.")

    return page.encode("utf-8")


PAGE = build_page()


# ============================================================
# ORIGINAL PYTHON SERVER - SAME ROUTES AND MESSAGE HANDLING
# ============================================================

class Handler(BaseHTTPRequestHandler):

    def _send(self, code, body=b"", ctype="text/plain; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
