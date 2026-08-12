import time
import dbus
from pythonosc.udp_client import SimpleUDPClient
from datetime import datetime

# Configuration constants
OSC_HOST = "127.0.0.1"
OSC_PORT = 9000
POLL_INTERVAL = 1.0

def find_player(bus):
    players = sorted(name for name in bus.list_names()
                     if name.startswith("org.mpris.MediaPlayer2."))
    if not players:
        raise RuntimeError("No MPRIS player found")
    return bus.get_object(players[0], "/org/mpris/MediaPlayer2")

def get_now_playing(player):
    return dbus.Interface(player, "org.freedesktop.DBus.Properties").Get(
        "org.mpris.MediaPlayer2.Player", "Metadata")

def extract_track_info(metadata):
    artist = metadata.get("xesam:artist", ["Unknown Artist"])
    title = metadata.get("xesam:title", "Unknown")
    album = metadata.get("xesam:album", "Unknown Album")
    artist = artist[0] if artist else "Unknown Artist"
    return {"artist": artist, "title": title, "album": album,
            "display": f"{artist} - {title}"}

if __name__ == "__main__":
    player = find_player(dbus.SessionBus())
    last_track = None

    try:
        osc_client = SimpleUDPClient(OSC_HOST, OSC_PORT)
        osc_client.send_message("/player/now-playing", "OSC Bridge Starting")
        print(f"OSC client initialized to {OSC_HOST}:{OSC_PORT}")
    except Exception as e:
        print("Failed to initialize OSC client:", e)
        raise
    print("Starting MPRIS OSC bridge")
    try:
        while True:
            track = extract_track_info(get_now_playing(player))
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
