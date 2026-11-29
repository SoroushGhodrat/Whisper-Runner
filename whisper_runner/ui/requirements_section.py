"""Requirements: Python, Whisper, torch, FFmpeg and tkinterdnd2, each with its installed and latest
version and, when needed, the command that installs or updates it: its button runs the command in a
terminal, and clicking the command copies it."""

import tkinter as tk

from ..i18n import tr, tr_note
from ..platform_utils import os_name, run_in_terminal
from ..theme import ACCENT, BG, CARD, FONT, GREEN, MUTED, ORANGE, PURPLE, RED, mix, px
from ..widgets import Accordion, Badge, Button, autowrap, clear, label
from .info_dialog import InfoDialog, InfoIcon

BADGES = {"ok": ("Up to date", GREEN), "update": ("Update", ORANGE), "missing": ("Missing", RED),
          "warn": ("CPU build", ORANGE), "unknown": ("Couldn't check", MUTED), "optional": ("Optional", PURPLE)}

# States whose command can be run from a button, and the button's text.
ACTIONS = {"update": "Update", "missing": "Install", "warn": "Install CUDA build", "optional": "Install"}

# What each requirement is, shown by its info icon. Keys are item names without " (optional)".
INFO = {
    "Python": (
        "Python is the programming language Whisper Runner and Whisper are written in, so it runs both. "
        "Keeping it on the latest release of your version (for example 3.13) gives you bug and security "
        "fixes. A newer version (for example 3.14) is a separate install, where Whisper and torch would "
        "need installing again."),
    "openai-whisper": (
        "OpenAI Whisper is the speech recognition that turns what is said in a recording into text. It "
        "downloads the model you choose (tiny to large-v3) the first time and runs it on this computer. "
        "Your recordings are never uploaded."),
    "torch": (
        "PyTorch (torch) is the library that does Whisper's heavy calculations. It can run on the "
        "processor (CPU) or, with the CUDA build, on an NVIDIA graphics card, which is many times faster. "
        "On Windows the standard build uses only the CPU, so if you have an NVIDIA card, install the CUDA "
        "build."),
    "FFmpeg": (
        "FFmpeg is a program that reads almost every audio and video format. Whisper needs it to turn "
        "your recording into plain audio before transcribing, so without it nothing can be transcribed. "
        "Whisper Runner also uses it to find the recording's length."),
    "tkinterdnd2": (
        "tkinterdnd2 adds drag and drop to the window, so you can drop a recording onto the app instead "
        "of choosing it from a folder. It is optional: everything else works without it."),
}


