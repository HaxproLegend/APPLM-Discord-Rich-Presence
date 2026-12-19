import subprocess
import sys
import time

from pypresence import ActivityType, Presence


APPLE_MUSIC_SCRIPT = r'''tell application "Music"
if not (exists current track) then return ""
set t to current track
return (name of t) & "|" & (artist of t) & "|" & (album of t) & "|" & (duration of t) & "|" & (player position) & "|" & (player state as text)
end tell'''


def current_track():
    result = subprocess.run(
        ["osascript", "-e", APPLE_MUSIC_SCRIPT],
        capture_output=True,
        text=True,
        timeout=3,
    )
    values = result.stdout.strip().split("|")
    if result.returncode or len(values) != 6:
        return None
    title, artist, album, duration, position, state = values
    return title, artist, album, float(duration), float(position), state


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python main.py DISCORD_APPLICATION_ID")
    rpc = Presence(sys.argv[1])
    rpc.connect()
    last_signature = None
    try:
        while True:
            track = current_track()
            if track is None or track[-1] != "playing":
                signature = None
                if signature != last_signature:
                    rpc.clear()
                    last_signature = signature
            else:
                title, artist, album, duration, position, _ = track
                signature = (title, artist, album, int(position / 5))
                if signature != last_signature:
                    start = int(time.time() - position)
                    rpc.update(
                        activity_type=ActivityType.LISTENING,
                        details=title[:128],
                        state=f"{artist} • {album}"[:128],
                        start=start,
                        end=start + int(duration),
                        large_text="Apple Music",
                        buttons=[{"label": "Open Apple Music", "url": "https://music.apple.com/"}],
                    )
                    last_signature = signature
            time.sleep(5)
    except KeyboardInterrupt:
        rpc.clear()


if __name__ == "__main__":
    main()
