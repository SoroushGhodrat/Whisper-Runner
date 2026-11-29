"""Is there a newer release of the app? Asks GitHub each time the app starts and remembers the answer, and
which version the user chose to skip, in the settings. Never downloads anything."""

import threading
import time

from . import settings
from .config import APP_VERSION
from .util import latest_app_version, vtuple


def check(post, on_result):
    """Call on_result(version) with the newest released version (None if it couldn't be found). Shows the
    last known answer at once, then asks GitHub in the background and calls on_result again through
    post(fn, *args), which runs it on the UI thread. Offline, the last known answer stands."""
    known = settings.SETTINGS.get("update_latest")
    if known:
        on_result(known)
    threading.Thread(target=lambda: post(on_result, latest_app_version() or known), daemon=True).start()


def remember(version):
    """Keep a successful answer, shown straight away at the next start. A failed one (offline) isn't kept."""
    s = settings.SETTINGS
    if version and version != s.get("update_latest"):
        s["update_latest"], s["update_checked"] = version, time.time()
        settings.save_settings(s)


def is_newer(version):
    return bool(version) and vtuple(version) > vtuple(APP_VERSION)


def is_skipped(version):
    return bool(version) and settings.SETTINGS.get("update_skipped") == version


def skip(version):
    """Don't point this version out again (a later one will be)."""
    settings.SETTINGS["update_skipped"] = version
    settings.save_settings(settings.SETTINGS)


def should_notify(version):
    """Point out this version (header button and banner)?"""
    return is_newer(version) and not is_skipped(version)
