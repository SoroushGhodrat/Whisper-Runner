"""Update banner: a slim strip across the top of the window when a newer release is out, with links to its
release notes and to skip it."""

import tkinter as tk
import webbrowser

from ..config import REPO_URL
from ..i18n import tr
from ..theme import ACCENT, BG, GREEN, MUTED, TEXT, mix, px
from ..widgets import Button, Card, label


class UpdateBanner(Card):
    def __init__(self, parent, on_skip, on_close):
        """`on_skip(version)`: don't remind about this version again; `on_close()`: hide it for now."""
        fill = mix(GREEN, BG, 0.84)
        super().__init__(parent, fill, radius=12, pad=8)
        self.on_skip, self.version = on_skip, None
        p = self.inner
        p.grid_columnconfigure(1, weight=1)
        label(p, "↑", "h", GREEN).grid(row=0, column=0, padx=(px(6), px(10)))
        self.text = label(p, "", "body", TEXT, anchor="w")
        self.text.grid(row=0, column=1, sticky="ew")
        link = label(p, tr("What's new"), "body", ACCENT, cursor="hand2")
        link.grid(row=0, column=2, padx=(px(12), px(12)))
        link.bind("<Button-1>", lambda e: self.version and webbrowser.open(f"{REPO_URL}/releases/tag/v{self.version}"))
        Button(p, tr("Skip this version"), lambda: self.on_skip(self.version), color=GREEN, style="outline",
               height=28, padx=12).grid(row=0, column=3)
        close = label(p, "✕", "body", MUTED, cursor="hand2")
        close.grid(row=0, column=4, padx=(px(12), px(6)))
        close.bind("<Button-1>", lambda e: on_close())
        close.bind("<Enter>", lambda e: close.config(fg=TEXT))
        close.bind("<Leave>", lambda e: close.config(fg=MUTED))

    def set_version(self, version):
        self.version = version
        self.text.config(text=tr("Whisper Runner {version} is available.", version=version))
