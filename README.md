# MPRIS -> OSC Bridge

This repository contains a simple program that polls an MPRIS player over D-Bus and forwards the current track to an OSC endpoint.

## Requirements

- Python
- A running MPRIS-compatible player and session D-Bus
- Everything in requirements.txt

If you have Pip installed, you can run the following command to install all dependencied:
```powershell
pip install -r requirements.txt
```

## Run

Run in a terminal:

```bash
python fb2k_osc.py
```

## Environment variables (optional):

- `OSC_HOST` (default: `127.0.0.1`): The host to send OSC data to
- `OSC_PORT` (default: `9000`): The port to send OSC data to
- `POLL_INTERVAL` (seconds, default: `1.0`): How often to query the MPRIS player for the currently playing song

## OSC Output

`/player/now-playing`:
- 'Artist' (string)
- 'Title' (string)
- 'Album' (string)
