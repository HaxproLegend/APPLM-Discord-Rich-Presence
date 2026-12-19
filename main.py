import subprocess
import sys
import time
import json
from pathlib import Path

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
    client_id = sys.argv[1] if len(sys.argv) == 2 else None
    config_path = Path(__file__).with_name("config.json")
    if client_id is None and config_path.exists():
        client_id = json.loads(config_path.read_text()).get("discord_client_id")
    if not client_id:
        raise SystemExit("Add discord_client_id to config.json or run: python main.py DISCORD_APPLICATION_ID")
    rpc = Presence(client_id)
    last_signature = None
    try:
        while True:
            track = current_track()
            if track is None or track[-1] != "playing":
                signature = None
                if signature != last_signature:
                    try:
                        rpc.clear()
                    except Exception:
                        rpc = Presence(client_id)
                        try:
                            rpc.connect()
                        except Exception:
                            pass
                    last_signature = signature
            else:
                title, artist, album, duration, position, _ = track
                signature = (title, artist, album, int(position / 5))
                if signature != last_signature:
                    start = int(time.time() - position)
                    try:
                        rpc.update(activity_type=ActivityType.LISTENING, details=title[:128], state=f"{artist} • {album}"[:128], start=start, end=start + int(duration), large_text="Apple Music", buttons=[{"label": "Open Apple Music", "url": "https://music.apple.com/"}])
                    except Exception:
                        rpc = Presence(client_id)
                        try:
                            rpc.connect()
                            rpc.update(activity_type=ActivityType.LISTENING, details=title[:128], state=f"{artist} • {album}"[:128], start=start, end=start + int(duration), large_text="Apple Music", buttons=[{"label": "Open Apple Music", "url": "https://music.apple.com/"}])
                        except Exception:
                            pass
                    last_signature = signature
            time.sleep(5)
    except KeyboardInterrupt:
        rpc.clear()


if __name__ == "__main__":
    main()
