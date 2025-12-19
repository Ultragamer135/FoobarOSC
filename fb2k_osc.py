import time
import requests
from pythonosc.udp_client import SimpleUDPClient
from datetime import datetime

# Configuration constants
BEEFWEB_URL = "http://localhost:8880"
OSC_HOST = "127.0.0.1"
OSC_PORT = 9000
POLL_INTERVAL = 1.0
HTTP_TIMEOUT = 3.0

def get_now_playing():
    try:
        resp = session.get(f"{BEEFWEB_URL}/api/query?player=true&trcolumns=%25artist%25,%25title%25,%25album%25", timeout=HTTP_TIMEOUT)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as e:
        print("Error fetching now-playing from BeefWeb:", e)
        return None

def extract_track_info(data):
    cols = data.get("player", {}).get("activeItem", {}).get("columns", [])
    try:
        return { "artist": cols[0], "title": cols[1], "album": cols[2], "display": f"{cols[0]} - {cols[1]}" }
    except IndexError:
        print("Unexpected column format in track info:", cols)
        return None

if __name__ == "__main__":
    # use module-level constants (no per-instance poll/timeout)
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})
    last_track = None

    try:
        osc_client = SimpleUDPClient(OSC_HOST, OSC_PORT)
        osc_client.send_message("/player/now-playing", "OSC Bridge Starting")
        print(f"OSC client initialized to {OSC_HOST}:{OSC_PORT}")
    except Exception as e:
        print("Failed to initialize OSC client:", e)
        raise
    print(f"Starting foobar2000 OSC bridge (BeefWeb: {BEEFWEB_URL})")
    try:
        while True:
            track = extract_track_info(get_now_playing())
            if track:
                display = track['display'] or ""
                payload = [
                    track['title'] or "Unknown",
                    track['artist'] or "Unknown Artist",
                    track['album'] or "Unknown Album",
                ]
                # direct dict comparison (extractor guarantees stable output)
                if (display) != last_track:
                    print("\nNew track detected:", ', '.join(payload))
                osc_client.send_message("/player/now-playing", payload)
                print(datetime.now().time().strftime("%H:%M:%S"), "OSC -> /player/now-playing :", ', '.join(payload), end='\r')
                last_track = (display)
            time.sleep(POLL_INTERVAL)
    except KeyboardInterrupt:
        print("\nStopping foobar2000 OSC bridge")
    except Exception as e:
        print("Unexpected error in main loop:", e)