from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import html as html_lib
import json
import os
import urllib.parse

# ============================================================
# SETTINGS - HIER KANNST DU ALLES ANPASSEN
# ============================================================

SETTINGS = {
    "PAGE_TITLE": "Social | Messages",
    "HEADLINE": "Share something.",
    "SUBTITLE": "A simple place to share a message.",

    "USERNAME_LABEL": "Name",
    "USERNAME_PLACEHOLDER": "Your name",
    "MESSAGE_LABEL": "Message",
    "MESSAGE_PLACEHOLDER": "Write something...",

    "SEND_BUTTON": "Share message",
    "SENDING_BUTTON": "Sharing...",
    "SEND_ANOTHER_BUTTON": "Write another message",

    "SUCCESS_TITLE": "Your message was shared!",
    "SUCCESS_TEXT": "Your message has been received successfully.",
    "ERROR_TEXT": "Something went wrong. Please check your connection and try again.",

    "FOOTER": "About · Help · Privacy · Terms · Powered by Python",
    "FAVICON_EMOJI": "◎",
    "MAX_USERNAME_LENGTH": 60,
    "MAX_MESSAGE_LENGTH": 300,

    "BACKGROUND_COLOR": "#fafafa",
    "BUTTON_COLOR": "#0095f6",
}

S = SETTINGS


# ============================================================
# INSTAGRAM-INSPIRED FRONTEND
# The Python routes and message handling remain unchanged.
# ============================================================

TEMPLATE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>%%PAGE_TITLE%%</title>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="%%FAVICON%%">
<style>
:root {
    --page: %%BACKGROUND_COLOR%%;
    --blue: %%BUTTON_COLOR%%;
    --text: #262626;
    --muted: #8e8e8e;
    --line: #dbdbdb;
    --white: #ffffff;
    --soft: #f5f5f5;
}

* { box-sizing: border-box; }
html { min-height: 100%; scroll-behavior: smooth; }
body {
    margin: 0;
    min-height: 100vh;
    background: var(--page);
    color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    -webkit-font-smoothing: antialiased;
}
button, input, textarea { font: inherit; }
button { -webkit-tap-highlight-color: transparent; }

/* Top bar */
.topbar {
    height: 62px;
    background: var(--white);
    border-bottom: 1px solid var(--line);
    position: sticky;
    top: 0;
    z-index: 20;
}
.topbar-inner {
    width: min(1200px, calc(100% - 44px));
    height: 100%;
    margin: 0 auto;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 24px;
}
.brand {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    color: var(--text);
    text-decoration: none;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: -1.3px;
    white-space: nowrap;
}
.brand-mark {
    width: 30px;
    height: 30px;
    display: grid;
    place-items: center;
    border-radius: 9px;
    color: #fff;
    background: linear-gradient(135deg, #feda75 0%, #fa7e1e 28%, #d62976 58%, #962fbf 78%, #4f5bd5 100%);
    box-shadow: 0 2px 7px rgba(214, 41, 118, .18);
}
.brand-mark svg { width: 20px; height: 20px; }
.searchbox {
    width: 270px;
    height: 37px;
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 0 13px;
    border-radius: 9px;
    background: #efefef;
    color: var(--muted);
    font-size: 14px;
}
.searchbox svg { width: 16px; height: 16px; }
.top-actions { display: flex; align-items: center; gap: 19px; color: var(--text); }
.top-actions svg { width: 23px; height: 23px; display: block; }
.top-avatar, .mini-avatar {
    display: grid;
    place-items: center;
    border-radius: 50%;
    background: linear-gradient(145deg, #f4d8c8, #e6bca8 48%, #9a6d61);
    color: white;
    font-weight: 700;
}
.top-avatar { width: 27px; height: 27px; font-size: 12px; }

/* Main three-column Instagram-like layout */
.app {
    width: min(1200px, calc(100% - 44px));
    margin: 0 auto;
    display: grid;
    grid-template-columns: 220px minmax(0, 620px) 280px;
    gap: 32px;
    align-items: start;
}
.left-sidebar {
    min-height: calc(100vh - 62px);
    padding: 28px 0 22px;
    border-right: 1px solid transparent;
    position: sticky;
    top: 62px;
}
.side-nav { display: flex; flex-direction: column; gap: 7px; }
.nav-item {