class RequirementsSection(Accordion):
    def __init__(self, parent, group, on_open, on_restart):
        """`on_restart`: the "Restart app" button was clicked."""
        super().__init__(parent, tr("Requirements"), group, on_open)
        self.on_restart = on_restart
        self.items = None
        self.restart_offered = False  # a command was started from here, so offer a restart
        label(self.body, tr("Checking…"), "small", MUTED).grid(row=0, column=0, sticky="w")

    def show(self, items):
        """`items` from requirements.check_requirements()."""
        self.items = items
        body = self.body
        clear(body)
        label(body, tr("Commands for {os}", os=os_name()), "tiny", MUTED).grid(row=0, column=0, sticky="w",
                                                                              pady=(0, px(10)))
        for i, it in enumerate(items):
            block = tk.Frame(body, bg=CARD)
            block.grid(row=i * 2 + 1, column=0, sticky="ew", pady=(0 if i == 0 else px(8), 0))
            block.grid_columnconfigure(0, weight=1)
            title = tk.Frame(block, bg=CARD)
            title.grid(row=0, column=0, sticky="w")
            label(title, tr(it["name"]), "h").grid(row=0, column=0, sticky="w")
            key = it["name"].split(" (")[0]
            if key in INFO:
                InfoIcon(title, lambda k=key: InfoDialog(self.winfo_toplevel(), k, tr(INFO[k]))).grid(
                    row=0, column=1, padx=(px(6), 0))
            text, color = BADGES[it["state"]]
            cmd_lbl = self._copyable(block, it["cmd"]) if it["cmd"] else None
            if cmd_lbl and it["state"] in ACTIONS:
                status = Button(block, "↑ " + tr(ACTIONS[it["state"]]),
                                lambda c=it["cmd"], l=cmd_lbl: self._run(c, l),
                                color=color, style="outline", height=24, padx=10, font="badge")
            else:
                status = Badge(block, tr(text), color)
            status.grid(row=0, column=1, sticky="e")
            block.bind("<Configure>", lambda e, t=title, s=status: self._place_status(e.width, t, s))
            versions = (tr("Installed {version}", version=it["installed"]) if it["installed"]
                        else tr("Not installed")) + " · " + tr("Latest {version}",
                                                                   version=it["latest"] or tr("unknown"))
            label(block, versions, "tiny", MUTED).grid(row=2, column=0, columnspan=2, sticky="w")
            r = 3
            if it["note"]:
                autowrap(label(block, tr_note(it["note"]), "tiny", MUTED, justify="left", anchor="w")).grid(
                    row=r, column=0, columnspan=2, sticky="ew", pady=(px(2), 0))
                r += 1
            if cmd_lbl:
                cmd_lbl.grid(row=r, column=0, columnspan=2, sticky="ew",
                                                      pady=(px(6), 0))
            if i < len(items) - 1:
                tk.Frame(body, bg=mix(MUTED, CARD, 0.75), height=1).grid(
                    row=i * 2 + 2, column=0, sticky="ew", pady=(px(8), 0))
        if any(it["cmd"] for it in items):
            autowrap(label(body, tr("Click a button to run its command in a terminal, or click a command to copy it."),
                           "tiny", MUTED, justify="left", anchor="w")).grid(
                row=len(items) * 2 + 1, column=0, sticky="ew", pady=(px(10), 0))
        if self.restart_offered:
            bar = tk.Frame(body, bg=CARD)
            bar.grid(row=len(items) * 2 + 2, column=0, sticky="ew", pady=(px(10), 0))
            bar.grid_columnconfigure(0, weight=1)
            autowrap(label(bar, tr("When the command has finished, restart Whisper Runner to check again."),
                           "tiny", ORANGE, justify="left", anchor="w")).grid(row=0, column=0, sticky="ew",
                                                                           padx=(0, px(8)))
            Button(bar, "\u21bb " + tr("Restart app"), self.on_restart, color=ACCENT, style="outline", height=28,
                   padx=12, font="badge").grid(row=0, column=1, sticky="e")

        missing = sum(it["state"] == "missing" for it in items)
        updates = sum(it["state"] in ("update", "warn") for it in items)
        if missing:
            self.set_summary(tr("{n} missing", n=missing), RED)
        elif updates:
            self.set_summary(tr("{n} updates available", n=updates) if updates > 1
                             else tr("1 update available"), ORANGE)
        elif all(it["state"] == "unknown" or it["state"] == "ok" for it in items) and \
                any(it["state"] == "unknown" for it in items):
            self.set_summary(tr("Installed · couldn't check online"), MUTED)
        else:
            self.set_summary(tr("All up to date"), GREEN)

    @staticmethod
    def _place_status(width, title, status):
        """The badge or button beside the name, or under it when the panel is too narrow for both."""
        beside = width >= title.winfo_reqwidth() + status.winfo_reqwidth() + px(8)
        info = status.grid_info()
        if beside and int(info.get("row", 0)) != 0:
            status.grid(row=0, column=1, sticky="e", pady=0)
        elif not beside and int(info.get("row", 0)) != 1:
            status.grid(row=1, column=0, columnspan=1, sticky="w", pady=(px(4), px(4)))

    def offer_restart(self, on=True):
        if on != self.restart_offered:
            self.restart_offered = on
            if self.items is not None:
                self.show(self.items)

    def _run(self, cmd, lbl):
        """Run the command in a terminal; if none could be opened, copy it instead."""
        if run_in_terminal(cmd):
            self.after_idle(self.offer_restart)  # not while the clicked button is handling its click
            return
        lbl.clipboard_clear()
        lbl.clipboard_append(cmd)
        lbl.config(text=tr("Couldn't open a terminal. The command is copied."), fg=ORANGE)
        lbl.after(3000, lambda: lbl.winfo_exists() and lbl.config(text=cmd, fg=ACCENT))

    def _copyable(self, parent, cmd):
        """A command that copies itself to the clipboard when clicked."""
        bg = mix(BG, CARD, 0.4)
        lbl = tk.Label(parent, text=cmd, font=FONT["mono"], fg=ACCENT, bg=bg, anchor="w", justify="left",
                       padx=px(8), pady=px(5), cursor="hand2")
        autowrap(lbl, 2 * px(8) + 2)

        def copy(_e):
            lbl.clipboard_clear()
            lbl.clipboard_append(cmd)
            lbl.config(text=tr("Copied ✓"), fg=GREEN)
            lbl.after(1200, lambda: lbl.winfo_exists() and lbl.config(text=cmd, fg=ACCENT))
        lbl.bind("<Button-1>", copy)
        lbl.bind("<Enter>", lambda e: lbl.config(bg=mix(BG, CARD, 0.15)))
        lbl.bind("<Leave>", lambda e: lbl.config(bg=bg))
        return lbl
