# APPLM Discord Rich Presence

<img src="assets/apple-music-icon-1024.png" alt="Apple Music Discord Rich Presence icon" width="160">

A lightweight local macOS tool that shows the song currently playing in Apple Music as your Discord Rich Presence.

## Demo

![Apple Music track displayed in Discord Rich Presence](docs/demo-rich-presence-latest.png)

The activity shows the current track, artist, album, Apple Music artwork, and elapsed/remaining playback time.

## What it does

- Reads the current Apple Music track locally using macOS AppleScript.
- Publishes the title, artist, album, and playback progress to Discord.
- Clears the activity when Apple Music is paused or no track is available.
- Uses Discord's local RPC connection; your music and credentials are not sent to a remote server.

## Requirements

- macOS with Apple Music installed
- Discord desktop app installed and running
- Python 3.9 or newer
- A Discord application ID

## Create a Discord application

1. Open the [Discord Developer Portal](https://discord.com/developers/applications).
2. Select **New Application** and give it a name, for example `Apple Music`.
3. Copy the **Application ID** from **General Information**.
4. Keep Discord open while running the tool.

No bot token is required. This project uses Discord Rich Presence over the local Discord IPC socket.

## Install and run

Clone the repository, create a virtual environment, and install the dependencies:

```bash
git clone https://github.com/HaxproLegend/APPLM-Discord-Rich-Presence.git
cd APPLM-Discord-Rich-Presence
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run the application with your Discord application ID:

```bash
python main.py YOUR_DISCORD_APPLICATION_ID
```

### One-time local configuration

For a smoother setup, copy the example configuration and replace the placeholder with your Discord Application ID:

```bash
cp config.example.json config.json
```

`config.json` is ignored by Git, so your local ID stays on your machine. After that, run:

```bash
python main.py
```

You may use your existing application ID, or users can create their own Discord application and put its ID in their local `config.json`. The Application ID is public, but local configuration avoids forcing every user to share one application identity.

If the project entry point is configured as a module instead, use:

```bash
python -m apple_music_discord_rpc --client-id YOUR_DISCORD_APPLICATION_ID
```

## macOS permission

The first time the script queries Music, macOS may ask whether Terminal, Python, or your IDE can control Music. Select **Allow**. You can manage this later at:

**System Settings → Privacy & Security → Automation**

## Build a double-clickable macOS app

Generate the icon and build a background `.app` bundle:

```bash
chmod +x create_icon.sh build_app.sh
./create_icon.sh
./build_app.sh
open "dist/Apple Music Discord RPC.app"
```

The built app launches without a Terminal window and runs the Rich Presence bridge in the background. Before building, create your local `config.json` from `config.example.json`. The generated `dist/` app is local and should not be committed; each user should build it on their own Mac.

## Troubleshooting

### Nothing appears in Discord

- Make sure the Discord desktop app is open, not only Discord in a browser.
- Confirm that the application ID is correct.
- Make sure Apple Music is playing a track.
- Restart Discord and run the script again.

### macOS says the app cannot control Music

Open **System Settings → Privacy & Security → Automation** and allow the terminal or Python process to control Music.

### Artwork is not shown

Discord Rich Presence artwork normally requires an image asset configured in the Discord Developer Portal. Add an asset under **Rich Presence → Art Assets**, then reference its asset key in the activity update code.

## Project structure

```text
.
├── assets/                 # Project artwork
├── main.py                 # Local application entry point
├── requirements.txt        # Python dependencies
└── README.md
```

## Privacy and scope

This is a local integration. It reads playback metadata from Apple Music and sends presence metadata to the Discord desktop client through its local RPC interface. It does not download, copy, or redistribute audio.

## License

Add a license file before distributing the project. MIT is a reasonable choice for a small open-source utility.
