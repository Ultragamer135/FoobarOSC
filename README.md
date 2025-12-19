# foobar2000 BeefWeb -> OSC Bridge

This repository contains a simple program that polls BeefWeb's API and forwards the current track to an OSC endpoint.

## Requirements

- Python
- Everything in requirements.txt

If you have Pip installed, you can run the following command to install all dependencied:
```powershell
pip install -r requirements.txt
```

## Run

Run in a terminal:

```powershell
python fb2k_osc.js
```

## Environment variables (optional):

- `BEEFWEB_URL` (default: `http://localhost:8880`): The host and port that the beefweb api is running on
- `OSC_HOST` (default: `127.0.0.1`): The host to send OSC data to
- `OSC_PORT` (default: `9000`): The port to send OSC data to
- `POLL_INTERVAL` (seconds, default: `1.0`): How often to talk to the beefweb api to find the currently playing song
- `HTTP_TIMEOUT` (milliseconds, default: `3000`): How long to wait until giving up on an api request

## OSC Output

`/player/now-playing`:
- 'Artist' (string)
- 'Title' (string)
- 'Album' (string)
