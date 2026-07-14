from __future__ import annotations

import io
import subprocess
import time
import unicodedata

from PIL import Image

from busylib import BusyBar
from busylib.types import DisplayElements, ImageElement, TextElement

DEVICE = "192.168.1.132"
APP_NAME = "spotify"
ICON_FILE = "icon.png"
ICON_LOCAL = "spotify.png"
ICON_SIZE = 16
TEXT_X = ICON_SIZE + 2
TEXT_W = 72 - TEXT_X
POLL_SECONDS = 2

_NOW_PLAYING_OSA = """
if application "Spotify" is running then
  tell application "Spotify"
    if player state is stopped then return "stopped"
    return (name of current track) & "||" & (artist of current track)
  end tell
else
  return "stopped"
end if
"""


def read_now_playing() -> tuple[str, str] | None:
    try:
        out = subprocess.run(
            ["osascript", "-e", _NOW_PLAYING_OSA],
            capture_output=True, text=True, timeout=5, check=True,
        ).stdout.strip()
    except (subprocess.SubprocessError, OSError):
        return None
    if "||" not in out:
        return None
    track, artist = out.split("||", 1)
    return _ascii(track), _ascii(artist)


def _ascii(text: str) -> str:
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")

# We don't use busylib's image_conv.convert() here as it resizes to the full display and center-crops to fill
def upload_icon(bb: BusyBar) -> None:
    img = Image.open(ICON_LOCAL).convert("RGBA").resize(
        (ICON_SIZE, ICON_SIZE), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    bb.assets_upload(APP_NAME, ICON_FILE, buf.getvalue())


def draw(bb: BusyBar, track: str, artist: str) -> None:
    bb.display_draw(
        DisplayElements(
            application_name=APP_NAME,
            priority=50,
            elements=[
                ImageElement(id="logo", x=0, y=0, path=ICON_FILE),
                TextElement(id="track", x=TEXT_X, y=0, width=TEXT_W, text=track,
                            font="small", color="#1DB954", scroll_rate=400),
                TextElement(id="artist", x=TEXT_X, y=15, width=TEXT_W, text=artist,
                            font="tiny", color="#FFFFFF", align="bottom_left"),
            ],
        ),
        clear_before_draw=True,
        sanitize_text=True,
    )


def main() -> None:
    bb = BusyBar(DEVICE)
    upload_icon(bb)
    last: tuple[str, str] | None = None
    while True:
        try:
            info = read_now_playing()
            if info != last:
                if info is None:
                    bb.display_clear(application_name=APP_NAME)
                else:
                    draw(bb, *info)
                last = info
        except Exception as exc:
            print(f"update failed: {exc}")
        time.sleep(POLL_SECONDS)


if __name__ == "__main__":
    main()
