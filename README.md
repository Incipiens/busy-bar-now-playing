# BUSY Bar Spotify Now Playing widget

![The BUSY Bar showing the current now playing track on Spotify.](images/busy-bar-spotify-display.jpg)

This is a proof of concept application that displays your now playing track and artist on the BUSY Bar. It relies on a Mac-based device to share the current track status with the BUSY Bar over its HTTP API. An OS-agnostic version of this application would use the Spotify API instead.

This was written for [an XDA article](https://www.xda-developers.com/flipper-zero-team-built-best-productivity-device-ever-used/) about the BUSY Bar in order to demonstrate the capabilities for automated control using its open API.

## Usage

To run this application, create a virtual environment and install the `Pillow` and `busylib` dependencies inside of it. Edit the IP address associated with the `DEVICE` variable to match your BUSY Bar. Then, with Spotify running on your Mac, run the following:

```bash
python3 now_playing.py
```

While the application is running, it will continuously update the BUSY Bar with the currently playing track on Spotify. Songs with non-ASCII characters are either mapped to the nearest ASCII equivalent or dropped.