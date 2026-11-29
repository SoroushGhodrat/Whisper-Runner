"""Info: a small modal window that explains something, with a Close button."""

import tkinter as tk

from ..i18n import tr
from ..theme import ACCENT, BG, MUTED, PANEL, mix, px
from ..widgets import Button, Card, label
from ..window import style_titlebar


class InfoIcon(tk.Canvas):
    """A round "i" that calls `command` when clicked."""

    def __init__(self, parent, command):
        size = px(16)
        super().__init__(parent, width=size, height=size, bg=parent["bg"], highlightthickness=0, bd=0,
                         cursor="hand2")
        self.command = command
        self._draw(MUTED)
        self.bind("<Enter>", lambda e: self._draw(ACCENT))
        self.bind("<Leave>", lambda e: self._draw(MUTED))
        self.bind("<ButtonRelease-1>", lambda e: self.command())

    def _draw(self, color):
        self.delete("all")
        s = px(16)
        self.create_oval(1, 1, s - 2, s - 2, outline=color, fill=mix(color, self["bg"], 0.85), width=max(1, px(1)))
        dot = max(1, px(1))
        cx = (s - 1) / 2
        self.create_oval(cx - dot, px(4) - dot, cx + dot, px(4) + dot, fill=color, outline=color)
        self.create_line(cx, px(6.5), cx, s - px(4), fill=color, width=max(1, px(1.6)))


class InfoDialog(tk.Toplevel):
    def __init__(self, root, title, text):
        super().__init__(root, bg=BG)
        self.withdraw()
        self.title(title)
        self.resizable(False, False)
        self.transient(root)
        card = Card(self, PANEL, radius=18, pad=24)
        card.pack(fill="both", expand=True, padx=px(14), pady=px(14))
        p = card.inner
        p.grid_columnconfigure(0, weight=1)
        label(p, title, "title").grid(row=0, column=0, sticky="w")
        label(p, text, "body", justify="left", wraplength=px(420)).grid(row=1, column=0, sticky="w",
                                                                        pady=(px(14), 0))
        Button(p, tr("Close"), self.destroy, style="ghost", height=34, padx=20).grid(row=2, column=0, sticky="e",
                                                                                   pady=(px(18), 0))
        self.bind("<Escape>", lambda e: self.destroy())
        self.bind("<Return>", lambda e: self.destroy())

        self.update_idletasks()
        x = root.winfo_rootx() + (root.winfo_width() - self.winfo_reqwidth()) // 2
        y = root.winfo_rooty() + (root.winfo_height() - self.winfo_reqheight()) // 3
        self.geometry(f"+{max(0, x)}+{max(0, y)}")
        style_titlebar(self)
        self.deiconify()
        self.focus_set()
        try:
            self.grab_set()
        except tk.TclError:
            pass
